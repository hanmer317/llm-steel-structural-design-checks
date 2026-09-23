# 发布到 GitHub

**本文件包已在本地组装，尚未在 GitHub 创建仓库或上传。** 当前对话的 GitHub 连接提供读取功能，没有创建仓库和提交文件的动作。

目标账号：`hanmer317`  
建议仓库名：`llm-steel-structural-design-checks`  
仓库首页标题：**LLM Performance on Steel Structural Design Checks**

## 推荐方式：运行附带发布脚本

在你自己的 Mac/电脑上安装 Git、Python 3.10+ 和 [GitHub CLI](https://cli.github.com/)，并解压整个文件包。第一次使用 GitHub CLI 时执行：

```bash
gh auth login
```

选择 GitHub.com 并通过浏览器登录 `hanmer317`。不要把密码或访问令牌发到聊天或写进仓库。

进入解压后的文件夹，再执行：

```bash
cd llm-steel-structural-design-checks
python3 -m pip install -r requirements.txt
bash scripts/publish_github.sh
```

脚本先验证资料、确认当前账号，然后创建 **PRIVATE** 仓库并上传。若目标仓库或 `origin` 已存在，脚本停止，不覆盖、不强制推送、不修改现有仓库可见性。若电脑尚未设置 Git 提交身份，脚本只在这个本地仓库设置 GitHub 用户名及 noreply 邮箱，不修改全局身份设置。

CLI 创建方式依据：[GitHub CLI — gh repo create](https://cli.github.com/manual/gh_repo_create)。脚本没有在此对话环境中执行发布；登录、网络与写权限需在你的电脑上完成。

## 不使用命令行

在 GitHub 的 New repository 页面新建上述名称的 **Private** 仓库；不要预先添加 README。打开 Upload files，上传解压目录中的内容（不是 ZIP 本身），保留 `cases/`、`criteria/`、`originals/`、`schemas/`、`scripts/` 的层级，再提交。隐藏的 `.gitignore`、`.gitattributes` 也应一并添加。

这里已提供全部资料及相对链接；不需要重新手工建立每个子文件夹。上传步骤依据：[GitHub Docs — Adding a file to a repository](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)。

## 发布前边界

初版仅包含 C001 的结构化数据；原始回答合集和比较 Excel 为可追溯存档，含其他案例，不表示其他案例已经完成结构化。

公开授权尚未确认，所以先保留为私有。转为 Public 前检查 SCI 派生文字、图和原始报告的分享权限。不要给第三方内容自动套用整库开源许可。
