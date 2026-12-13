# CHANGELOG

## 3.4.5（2026-12-13）公开版脱敏与版本统一

- 公开版移除个人学习记录类细则与个人痕迹，配置改为示例占位符，练习页改为通用占位符模板；新增 `.gitignore` 与 `PUBLISH-CHECKLIST.md`。
- 版本号统一为 3.4.5（SKILL / README / CHANGELOG 对齐）。
- 此前 3.4.5 条目（2026-11-09）：`learning_paths.py` 用分类代码 `learning-ai` 从 `rules/词表.yaml` 查学习笔记文件夹，并给出学科的分类代码供门存入；新增 `tests/test_learning_paths.py`（2 项）。

## 3.4.4（2026-11-09）去掉旧路径入口

- `learning_paths.py` 删掉 `--legacy`（它靠 `LLM Wiki/迁移路径映射.json` 查旧路径，映射表已撤）；`SKILL.md`、`references/storage-routing.md` 删掉对应用法。原件在 `_隔离区/2026-11-09-P35/`。

## 3.4.3（2026-10-16）展示出口：提问卡片优先，内嵌次之，文件回退

- `teaching-formats.md` 新增「展示出口」一节，三层选型：**收答案用原生提问卡片（AskUserQuestion 类，作答自动回传）→ 纯展示用聊天内嵌组件 → 超出承载回退 `show-me` 单文件 HTML**。选型口诀：收答案用卡片，做展示用内嵌，要留存用文件。
- 明确内嵌**只替代「看见」、不替代「留档」**：复习卡、练习页、视觉范本的归档、PID、飞书发送义务不变。
- 出题质量约束：干扰项**优先**取自误区库；无对应条目时可基于本节三件套已讲内容构造，不得与原文冲突（误区库只覆盖章节级误解，覆盖不到本节新推论）。
- 作答回传硬约束：选择/判断类考核一律用原生提问卡片；自绘组件仅用于展示，或必须要求学生回传答案；收到回传前不得记账、不得判定通过。

## 3.4.2（2026-10-08）出题检查与进度口径

- 把题目主语、答案泄漏、概念边界和真实干扰因素集中到教学细则的一处检查；主流程只保留指向，减少重复禁令。
- 「跳过／会了」统一记为「已覆盖（用户自评）」，不等于考核通过；「明白」只推进当前讲解。
- 讲法按当前概念的实际基础调整，移除覆盖其他教学规则的「小学生听得懂」最高优先级表述。

## 3.4.1（2026-10-08）教学场景、术语与学情写入边界

- 同一概念沿用一个主场景；业务补充例子不得冒充作者原话，换场景时明确切换。
- 行业通用英文术语保留英文主称呼，中文解释含义；不以未解释的英文参数或代码承载题意。
- 学生对本次讲法的纠错只当场修正，长期偏好须明确要求；实际学习断点仍即时记录。

## 3.4.0（2026-10-06）配套 Skill 一起发布、笔记位置可自定义

- GitHub 仓库新增 `companion-skills/`：自带找书蒸馏 `hualun-book-distillation-workflow`、解释视频 `hualun-explainer-video`（2.0.0，新增白板马克笔风：汉字按真实笔顺一笔一笔写）、本地配音 `hualun-local-tts`，下载学习法不再缺块
- README 新增「配套 Skill 与安装」：每个依赖做什么、缺了会怎样、怎么装；女娲、show-me、Obsidian 等第三方 Skill 只放原作者链接
- `learning_paths.py` 支持环境变量 `LEARNING_VAULT`：没装 Obsidian 也能把笔记存到任意文件夹（笔记是普通 Markdown）

## 3.3.0（2026-10-05）讲解形式与解释视频

- 新增 `references/teaching-formats.md`（讲解形式唯一真源）：讲新概念时按类型主动选流程图 / 关系图 / 互动网页 / 文字类比，不再只在卡住时才用视觉手段
- 接入共享 Skill `hualun-explainer-video`：用户要求或章节收尾同意后，后台生成 1–3 分钟解释视频（ELI5 深度、老师口吻、王虹手写风、本地配音），存 `progress-assets/解释视频/YYYY-MM-DD-主题/`
- 新触发词「ELI5」「说人话」「做个视频讲讲」；卡住升级顺序改为：换类比 → 视觉范本 → 解释视频或寓言
- `teaching-steps.md` 原视觉范本段落迁入 `teaching-formats.md`，原处只留指向
- 文件夹与运行时入口改名为 `hualun-ai-learning-accelerator`（正式名不变）
- 未采用：ASD-STE100（与正文蒸馏模式「定义照搬原文」冲突）
- 公开发布：MIT 许可，新增 README.md、LICENSE；文件内本机用户路径统一改为 `~`、代理地址改为占位符，`learning_paths.py` 改用 `Path.home()`

## 3.2.0（2026-09-28）互动练习页

- 新增 `references/interactive-practice.md` 与 `templates/practice-template.html`：跨章综合/用户要练习时生成手机练习页，做完复制答题码粘贴回来，按 PID 对回原题判分并写误区与复习队列
- 结果回传方式为复制粘贴答题码（不依赖 webhook 或聊天卡片）

## 3.1.0（2026-09-28，压缩版副本，待试课后替换）

- 主 SKILL.md 80KB → 约 16KB：只留主流程、铁律和按场景读取表
- 细则整段原文迁到 references：teaching-steps / book-sourcing / chapter-closing / state-and-review / short-replies-and-recovery / reference-index
- 统一冲突：找书顺序（book-sourcing 顶部为准）；「会了/上过了」记为已覆盖直接前进，说"考我"才出题；章节综合题一道一道出；讲解来源分「正文蒸馏模式 / 目录骨架模式」；开场流程只保留一份；短答防串规则合并为一处；删除失效行号引用

## 3.0.1（2026-09-28）搬家与路径修复

- 从 `~/.hermes/skills/dabaodai/` 搬入 `LLM Wiki/shared/skills/`，Hermes 以软链接加载
- Wiki 路径改到现行结构：笔记 `wiki/学习/AI学习/<学科>/`，首页 `wiki/学习/AI学习/00-入口.md`，复习卡 `wiki/学习/AI学习/复习卡/`
- `learning_paths.py`：旧映射目标已移走时，在 `wiki/学习` 内按文件名找唯一匹配
- 作者 perspective 改为按名字 `skill_view` 查，不再指向不存在的 `skills/learning/`
- 删除不存在的 `fable-teaching-method` 依赖，寓言规范以本 skill 为准
- 并入 `feynman-teaching-system`：独有的教学质量红线存 `references/teaching-quality-redlines.md`；「费曼学习」改由本 skill 触发

## 3.0.0（2026-08-17）开源化改造

### 新增
- **蒸馏可靠性四规则**：原文留档 + 流程兜底 + 证据列 + 原文映射表，把「蒸馏有损」从隐患变成可控特性
- `references/dependencies.md`：依赖清单（必需/可选 + 降级路径）

### 清理（去重）
- 删除重复段落：速查表、初始化流程「步骤零/步骤一」四标题打架、联网模式两段、下载分支两版、章节复习图损坏标题
- 合并重复 reference：`draw-card-review-routing.md` → `draw-card-review-workflow.md`
- 补齐 orphan reference 的索引（learning-card-png-rendering、user-profile-template 等）

### 脱敏（开源准备）
- 移除硬编码称呼「大哥」
- 行业场景从硬编码改为读取 `user-profile.md` 可配置

## 2.x（历史）

版本历史此前记录散落，3.0.0 起规范化。
- 2026-11-09 P4-b：SKILL.md 和 references（dependencies、storage-routing、book-sourcing）的学习笔记写入改为走门、用分类代码，删掉小助手和写日志。原件在 `_隔离区/2026-11-09-P4b/`。
- 2026-11-09 P5：README 和 references/runtime-workflow.md 不再写死 `wiki/学习/AI学习`，改用 `learning_paths.py` 返回的目录。原件在 `_隔离区/2026-11-09-P5/`。
- 2026-11-09 P6：chapter-closing、numbered-compact-assessment、article-based-rag-primer、short-replies-and-recovery 里写死的 `wiki/学习/AI学习` 改为 `learning_paths.py` 返回的 `home`/`knowledge_root`/`cards_dir`。原件在 `_隔离区/2026-11-09-P6/`。
