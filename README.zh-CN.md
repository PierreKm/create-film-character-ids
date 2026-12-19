# create-film-character-ids

[English](README.md) | 简体中文

一个轻量、零依赖的 **Agent Skill**，用于**虚构电影／剧集角色证件、工作证、角色档案与双面纸质影视道具**的设计、生成、局部编辑、协同做旧与视觉验收。

> **适用边界与合规说明**
>
> 本技能仅限**虚构角色、影视道具和非真实用途的创意设计**。
> 严禁用于现实可用证件、冒充真实个人身份或复刻可用防伪核验要素。成品默认保留 `FICTIONAL FILM PROP — NOT VALID ID` 或等效虚构道具标识。

---

## 解决什么问题？

用生图模型制作纸质角色道具证件时，最常见的 4 个翻车点：

1. **多图混用导致人物漂移／选错人**：剧照一多，脸型失真，或多人剧照抓错角色。
2. **错字与擅自编造字段**：随机捏造出生日期、编号、住址或真实政府抬头。
3. **“现代高清头像贴在假古董纸上”**：底卡看似仿古，但人像毛孔过于锐利，打字机字与印章呈现代数码矢量感。
4. **反复抽卡破坏全局**：想修一个小细节，结果整张卡片的版式、文字和磨损全变了。

本技能将实战沉淀为 **69 行渐进式加载主规范（`SKILL.md`）** + 中英双语提示词库与设计验收规范，兼容通用 AI Agent（Antigravity、Claude Code、OpenCode、Codex 等）以及自带画布的生图平台。

---

## 工作流程总览

```mermaid
flowchart LR
    A["逐图查看参考素材"] --> B["分配职责 (唯一 identity_primary)"]
    B --> C["冻结卡面文字合同"]
    C --> D{"选择执行路线"}
    D --> E["新建可读基底"]
    D --> F["局部编辑 / 换头像"]
    D --> G["分层重建"]
    D --> H["仅生成提示词"]
    E --> I["做旧模式 (肖像追平 / 全卡协同)"]
    F --> I
    I --> J["放大视觉验收"]
    G --> K["重开源文件验证图层"]
```

---

## 核心特性

| 机制 | 作用 |
| --- | --- |
| **平台无关的 `[REF_N]` 占位符** | 避免把 `@Image1` 等平台专有语法泄漏给不支持的模型；画布平台映射为 `@ImageN`，通用 Agent 映射为附件图序或本地路径。 |
| **参考图职责分离** | 仅指定**一个** `identity_primary` 锁定五官与年龄，其余图严格区分 `identity_detail`、`layout`、`material` 与 `alternate`（备选保存不参与生成）。 |
| **先看图，不猜文件名** | 强制逐张查看参考图，多人剧照明确目标人物位置，防止素材与需求错配。 |
| **先冻结文字合同** | 记录“位置 → 标签 → 准确内容 → 字体角色”，区分固定印刷、打字机、手写与盖印；不擅自补写未确认的个人信息。 |
| **可读基底（非崭新数码印刷品）** | 初版要求无遮挡重污渍，但复古道具在初版即建立旧纸纤维、轻度氧化与油墨入纸感，避免陷入“底卡太新无法变旧”的死锁。 |
| **双模式物理做旧** | 区分 **肖像追平做旧**（`3A/3B`）与 **全卡介质协同做旧**（`3C/3D`：纸边氧化、折缝磨白裂纹、包边起毛磕碰、打字机色带不均与印章跨台阶断墨、订书钉微锈、整体压低人脸数码锐度——做旧介质而非把人物变老）。 |
| **强制放大视觉验收** | 必须实际查看导出图与人物／核心文字的放大裁切图，不把日志成功或文件存在当作验收通过。 |
| **诚实的能力降级** | 零代码依赖；当前环境若无生图或 PSD 分层能力，只交付当前能力真实支持的成果，不虚报可编辑分层文件。 |

---

## 仓库结构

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
        ├── SKILL.md                           # 精简主流程（69 行）
        ├── assets/
        │   └── design-brief-template.json     # 复杂／分层任务简报模板
        └── references/
            ├── design-spec.md                 # 字体层级、做旧物理、图层结构与验收修复
            ├── prompt-library.md              # 中英双语模板（1–6，含 2A/2B、3A–3D、4A/4B）
            └── project-retrospective.md       # 项目复盘（仅询问来源/经验时按需读取）
```

为避免版权与肖像争议，本仓库不包含任何电影剧照、原始参考图或角色肖像成品图。

---

## 安装方式

### 方式一：Agent Skills CLI（`npx skills`）

```bash
npx skills add PierreKm/create-film-character-ids
```

### 方式二：手动复制到本地 Skills 目录（Antigravity / Claude Code / OpenCode）

```bash
cp -r skills/create-film-character-ids ~/.agents/skills/create-film-character-ids
```

若当前 Agent 在启动时加载技能，安装后请重启或新建会话。

### 方式三：导入 Release 中的 `.skill` 包

在 GitHub **Releases** 页面下载 `create-film-character-ids.skill`，通过目标平台的技能导入功能加载。

### 方式四：仅在画布平台／手动使用提示词

直接查阅 `skills/create-film-character-ids/references/prompt-library.md`，按需复制对应模板，并将 `[REF_1]`、`[REF_2]`……替换为当前平台的引用格式（如 `@Image1`、`@Image2` 或附件顺序）。

---

## 触发示例

- “帮我用这几张参考图制作一张虚构电影角色工作证道具，要有真实旧纸质感并保留虚构道具标识。”
- “只替换这张虚构证件照槽里的人物，锁定所有文字、印章和既有磨损。”
- “这张卡像新印的仿古特种纸，帮我做全卡介质协同做旧，不要把人物变老，也不要改任何文字。”
- “只输出这张虚构双面角色档案卡的文字合同和英文生图提示词，不要调用生图工具。”
- *"Create a fictional vintage staff badge prop for a sci-fi archivist character using these reference photos."*

---

## 本地校验与打包

```bash
python scripts/validate_and_package.py
```

脚本会校验 frontmatter、资源链接、JSON 语法、行数限制、核心流程关键词及压缩包 CRC，并输出 `dist/create-film-character-ids.skill`。

---

## 开源协议

[MIT License](LICENSE)
