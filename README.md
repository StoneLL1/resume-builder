<h1 align="center">resume-builder</h1>

<p align="center">从真实经历出发，让 Agent 问到重点，写出可投递的简历。</p>

<p align="center">
  <a href="#screenshots"><img src="https://img.shields.io/badge/Templates-18-4D8BC4?style=flat-square" alt="18 resume templates"></a>
  <a href="INSTALL.md"><img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-555555?style=flat-square" alt="Windows and macOS"></a>
  <a href="references/rendering-stage.md"><img src="https://img.shields.io/badge/Rendering-Typst-239DAD?style=flat-square" alt="Rendered with Typst"></a>
  <a href="#licenses"><img src="https://img.shields.io/badge/Original_code-MIT-555555?style=flat-square" alt="Original code licensed under MIT; see third-party notices"></a>
</p>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<p align="center"><a href="#quick-start">快速开始</a> &nbsp;·&nbsp; <a href="#whats-new">What's New</a> &nbsp;·&nbsp; <a href="#screenshots">模板预览</a> &nbsp;·&nbsp; <a href="#resume-opt">resume-opt</a> &nbsp;·&nbsp; <a href="#interview-prep">interview-prep</a> &nbsp;·&nbsp; <a href="#docs">文档</a></p>

<p align="center">
  <img src="cover.png" width="800" alt="resume-builder — 将真实经历打磨成专业简历">
</p>

**resume-builder 是一个从素材收集到 PDF 交付的 Agent Skill。** 你提供旧简历、目标岗位或零散经历，Agent 主动追问、核对事实、组织内容，再带你选模板、在浏览器中精修。

写作方法论**蒸馏自近百篇小红书高赞简历经验帖**，覆盖中文与英文的 1–2 页求职、实习、比赛和升学简历。你不必先学会写简历，才能开始写简历。

<a id="whats-new"></a>

## What's New

| 新能力 | 使用体验 |
| :--- | :--- |
| **18 套中英文模板** | 中文 9 套、英文 9 套；在画廊中查看完整预览，再选择版式。 |
| **浏览器可视化精修** | 点击文字编辑，增删经历与要点，在同一板块内拖拽排序。 |
| **Typst 实时排版** | 保存后重新渲染，查看实际页数，导出规范命名的 PDF。 |
| **对话与网页协作** | 内容可在 Agent 与编辑器之间继续调整；先写内容，再按模板精修。 |
| **事实追溯与核对** | 查看表述来源，筛选已确认、待确认、缺失阻塞和已省略的内容。 |
| **终版断行与细节规范** | 写作指南 `§10.2` 细化 PDF 实际栏宽下的短尾收行、一行半补实与冗余括注清理。 |
| **[resume-opt](#resume-opt)** | 匹配岗位难题与个人实绩，生成独立投递版简历和适合手机阅读的中文招呼语。 |
| **[interview-prep](#interview-prep)** | 按岗位和轮次练习重点追问，面试前 10 分钟用一页纸速记卡回顾。 |

![可视化编辑器：左侧查看 Typst 实际渲染结果，右侧调整简历结构](assets/screenshots/editor.png)

<p align="center"><sub>真实本地界面 · 虚构演示素材 · 保存后自动重新排版</sub></p>

<a id="quick-start"></a>

## 快速开始

### 1. 让 Agent 安装

将以下内容发送给能够读写本地文件、执行命令并加载 `SKILL.md` 的 Agent：

```text
Fetch and follow instructions from:
https://raw.githubusercontent.com/StoneLL1/resume-builder/main/INSTALL.md
```

[INSTALL.md](INSTALL.md) 面向 Agent，包含目录探测、部署、依赖准备与验证。Windows / macOS 提供自动引导脚本，无需 Node.js 或 XeLaTeX。

### 2. 带上材料，开始对话

```text
请使用 resume-builder，针对这份 JD 帮我制作一页中文简历。
我会提供旧简历和补充经历。请主动追问缺失信息，核对事实后再撰写；
内容充分后打开模板画廊，让我选择版式并在网页中精修。
```

旧简历、JD 和补充材料直接通过对话提供。Agent 会在内容充分后打开网页，你无需逐步安排整个流程。

<a id="features"></a>

## 为什么用 resume-builder

### 会主动问，才写得具体

“参与过项目”只是起点。Agent 会围绕目标筛选素材，通常每批追问 **3–6 个问题**，逐步挖掘职责、难点和成果。例如：

> **你：** 参与过校园报名系统开发。<br>
> **Agent 会进一步确认：** 哪部分由你独立完成？解决了什么实际问题？有没有上线、使用记录或验收结果？

回答会进入事实记录，再用于撰写。明确说“没有”“跳过”或“不写”的内容不会被反复追问。

### 小红书经验，变成可执行的写作规则

经验已沉淀在 Agent 动笔前必读的 [完整写作指南](references/Resume-Writing-Guide-LLM.md) 中，使用时无需登录小红书。核心只保留四件事：

- **围绕目标取舍**：优先展示相关且有证据的经历。
- **写清个人贡献**：问题 → 个人动作 → 结果，不堆职责清单。
- **先有证据，再谈量化**：没有可靠数字，就写上线、采用、验收和交付物。
- **经得起面试追问**：不虚构经历，不放大角色，不把团队成果全算给自己。

### 内容先行，排版随后

先形成与模板无关的内容稿，再根据所选版式精修；换模板后重新检查。项目独立保存，关闭浏览器后可继续编辑，最终交付可投递的 PDF。

<a id="screenshots"></a>

## 模板与界面

### 选版式，先看实际效果

| 中文 · 9 套 | 英文 · 9 套 |
| :---: | :---: |
| ![中文模板画廊](assets/screenshots/gallery-zh.png) | ![英文模板画廊](assets/screenshots/gallery-en.png) |

保留上游布局与字体，支持完整大图预览。Harvard 提供纯黑白版式。所有截图的素材与来源见 [截图说明](assets/screenshots/README.md)。

<details>
<summary><strong>查看全部 18 套模板</strong></summary>

| 分类 | 模板 |
| :--- | :--- |
| 中文 | OrangeX4、Chi CV 原版 / 中文版、Resume NG、Miku CV、Qianxi、Unique CV、Habaneraa、SweetGargamel |
| 英文 | RenderCV Classic / ModernCV / Harvard / Ink / Opal、Basic Resume、ImpreCV、Modern CV、Index CV |

固定版本、来源、字体要求与适配差异见 [模板注册表](assets/templates/registry.md)。切换画廊分类不会修改正文；跨语言选定模板后，由 Agent 翻译、精修与核验。

</details>

<details>
<summary><strong>查看文字块编辑与事实核对</strong></summary>

**文字块编辑** · 点击预览中的字段修改，支持加粗和链接，保存后重新排版。

![就地编辑简历文字块](assets/screenshots/inline-edit.png)

**事实核对** · 查看来源与四种确认状态，由 Agent 在对话中维护。

![事实核对与状态筛选](assets/screenshots/facts.png)

</details>

## 从素材到交付

```mermaid
flowchart LR
    A[目标与素材] --> B[主动追问 · 核对 · 撰写]
    B --> C[选择模板 · 网页精修]
    C --> D[终检 · PDF 导出]
    C -->|换模板后复核| C
```

网页精修完成后，点击 **「完成」** 通知 Agent 终检，再通过 **「导出 → 导出正式 PDF」** 生成 `姓名-目标岗位-电话.pdf`；缺少电话时省略该部分。

<a id="resume-opt"></a>

## 配套子 Skill：`resume-opt`（单岗投递优化 + HR 招呼语）

把已有简历和一份 JD 交给 [resume-opt](skills/resume-opt/SKILL.md)，生成**独立投递版 PDF** 和**中文 HR 招呼语**，也可以只做其中一项。

- **找出最对口的王牌。** 先盘点最难替代的实绩，再对照岗位门槛、核心难题与偏好。重点经历写透取舍和结果，次要经历压缩。
- **母版只读，沿用原版式。** 在 `投递版本/<公司-岗位>/` 生成副本。[render_variant.py](skills/resume-opt/scripts/render_variant.py) 优先使用项目自定义模板，按写作指南 `§10.2` 复核 PDF 断行。
- **招呼语首屏亮出实绩。** 默认 320–450 字，首行 `【标签】` 突出身份和 1–2 项对口证据，正文讲一次关键判断。与简历口径一致，自荐或邮件可按需展开至 500–600 字。

```text
请使用 resume-opt，根据这份岗位 JD 基于我的母版简历生成一份投递版 PDF，
并帮我写一段发给 HR 的中文招呼语。
```

<a id="interview-prep"></a>

## 配套子 Skill：`interview-prep`（面试准备）

收到面试邀请后，把岗位 JD 和当时的投递目录交给 [interview-prep](skills/interview-prep/SKILL.md)。Agent 会只读核对同一目录的 `resume.json`、`resume.pdf`（或实际投出的具名 PDF）、`work/claim-map.md` 和 `work/信息整理.md`。用 `resume-opt` 投过多个岗位，就选这次投出的版本。**也可以直接用任意简历和 JD 开始。**

- **先访谈，再打磨。** 面试官问「报名系统里哪一步是你决定的？」你可以直接口述，也可以在问题下填素材。Agent 再把你的原话整理成参考回答、关键词和答题建议。
- **事实零编造。** 分清个人贡献与团队成果。没有数据就讲做过什么、观察到什么、还有哪些猜测、打算怎么验证。说法有出入时先核实。
- **按岗位和轮次追问。** 默认逐题打分，理顺你的原话，再看关键词重练。也可全真连练，结束后统一复盘。导入外部复盘时保留手改，标出事实冲突。

完整准备会在面试目录里留下 [6 份 Markdown 文档](skills/interview-prep/references/doc-templates.md)，也可以只练其中一项。

| 编号 | 材料 | 用来做什么 |
| :--- | :--- | :--- |
| `00` | 准备总览与时间表 | 倒排练习时间，标出急需核实的事实 |
| `01` | 岗位拆解与人岗匹配 | 对照 JD 选经历，练 1.5–2 分钟自我介绍 |
| `02` | 业务思考与生态洞察 | 练岗位情景题，讲清判断依据和验证方法 |
| `03` | 作品演示与简历深挖 | 排练演示，逐段追问职责、取舍和结果 |
| `04` | 高频问题与反问清单 | 准备动机、协作、HR 问题和想问面试官的事 |
| `05` | 考前速记卡与面试技巧 | 复盘试讲，最后 10 分钟只看一页纸关键词速记卡 |

```text
请用 interview-prep，按这份 JD 和投递目录帮我准备明天的业务面。
先从简历里挑一个项目追问我，等我回答后再一起打磨。
```

按照[安装说明](INSTALL.md)操作，Agent 默认会一起部署 `resume-builder`、`resume-opt` 和 `interview-prep`。

<a id="docs"></a>

## 文档

| 入口 | 内容 |
| :--- | :--- |
| [安装说明](INSTALL.md) | Agent 安装、依赖准备、验证与 runner 接入 |
| [Skill 入口](SKILL.md) | Agent 行为约定与阶段路由 |
| [子 Skill：resume-opt](skills/resume-opt/SKILL.md) | 按具体岗位 JD 定制投递版简历与 HR 招呼语 |
| [子 Skill：interview-prep](skills/interview-prep/SKILL.md) | 面试访谈、简历深挖与考前一页纸速记卡 |
| [写作指南](references/Resume-Writing-Guide-LLM.md) | 按岗位与经历类型组织的写作方法论 |
| [模板注册表](assets/templates/registry.md) | 18 套模板、上游来源与许可 |
| [数据契约](references/data-contract.md) | 简历数据、事实记录与项目目录约定 |

<details>
<summary><strong>项目结构</strong></summary>

```text
resume-builder/
├── SKILL.md                       # Agent 入口
├── INSTALL.md                     # Agent 安装流程
├── README.md / README.en.md        # 中文 / 英文介绍
├── cover.png                      # 原始封面
├── references/                    # 写作指南与阶段说明
├── scripts/                       # 安装、服务、渲染与校验
├── skills/
│   ├── resume-opt/
│   │   ├── SKILL.md
│   │   ├── references/            # jd-decoding.md · resume-tailoring.md · greeting-guide.md
│   │   └── scripts/render_variant.py
│   └── interview-prep/
│       ├── SKILL.md
│       └── references/            # question-design.md · doc-templates.md · mock-and-sync.md
├── tests/                         # HTTP 回归测试
└── assets/                        # 模板、网页、依赖与截图
```

两个子 Skill 都按阶段加载所需指南。每个用途在 skill 之外另建目录，保存 `resume.json`、正式 PDF，以及 `work/` 下的素材、事实追溯表、会话状态和构建文件。

</details>

## 常见问题

<details>
<summary><strong>支持哪些 Agent 和平台？</strong></summary>

Agent 需要能读写本地文件、执行命令并加载 `SKILL.md`。Claude Code、Codex 按各自技能目录接入；OpenClaw、Hermes 等使用其实际 runner 配置。自动安装覆盖 Windows 与 macOS，当前没有 Linux 安装清单。部分模板需要本机原版字体，详见 [INSTALL.md](INSTALL.md)。

当前面向桌面浏览器，支持中文或英文单语 1–2 页简历；不支持手机 / 平板编辑、双语混排、求职信、作品集和多页学术 CV。

</details>

<details>
<summary><strong>数据存在哪里？整个流程都离线吗？</strong></summary>

简历内容与会话状态保存在本地，网页服务仅监听 `127.0.0.1`。默认首次安装只准备运行时，开放字体按所选模板安装；模板与 Typst 包随项目提供。仅有中国大陆网络时，可按 [安装说明](INSTALL.md) 在可联网机器准备离线安装包后转移安装。Agent 对话中的数据处理取决于所用 Agent 和模型服务，本地网页不代表整个 AI 工作流离线。

</details>

<details>
<summary><strong>网页编辑和事实核对有什么边界？</strong></summary>

Agent 与编辑器共享 `resume.json`；同时编辑时以后保存的内容为准，不自动合并冲突。当前没有历史快照回滚、跨板块拖拽、网页上传材料或内置 AI 聊天。

Agent 只使用已确认事实撰写；网页只读展示事实状态，修改措辞不会自动确认事实。导出按钮不拦截未确认项，真实性由写作流程和终检把关。

</details>

## Star History

<a href="https://www.star-history.com/?repos=stonell1%2Fresume-builder&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stonell1/resume-builder&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stonell1/resume-builder&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stonell1/resume-builder&type=date&legend=top-left" />
 </picture>
</a>

<a id="licenses"></a>

## 致谢与许可

感谢小红书简历经验分享者，以及开源模板、Typst、字体与图标项目的维护者。

项目原创部分采用 [MIT 许可证](LICENSE)。第三方资产遵循各自许可，详见 [模板注册表](assets/templates/registry.md)、各模板的 `ATTRIBUTION.md` 和 [运行时说明](assets/runtime-NOTICES.md)。OrangeX4、Chi CV 中文版和 Unique CV 的固定上游版本未声明独立许可证，记录为 `NOASSERTION`，不由本项目 MIT 授权覆盖。
