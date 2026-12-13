# 发布前检查清单

公开版与本地运行版分开维护：本地配置、学习记录、归档旧版不进公开仓库。

## 导出 allowlist（只发布这些）

- `SKILL.md`、`README.md`、`CHANGELOG.md`、`LICENSE`
- `references/`（不含个人学习实录类文件）
- `scripts/`、`templates/`、`tests/`
- `companion-skills/`（三个配套 Skill）
- `.gitignore`、`PUBLISH-CHECKLIST.md`

不发布：`.archive/`、`__pycache__/`、`config.local.*`、任何学习进度/学情档案/声音档案文件。

## 发布前关键词扫描（命中即停，逐条核对）

按类别扫描全包，确认无个人痕迹后再发布：

- 凭证类：API Key / Token / 密码的实际值、聊天群 ID、账号 ID
- 本机路径类：带用户名的绝对路径、私有项目目录、声音档案存放路径
- 学习记录类：具体书目的平台内部编号、正在学习的课程与章节、误区记录、带日期的个人实录
- 原话类：引用用户原话的纠正记录
- 画像类：对作者本人基础水平、行业背景、个人偏好的写死描述（通用默认值除外）
- 关联项目类：未公开的其他私人 Skill / 项目名称

## 版本与一致性

- `SKILL.md`、`README.md`、`CHANGELOG.md` 顶部版本号一致
- `references/` 引用无断链；删文件时同步删索引条目
- 跑一遍 `tests/` 全部通过
- 模板文件只含占位符，不含真实课程内容
