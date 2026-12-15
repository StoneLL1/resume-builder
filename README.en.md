<h1 align="center">resume-builder</h1>

<p align="center">Your experience. The right questions. A resume ready to send.</p>

<p align="center">
  <a href="#screenshots"><img src="https://img.shields.io/badge/Templates-18-4D8BC4?style=flat-square" alt="18 resume templates"></a>
  <a href="INSTALL.md"><img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-555555?style=flat-square" alt="Windows and macOS"></a>
  <a href="references/rendering-stage.md"><img src="https://img.shields.io/badge/Rendering-Typst-239DAD?style=flat-square" alt="Rendered with Typst"></a>
  <a href="#licenses"><img src="https://img.shields.io/badge/Original_code-MIT-555555?style=flat-square" alt="Original code licensed under MIT; see third-party notices"></a>
</p>

<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<p align="center"><a href="#quick-start">Quick Start</a> &nbsp;·&nbsp; <a href="#whats-new">What's New</a> &nbsp;·&nbsp; <a href="#screenshots">Gallery</a> &nbsp;·&nbsp; <a href="#resume-opt">resume-opt</a> &nbsp;·&nbsp; <a href="#interview-prep">interview-prep</a> &nbsp;·&nbsp; <a href="#docs">Docs</a></p>

<p align="center">
  <img src="cover.png" width="800" alt="resume-builder — turn your experience into a professional resume">
</p>

**resume-builder is an Agent Skill that takes a resume from source material to an exportable PDF.** Bring an existing resume, a target role, or scattered notes. The Agent asks follow-up questions, verifies facts, drafts the content, and guides you through template selection and browser editing.

Its writing methodology is **distilled from nearly 100 highly liked resume advice posts on Xiaohongshu (Rednote)**. It supports one- to two-page Chinese or English resumes for jobs, internships, competitions, and academic admissions. A polished first draft is not a prerequisite for getting started.

<a id="whats-new"></a>

## What's New

| Capability | What you can do |
| :--- | :--- |
| **18 Chinese & English templates** | Browse nine templates per language and inspect full previews before choosing. |
| **Visual browser editing** | Click text to edit, add or remove entries and bullets, and reorder items within a section. |
| **Live Typst rendering** | Render saved changes, check actual page counts, and export consistently named PDFs. |
| **Conversation & browser workflow** | Continue content work in either interface; draft first, then refine for the selected template. |
| **Traceable facts** | Inspect sources and filter claims by confirmed, pending, blocking, or omitted status. |
| **Final-PDF line-break & polish rules** | Writing guide `§10.2` adds column-width checks to tighten short widow lines, fill out half-lines with verified detail, and trim redundant parentheticals. |
| **Companion sub-skill: `resume-opt`** | Tailors an isolated, layout-preserving PDF for a specific job description and drafts a matching 500–600 character Chinese recruiter outreach message. |
| **[interview-prep](#interview-prep)** | Practice follow-up questions based on the resume you sent and review a one-page keyword sheet in the final 10 minutes. |

![Visual editor with the actual Typst render on the left and resume structure on the right](assets/screenshots/editor.png)

<p align="center"><sub>Actual local interface · Fictional demonstration data · Automatic rendering after save</sub></p>

<a id="quick-start"></a>

## Quick Start

### 1. Ask your Agent to install

Send this to an Agent that can access local files, execute commands, and load `SKILL.md`:

```text
Fetch and follow instructions from:
https://raw.githubusercontent.com/StoneLL1/resume-builder/main/INSTALL.md
```

[INSTALL.md](INSTALL.md) is written for the Agent and covers directory discovery, installation, runtime setup, and verification. Windows and macOS bootstrap scripts are included. Node.js and XeLaTeX are not required.

### 2. Bring your materials and start a conversation

```text
Use resume-builder to create a one-page English resume for this job description.
I will provide my existing resume and additional experience. Proactively ask for
missing information and verify the facts before drafting. Once the content is
ready, open the template gallery so I can choose a layout and refine it in the browser.
```

Provide your resume, job description, and supporting materials in the conversation. The Agent opens the browser when the content is ready; you do not have to direct every step.

<a id="features"></a>

## Why resume-builder

### Better questions lead to specific content

“I contributed to a project” is a starting point. The Agent selects material for your target and typically asks **three to six questions at a time** to clarify responsibilities, challenges, and outcomes. For example:

> **You:** I helped build a campus registration system.<br>
> **The Agent follows up:** Which parts did you own? What problem did you solve? Was it deployed, used, or formally accepted?

Your answers enter the fact record before they inform the draft. Information explicitly marked as unavailable, skipped, or excluded is not repeatedly requested.

### Practical advice, turned into writing rules

The Agent must read the bundled [writing guide](references/Resume-Writing-Guide-LLM.md) before drafting. No Xiaohongshu account or access is required. Four principles guide the work:

- **Select for the target:** Prioritize relevant experience supported by evidence.
- **Show individual contributions:** Problem → personal action → outcome, beyond a list of responsibilities.
- **Evidence before metrics:** Without reliable numbers, describe deployment, adoption, acceptance, or deliverables.
- **Make claims you can explain:** Do not invent experience, inflate ownership, or claim all of a team's results.

### Content first, layout second

Draft independently of a template, then refine for the chosen layout. Changing templates triggers another review. Projects are stored separately and can be resumed after closing the browser, with a PDF as the final deliverable.

<a id="screenshots"></a>

## Templates & Screenshots

### See the layout before you choose

| Chinese · 9 templates | English · 9 templates |
| :---: | :---: |
| ![Chinese template gallery](assets/screenshots/gallery-zh.png) | ![English template gallery](assets/screenshots/gallery-en.png) |

Templates retain upstream layouts and fonts, with full-size previews. Harvard provides a black-and-white layout. See [screenshot provenance](assets/screenshots/README.md) for sources. The current interface, detailed writing guide, and Agent installation instructions are in Chinese; English resume content is supported.

<details>
<summary><strong>Explore all 18 templates</strong></summary>

| Language | Templates |
| :--- | :--- |
| Chinese | OrangeX4, Chi CV original / Chinese edition, Resume NG, Miku CV, Qianxi, Unique CV, Habaneraa, SweetGargamel |
| English | RenderCV Classic / ModernCV / Harvard / Ink / Opal, Basic Resume, ImpreCV, Modern CV, Index CV |

See the [template registry](assets/templates/registry.md) for pinned revisions, attribution, font requirements, and adaptation diffs. Switching gallery categories does not change content. If you select a template in another language, the Agent translates, refines, and verifies the resume.

</details>

<details>
<summary><strong>See inline editing and fact review</strong></summary>

**Inline editing** · Click a field in the preview to edit it. Bold text and links are supported; saving triggers a new render.

![Editing a resume text block](assets/screenshots/inline-edit.png)

**Fact review** · Inspect sources and four confirmation statuses, maintained by the Agent through the conversation.

![Fact review and status filters](assets/screenshots/facts.png)

</details>

## From Source Material to PDF

```mermaid
flowchart LR
    A[Goals & materials] --> B[Questions · Verification · Drafting]
    B --> C[Template · Visual editing]
    C --> D[Final review · PDF]
    C -->|Review after template change| C
```

When editing is complete, use **完成 (Finish)** to notify the Agent for final review, then **导出 → 导出正式 PDF (Export → Export final PDF)**. Files are named `Name-TargetRole-Phone.pdf`, with the phone portion omitted when unavailable.

<a id="resume-opt"></a>

## Companion Sub-Skill: `resume-opt` (Per-JD Tailoring & Recruiter Outreach)

Once you have a master resume from `resume-builder`, use the bundled sub-skill [resume-opt](skills/resume-opt/SKILL.md) (in `skills/resume-opt/`) to generate a **role-specific PDF** and a **ready-to-send Chinese HR greeting message** for a single job description:

- **Recruiter-perspective JD profiling:** Breaks down hard requirements, core tasks, and preferred signals from the JD so space and lead bullets prove what hiring teams screen for first.
- **Non-destructive tailoring with original layout:** Keeps your master resume read-only and creates an isolated copy under `投递版本/<Company-Role>/`. Uses [render_variant.py](skills/resume-opt/scripts/render_variant.py) to reuse the `resume-builder` renderer (preferring project-local templates in `work/templates/<template_id>/` when present) and checks final PDF line breaks against writing guide `§10.2`.
- **Consistent HR outreach message:** Writes a first-person 500–600 character Chinese message with leading `【tags】`, key screening facts, one to two matched proof points, and a behavior-backed self-summary aligned with the tailored resume.

```text
Use resume-opt to tailor my master resume for this job description,
export an isolated application PDF, and write a Chinese recruiter greeting message.
```

<a id="interview-prep"></a>

## Companion Sub-Skill: `interview-prep` (Interview Preparation)

When you get an interview, give [interview-prep](skills/interview-prep/SKILL.md) the job description and the application folder. The Agent checks `resume.json`, `resume.pdf` (or the named PDF you sent), `work/claim-map.md`, and `work/信息整理.md` in that folder without changing them. If you used `resume-opt`, choose the version you sent for this role. **You can also start with any resume and job description.**

- **Interview first, polish second.** “Which decision about the registration system was yours?” Answer aloud or jot down notes under the question. The Agent uses your words to draft a sample answer, memory cues, and practical feedback.
- **Keep every claim verifiable.** Separate your contribution from team results. If you lack metrics, explain what you did, what you observed, what you suspect, and how you would test it. Resolve discrepancies before using a claim.
- **Speak plainly.** Replace buzzwords like “drive impact” with who had a problem, what you did, and what changed. In a mock interview, the Agent asks one question at a time and follows up on your answers.

A full session builds [six Markdown files](skills/interview-prep/references/doc-templates.md) in your interview folder. You can also practice just one part.

| File | Topic | What to practice |
| :--- | :--- | :--- |
| `00` | Overview and schedule | Plan backward from the interview and flag facts to verify first |
| `01` | Role fit | Match your experience to the job and rehearse a 90-second to two-minute introduction |
| `02` | Business scenarios | Explain your reasoning and how you would test it |
| `03` | Demo and resume deep dive | Walk through your work, decisions, trade-offs, and results |
| `04` | Common questions and questions to ask | Discuss motivation, teamwork, and availability. Prepare questions for the interviewer |
| `05` | Review sheet and interview tips | Review feedback, then use a one-page keyword sheet for the final 10 minutes |

```text
Use interview-prep with this job description and application folder to help me
prepare for tomorrow’s hiring manager interview. Pick a project from my resume
and ask me about it. Wait for my answer before helping me refine it.
```

The [installation guide](INSTALL.md) deploys `resume-builder`, `resume-opt`, and `interview-prep` together by default.

<a id="docs"></a>

## Documentation

| Resource | Contents |
| :--- | :--- |
| [Installation](INSTALL.md) | Agent installation, dependencies, verification, and runner setup |
| [Skill entry point](SKILL.md) | Agent behavior and workflow routing |
| [Sub-skill: resume-opt](skills/resume-opt/SKILL.md) | Per-JD resume tailoring and Chinese recruiter outreach messages |
| [Sub-skill: interview-prep](skills/interview-prep/SKILL.md) | Interview practice, resume follow-ups, and a one-page review sheet |
| [Writing guide](references/Resume-Writing-Guide-LLM.md) | Methodology organized by role and experience type |
| [Template registry](assets/templates/registry.md) | All 18 templates, upstream sources, and licenses |
| [Data contract](references/data-contract.md) | Resume data, fact records, and project directory conventions |

<details>
<summary><strong>Project structure</strong></summary>

```text
resume-builder/
├── SKILL.md                       # Agent entry point
├── INSTALL.md                     # Agent installation workflow
├── README.md / README.en.md        # Chinese / English documentation
├── cover.png                      # Original cover artwork
├── references/                    # Writing and workflow guides
├── scripts/                       # Bootstrap, server, rendering, validation
├── skills/
│   ├── resume-opt/                # Companion sub-skill: per-JD tailoring & HR outreach
│   └── interview-prep/            # Interview workflow and document templates
├── tests/                         # HTTP regression tests
└── assets/                        # Templates, web UI, dependencies, screenshots
```

Each resume lives in a purpose-specific directory outside the skill, containing `resume.json`, the final PDF, and a `work/` directory for source materials, the claim map, session state, and build files.

</details>

## FAQ

<details>
<summary><strong>Which Agents and platforms are supported?</strong></summary>

The Agent needs local file access, command execution, and support for `SKILL.md`. Claude Code and Codex use their configured skill directories; OpenClaw, Hermes, and other runners use their own configuration. Bootstrap scripts cover Windows and macOS; no Linux runtime manifest is currently provided. Some templates need original system fonts; see [INSTALL.md](INSTALL.md).

The editor targets desktop browsers and one- to two-page monolingual Chinese or English resumes. Mobile / tablet editing, mixed bilingual layouts, cover letters, portfolios, and long academic CVs are outside the current scope.

</details>

<details>
<summary><strong>Where is data stored? Is the entire workflow offline?</strong></summary>

Resume content and session state are stored locally. The web service listens only on `127.0.0.1`. Default setup prepares only runtimes; open fonts are installed for the selected template. Templates and Typst packages are bundled. For networks that cannot reach the download sources, follow [INSTALL.md](INSTALL.md) to prepare an offline bundle on another machine and transfer it. Data handling in the Agent conversation depends on your Agent and model provider. A local web interface does not make the entire AI workflow offline.

</details>

<details>
<summary><strong>What are the limits of browser editing and fact review?</strong></summary>

The Agent and editor share `resume.json`. Concurrent edits use the most recently saved content; conflicts are not automatically merged. Snapshot rollback, cross-section dragging, browser uploads, and embedded AI chat are not currently available.

The Agent drafts from confirmed facts. The browser displays claim statuses read-only; editing wording does not verify a claim. Export does not block unconfirmed claims, so factual checks remain part of the writing workflow and final review.

</details>

<a id="licenses"></a>

## Acknowledgments & License

Thanks to the Xiaohongshu contributors who shared their resume experience, and to the maintainers of the upstream templates, Typst, fonts, and icon projects.

Original project code is licensed under [MIT](LICENSE). Third-party assets retain their respective licenses; see the [template registry](assets/templates/registry.md), per-template `ATTRIBUTION.md` files, and [runtime notices](assets/runtime-NOTICES.md). The pinned OrangeX4, Chi CV Chinese edition, and Unique CV sources do not declare a standalone license and are recorded as `NOASSERTION`; the project's MIT license does not cover them.
