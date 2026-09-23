#!/usr/bin/env python3
"""Source-faithful, text-only task-prompt conversion utilities.

The schema covers the observed text/section content of the supplied v7 prompts.
This extractor fails on unsupported content rather than silently dropping it.
No model calls, external requests, answer generation, or engineering checks occur.
"""
from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Iterator
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
}
W = "{" + NS["w"] + "}"
SCHEMA_NAME = "acc.task_prompt"
SCHEMA_VERSION = "1.0.0"
TEXT_RENDERER = "acc.task_prompt.text.v1"
MODES = ("generation", "logic")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    # Reject duplicate keys, which otherwise conceal accidental overwrites.
    def unique_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for key, value in pairs:
            if key in out:
                raise ValueError(f"Duplicate JSON key: {key}")
            out[key] = value
        return out
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def write_json(path: Path, obj: Any) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def extract_source(path: Path) -> list[dict[str, Any]]:
    """Read visible body paragraphs exactly; record true Word heading levels.

    Literal list labels are retained as text. Unsupported auto-numbering, math,
    images, tables, fields, text boxes, tracked revisions and meaningful notes
    raise an error instead of receiving an unverified lossy conversion.
    """
    with ZipFile(path) as archive:
        names = set(archive.namelist())
        document = ET.fromstring(archive.read("word/document.xml"))
        styles = ET.fromstring(archive.read("word/styles.xml"))
        style_defs = {s.attrib[W + "styleId"]: s for s in styles.findall("w:style", NS)}

        def outline_level(style_id: str | None, seen: set[str] | None = None) -> int | None:
            if not style_id or style_id not in style_defs:
                return None
            seen = set() if seen is None else set(seen)
            if style_id in seen:
                raise ValueError("Circular Word style inheritance")
            seen.add(style_id)
            style = style_defs[style_id]
            elem = style.find("w:pPr/w:outlineLvl", NS)
            if elem is not None:
                raw = int(elem.attrib[W + "val"])
                return raw + 1 if raw < 9 else None
            parent = style.find("w:basedOn", NS)
            return outline_level(parent.attrib.get(W + "val"), seen) if parent is not None else None

        forbidden = ("tbl", "drawing", "pict", "object", "sym", "altChunk", "sdt", "ins", "del", "moveFrom", "moveTo", "fldSimple", "fldChar", "instrText", "footnoteReference", "endnoteReference", "commentRangeStart", "hyperlink", "numPr", "tab", "br", "noBreakHyphen", "softHyphen")
        for tag in forbidden:
            if document.find(".//w:" + tag, NS) is not None:
                raise ValueError(f"Unsupported DOCX feature w:{tag}; do not silently omit it.")
        if document.find(".//m:oMath", NS) is not None:
            raise ValueError("Native equations need a verified math conversion before this extractor can be used.")
        if any(n.startswith("word/media/") and not n.endswith("/") for n in names):
            raise ValueError("Embedded media found; inspect before text-only conversion.")
        for name in names:
            if re.fullmatch(r"word/(?:header\d*|footer\d*|footnotes|endnotes|comments)\.xml", name):
                root = ET.fromstring(archive.read(name))
                if "".join(root.itertext()).strip():
                    # Pure separator elements have no visible text.
                    visible = "".join(t.text or "" for t in root.findall(".//w:t", NS)).strip()
                    if visible:
                        raise ValueError(f"Visible text in {name}; define its treatment before exporting.")
        body = document.find("w:body", NS)
        if body is None:
            raise ValueError("Missing Word document body")
        out: list[dict[str, Any]] = []
        para_number = 0
        for el in body:
            if el.tag == W + "sectPr":
                continue
            if el.tag != W + "p":
                raise ValueError(f"Unsupported Word body node: {el.tag}")
            para_number += 1
            text = "".join(t.text or "" for t in el.findall(".//w:t", NS))
            if not text:
                raise ValueError("Blank body paragraph encountered; explicitly decide whether it belongs in prompt spacing.")
            style_el = el.find("w:pPr/w:pStyle", NS)
            style_id = style_el.attrib.get(W + "val") if style_el is not None else None
            direct_level = el.find("w:pPr/w:outlineLvl", NS)
            level = outline_level(style_id)
            if direct_level is not None:
                raw = int(direct_level.attrib[W + "val"])
                level = raw + 1 if raw < 9 else None
            bold_text = []
            for run in el.findall("w:r", NS):
                segment = "".join(t.text or "" for t in run.findall("w:t", NS))
                if segment:
                    bold = run.find("w:rPr/w:b", NS)
                    bold_text.append(bold is not None and bold.attrib.get(W + "val", "true") not in ("0", "false", "off"))
            out.append({
                "paragraph": para_number,
                "xpath": f"/w:document/w:body/w:p[{para_number}]",
                "style_id": style_id,
                "heading_level": level,
                "all_text_bold": bool(bold_text) and all(bold_text),
                "text": text,
            })
        return out


def walk(blocks: list[dict[str, Any]]) -> Iterator[dict[str, Any]]:
    for block in blocks:
        yield block
        if block["type"] == "section":
            yield from walk(block["content"])


def paragraphs(task: dict[str, Any]) -> list[str]:
    """Flatten JSON into the original source paragraph order, including headings."""
    result = [task["title_as_documented"]]
    for block in walk(task["content"]):
        result.append(block["heading_as_documented"] if block["type"] == "section" else block["text"])
    return result


def render_text(task: dict[str, Any]) -> str:
    # Chosen export rule: blank line between Word paragraphs, LF, final LF.
    # No metadata, provenance, gold, system-message wrapper, or extra instructions.
    return "\n\n".join(paragraphs(task)) + "\n"


def escape_md(text: str) -> str:
    result = text.replace("\\", "\\\\")
    for char in ("`", "*", "_", "[", "]"):
        result = result.replace(char, "\\" + char)
    result = result.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # Keep literal source numbering; avoid Markdown re-numbering paragraphs.
    return re.sub(r"^(\d+)\.(?=\s)", r"\1\\.", result)


def render_markdown(task: dict[str, Any]) -> str:
    out = ["# " + escape_md(task["title_as_documented"])]
    for block in walk(task["content"]):
        if block["type"] == "section":
            if block["level"] > 5:
                raise ValueError("Heading depth >5 requires an explicit Markdown rendering decision.")
            out.append("#" * (block["level"] + 1) + " " + escape_md(block["heading_as_documented"]))
        else:
            text = escape_md(block["text"])
            out.append("**" + text + "**" if block.get("marks") == ["bold"] else text)
    return "\n\n".join(out) + "\n"


def build_task(source: Path, mode: str) -> tuple[dict[str, Any], dict[str, Any]]:
    if mode not in MODES:
        raise ValueError("Task level must be generation or logic")
    filename_match = re.fullmatch(r"(C\d{3,}) Task Prompt_(Generation|Logic)_(v\d+)\.docx", source.name)
    if filename_match is None or filename_match[2].lower() != mode:
        raise ValueError("Expected a named case Task Prompt_Generation/Logic_vN.docx")
    case_id, _, version = filename_match.groups()
    records = extract_source(source)
    expected_title = case_id + " " + mode.capitalize() + "-Level Prompt"
    if records[0]["text"] != expected_title:
        raise ValueError("DOCX title and task metadata disagree")
    prefix = case_id + ("-TG-" if mode == "generation" else "-TL-")
    content: list[dict[str, Any]] = []
    stack: list[dict[str, Any]] = []
    source_map: list[dict[str, Any]] = []
    for pos, record in enumerate(records):
        if pos == 0:
            source_map.append({"node": "title_as_documented", **record})
            continue
        if record["heading_level"] is not None:
            match = re.fullmatch(r"(\d+(?:\.\d+)*)\.?\s+(.+)", record["text"])
            if match is None:
                raise ValueError("Unrecognized numbered heading: " + record["text"])
            section_id, title = match.groups()
            level = record["heading_level"]
            block = {
                "type": "section",
                "section_id": section_id,
                "title": title,
                "heading_as_documented": record["text"],
                "level": level,
                "content": [],
            }
            while stack and stack[-1]["level"] >= level:
                stack.pop()
            if (not stack and level != 1) or (stack and level != stack[-1]["level"] + 1):
                raise ValueError("Unexpected section level jump")
            (stack[-1]["content"] if stack else content).append(block)
            stack.append(block)
            source_map.append({"node": "section:" + section_id, **record})
        else:
            if not stack:
                raise ValueError("Paragraph outside a section; define its position explicitly")
            block = {"id": prefix + f"B{record['paragraph']:03d}", "type": "text", "text": record["text"]}
            if record["all_text_bold"]:
                block["marks"] = ["bold"]
            stack[-1]["content"].append(block)
            source_map.append({"node": block["id"], **record})
    task = {
        "schema_name": SCHEMA_NAME,
        "schema_version": SCHEMA_VERSION,
        "case_id": case_id,
        "task_id": f"{case_id}-{mode}-{version}",
        "task_level": mode,
        "prompt_version": version,
        "document_type": "task_prompt",
        "title_as_documented": records[0]["text"],
        "source": {
            "filename": source.name,
            "archive_path": "source/" + source.name,
            "sha256": sha256(source.read_bytes()),
            "provenance_file": "provenance.json",
        },
        "content": content,
        "model_input": {
            "path": "prompt.txt",
            "format": "text/plain",
            "renderer": TEXT_RENDERER,
            "sha256": "",
        },
        "conversion": {
            "method": "Direct OOXML extraction from the uploaded task DOCX; no OCR or prompt rewriting.",
            "schema_basis": "Task-specific metadata with the established ordered section/text-block pattern; not an official MinerU serialization.",
            "ordering": "Array order defines document and section order. Generated block IDs are labels, not reading-order indices.",
            "prompt_version_basis": "The v7 label is taken from the uploaded filename; it is separate from schema_version.",
            "content_policy": "All source title, headings, paragraph wording and literal list labels retained. No documentation, reference solution, model response, criteria or comparison content imported.",
            "formatting_scope": "Original Word fonts, pagination and manual line wrapping are not reproduced. True Word heading levels and wholly bold text paragraphs are retained; partial inline bold styling is not reproduced; the original DOCX is retained.",
            "model_input_policy": "Export title and ordered prompt content only, separated by one blank line. Do not send storage metadata or provenance. Section 0 Role remains inside the prompt; no system message is inferred.",
            "markdown_view": "task.md; generated from task.json. Do not edit independently.",
            "historical_model_request_verified": False,
        },
    }
    # Generalize the filename version in the documentation string, not content.
    task["conversion"]["prompt_version_basis"] = f"The {version} label is taken from the uploaded filename; it is separate from schema_version."
    task["model_input"]["sha256"] = sha256(render_text(task).encode("utf-8"))
    provenance = {
        "schema_name": "acc.task_prompt_provenance",
        "schema_version": "1.0.0",
        "task_id": task["task_id"],
        "source_filename": source.name,
        "source_sha256": task["source"]["sha256"],
        "part": "word/document.xml",
        "namespaces": NS,
        "paragraph_count": len(records),
        "native_math_count": 0,
        "table_count": 0,
        "embedded_image_count": 0,
        "source_paragraphs": source_map,
        "scope": "Text and source Word paragraph locations, not page coordinates. Source paragraph text is archived here for audit; the maintained export content is task.json.",
    }
    return task, provenance
