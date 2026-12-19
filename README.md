# create-film-character-ids

English | [简体中文](README.zh-CN.md)

A lightweight, zero-dependency **Agent Skill** for designing, generating, locally editing, cohesively aging, and visually inspecting **fictional film/series character ID cards, staff badges, archive records, and double-sided paper props**.

> **Safety & Scope Boundary**
>
> This skill is strictly for **fictional characters, cinema/TV props, and non-real-world creative design**.
> It must **NOT** be used to create real-world identity documents, impersonate real individuals, or reproduce usable government security/verification features. Finished props keep a readable notice such as `FICTIONAL FILM PROP — NOT VALID ID`.

---

## Why This Skill?

Generating believable paper movie props with image models usually fails in four predictable ways:

1. **Identity drift & wrong subjects** when mixing multiple reference stills or group shots.
2. **Garbled text & hallucinated fields** (invented birth dates, ID numbers, real agency headers).
3. **"Modern HD face pasted on fake vintage paper"** — crisp digital studio skin and vector-sharp typography sitting on a faux-aged card.
4. **Destructive re-rolls** where fixing one detail breaks the rest of the card.

This skill distills practical prop-making workflows into a **69-line progressive-loading `SKILL.md`** plus bilingual (`ZH` / `EN`) prompt templates and design specs — portable across general AI agents (Antigravity, Claude Code, OpenCode, Codex) and canvas/image-generation platforms.

---

## End-to-End Workflow

```mermaid
flowchart LR
    A["Inspect Reference Images"] --> B["Assign Roles (Single identity_primary)"]
    B --> C["Freeze Text Contract"]
    C --> D{"Choose Execution Route"}
    D --> E["New Prop (Legible Base)"]
    D --> F["Localized Edit / Swap"]
    D --> G["Layered Rebuild"]
    D --> H["Prompt-Only Output"]
    E --> I["Aging Mode (Catch-Up or Full-Card)"]
    F --> I
    I --> J["Zoomed Visual QA"]
    G --> K["Reopen Source & Verify Layers"]
```

---

## Core Design Principles

| Principle | What It Prevents |
| --- | --- |
| **Platform-agnostic `[REF_N]` mapping** | Avoids leaking tool-specific handles like `@Image1` to agents/models that do not support them; maps cleanly to `@ImageN` on canvas tools or ordered file paths in general agents. |
| **Role-separated references** | Designates exactly **one** `identity_primary` image; other images only supply `identity_detail`, `layout`, `material`, or `alternate` (stored unused). |
| **Inspect images before assigning roles** | Never guess character names or contents from filenames; explicitly identify target positions in multi-person stills. |
| **Frozen text contract** | Locks every label, value, and typography role (`print` / `typewriter` / `handwriting` / `stamp`) before generation and forbids inventing unconfirmed DOBs, addresses, or real government seals. |
| **Legible base (not sterile modern print)** | Keeps the base free of heavy obscuring stains while establishing real paper fibers, subtle edge toning, and ink-into-paper physics early. |
| **Two-mode cohesive aging** | Separates **Portrait-Only Catch-Up Aging** (`3A/3B`) from **Full-Card Cohesive Prop Aging** (`3C/3D`: oxidized edges, worn fold fibers, frayed cloth borders, uneven typewriter/stamp ink breaks, rusted staples, softened optical portrait resolution — without aging the character's face). |
| **Mandatory zoomed visual QA** | Requires actually viewing exported images and zoomed crops of face/text — never treats prompt logs or file existence as passing QA. |
| **Honest capability degradation** | Zero-dependency design: when an agent lacks PSD/layered or image-gen tools, it delivers only what its real capabilities support without claiming editable layers or generated files exist. |

---

## Repository Structure

```text
create-film-character-ids/
├── .gitignore
├── LICENSE
├── README.md
├── README.zh-CN.md
├── scripts/
│   └── validate_and_package.py
└── skills/
    └── create-film-character-ids/
        ├── SKILL.md                           # Lean main workflow (69 lines)
        ├── assets/
        │   └── design-brief-template.json     # Optional brief template for complex/layered tasks
        └── references/
            ├── design-spec.md                 # Typography, aging physics, layer tree, QA & fixes
            ├── prompt-library.md              # Bilingual templates (1–6, incl. 2A/2B & 3A–3D & 4A/4B)
            └── project-retrospective.md       # Background lessons (loaded only when asked)
```

No character stills or copyrighted portraits are bundled in this repository.

---

## Installation

### Option 1: Agent Skills CLI (`npx skills`)

```bash
npx skills add PierreKm/create-film-character-ids
```

### Option 2: Manual Install (Antigravity / Claude Code / OpenCode / Generic Agents)

Copy `skills/create-film-character-ids/` into your agent's global or project skills folder:

```bash
# Common global location (~/.agents/skills/)
cp -r skills/create-film-character-ids ~/.agents/skills/create-film-character-ids
```

Restart or open a new session if your agent loads skills at startup.

### Option 3: Import `.skill` Archive from GitHub Releases

Download `create-film-character-ids.skill` from the repository's **Releases** page and import it through your platform's skill importer.

### Option 4: Canvas / Prompt-Only Usage

Read `skills/create-film-character-ids/references/prompt-library.md` directly and replace `[REF_1]`, `[REF_2]`, ... with your platform's image references (e.g., `@Image1`, `@Image2` or attachment order).

---

## Quick Usage Examples

**English**
- *"Create a fictional vintage staff badge prop for a sci-fi archivist character using these reference photos."*
- *"Replace only the portrait slot in this fictional movie prop ID card without changing any text or wear."*
- *"This prop card looks too digitally crisp—apply full-card cohesive aging while preserving the character's age and all text verbatim."*
- *"Give me only the design brief, frozen text contract, and English prompts for a double-sided fictional dossier prop."*

**中文**
- “帮我用这几张参考图制作一张虚构电影角色工作证道具，要有真实旧纸质感并保留虚构道具标识。”
- “只替换这张虚构证件照槽里的人物，锁定所有文字、印章和既有磨损。”
- “这张卡像新印的仿古特种纸，帮我做全卡介质协同做旧，不要把人物变老，也不要改任何文字。”
- “只输出这张虚构双面角色档案卡的文字合同和生图提示词，不要调用生图工具。”

---

## Validate & Package Locally

```bash
python scripts/validate_and_package.py
```

This checks frontmatter rules, resource links, JSON syntax, line count, required workflow phrases, and ZIP CRC integrity, then outputs `dist/create-film-character-ids.skill`.

---

## License

[MIT License](LICENSE)
