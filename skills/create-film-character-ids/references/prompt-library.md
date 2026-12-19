# 可复用提示词库

按任务只复制需要的模板，替换尖括号内容。

## 平台无关的参考图映射与语言策略

- **占位符映射**：模板统一使用 `[REF_1]`、`[REF_2]`……作为平台无关占位符。
  - 在支持画布引用的生图平台（如 MiniMax Design 等）中，按实际上传顺序替换为 `@Image1`、`@Image2`……
  - 在通用 Agent 或多模态 API 中，替换为明确的图片顺序或本地路径（例如 `Reference Image 1 (path/to/file)` 或“第 1 张附件图片”）。
  - 不要把未映射的 `[REF_N]` 或平台专有的 `@ImageN` 原样发给不支持该语法的模型。
- **提示词语言**：卡面文字为英文，或目标生图模型对英文摄影／旧相纸／排版术语遵循度更高时，优先使用 **English Template**；卡面文字为中文或使用中文优先模型时，使用 **中文模板**。

## 1. 参考图分析

```text
为虚构电影角色证件检查参考图，不识别真实人物身份。
逐张输出：
1. 建议职责：identity_primary / identity_detail / layout / material / alternate。
2. 主体人数；若有多人，描述各人物位置。
3. 与角色连续性有关的脸型、五官、年龄、发型、配饰、伤痕、服装和道具。
4. 头像角度、清晰度、可用裁切范围及需要避开的遮挡。
5. 若为证件，描述画幅、照片槽、字段区、签名、印章、边框、正反面和材质。
6. 与其他参考冲突的地方，以及建议的优先级。
不要补写图片中不可确认的个人资料。
```

## 2. 从参考图新建证件

### 2A. 中文模板

```text
为电影《<电影名>》中的<角色名>制作<证件类型>。交付画面是<画幅>、<单面／双面>、正视平展的完整纸质证件，卡片接近铺满画面。这是虚构电影道具，不是宣传海报，也不是现实可用证件。

参考分工：[REF_1] 是 identity_primary，锁定<五官、年龄和核心辨识特征>；[REF_2] 是 identity_detail，仅补充<发型／眼镜／服装等>；[REF_3] 是 layout，沿用<照片槽、字段区、签名、印章和边框>；[REF_4] 是 material，参考<纸张、印刷与保存状态>。若某项没有对应图片，删除该句。

将目标角色处理为<正面免冠、闭口平静胸像或其他指定姿态>，照片内只出现该角色。保留<必要角色特征>，不加入其他人物、无关前景道具或未经确认的造型。

准确卡面文字及位置：
顶部：<机构与证件标题>
照片下：<姓名>
资料区：
<LABEL>: <VALUE>
<LABEL>: <VALUE>
签名／持有人标记：<内容或形式>
印章：<虚构机构文字及跨压关系>
最底部以可读小字注明：FICTIONAL FILM PROP — NOT VALID ID

字体区分为固定印刷、打字机填写、手写签名和盖印。只使用上述资料，不擅自编造出生日期、身份证号、有效期限或真实政府签发章。初版保持“可读基底”（无遮挡重污渍或大面积撕裂），但若目标是复古道具，即应呈现真实的旧纸纤维、轻度纸边氧化、打字机色带深浅不均与纤维渗墨、钢笔毛边及橡胶印泥的物理入纸感，避免现代矢量字体、半透明数码印章图层、棚拍光面皮肤、HDR 锐化和全图均匀数码噪点。整体呈真实纸质电影道具的平面扫描质感。
```

### 2B. English Template

```text
Create a fictional paper movie-prop <document type> for the character <character name> from the film <film title>. Output a <aspect ratio>, <single-sided / double-sided>, flat, straight-on orthographic scan of the complete card filling nearly the entire frame. This is a fictional film prop, NOT a movie poster and NOT a real-world identity document.

Reference assignments:
- [REF_1] (identity_primary): lock <face shape, facial features, approximate age, and core likeness>.
- [REF_2] (identity_detail): supplement only <hairstyle / glasses / scar / costume details>.
- [REF_3] (layout): follow <photo slot, field zones, border, signature, stamp placement, and front/back layout>.
- [REF_4] (material): match <paper stock, print texture, ink wear, and storage condition>.
Remove any unused reference line before sending.

Portrait slot: render the target character as a <front-facing, neutral, mouth-closed chest-up ID photo> (or specified pose). Only this character may appear inside the photo slot. Preserve <required character features>; exclude additional people, unrelated foreground props, and unconfirmed styling.

Exact card text and placement (spell verbatim):
Top header: <organization and document title>
Under photo: <name>
Data fields:
<LABEL>: <VALUE>
<LABEL>: <VALUE>
Signature / holder's mark: <exact text or mark description>
Stamp: <fictional organization text and slight overlap relationship>
Bottom margin (small readable print): FICTIONAL FILM PROP — NOT VALID ID

Distinguish typography clearly across fixed letterpress/offset printing, typewriter entries, handwritten signature, and stamped ink. Use ONLY the text listed above—do NOT invent birth dates, real ID numbers, expiration dates, or real government seals/emblems. Keep this a LEGIBLE BASE (free of heavy obscuring stains or tears), NOT a sterile modern digital print: for vintage props, establish authentic cardstock fibers, subtle perimeter toning, uneven typewriter ribbon ink absorption, natural pen-ink bleed, and dry hand-stamped rubber ink right away. Avoid sterile vector typography, flat translucent digital stamp overlays, glossy studio skin, modern HDR retouching, uniform digital noise, or heavy stains over the face or text. Authentic vintage paper prop flat-scan look.
```

## 3. 做旧与介质融合

按初版底卡状态二选一：底卡已够旧、仅头像偏新时用 **3A/3B（肖像追平做旧）**；底卡过净、包边笔挺或文字／印章呈现代矢量感时用 **3C/3D（全卡介质协同做旧）**。

### 3A. 肖像追平做旧（中文模板）

```text
以 [REF_1] 为唯一编辑基底，仅处理<照片位置／介质衔接区域>，不重新设计证件。保留原图画幅、全部文字及位置、人物身份与年龄、照片裁切、固定件、印章、签名、边框和既有磨损。

让照片呈现长期保存的旧相纸质感：减弱数码锐化，以有限解析力、轻微层次压缩、不均匀乳剂褪化和非均匀银盐颗粒融合人物微细节。磨损主要落在照片背景、衣服和边角，面部中央保持可辨。做旧的是照片，不是把人物变老。

若还需统一介质：增加轻微照片边缘磨蚀，让少量既有折痕连续经过卡面与照片；印章在光滑相纸上略显干墨断裂，在粗糙卡纸上呈纤维吸墨。核心文字与虚构标识保持可读。

不要现代棚拍光滑皮肤、HDR 锐化、整体失焦、强高斯模糊、全图均匀噪点或浓重污渍。不添加新图案、新文字或新资料。
```

### 3B. Portrait-Only Catch-Up Aging (English Template)

```text
Using [REF_1] as the sole editing base, modify ONLY <the portrait photo surface / photo-to-paper transition>. Do NOT redesign the card. Strictly preserve aspect ratio, all text and exact placement, character identity and age, photo crop, fasteners, stamps, signature, borders, and existing card wear.

Blend the portrait into a genuinely aged archival photograph: reduce modern digital sharpness and glossy skin texture, introduce modest vintage lens resolution, gently compressed tonal contrast, uneven emulsion fading, and irregular fine silver-halide grain integrated into facial/fabric micro-details. Concentrate subtle scratches, dust specks, and wear along the photo background, clothing, and edges while keeping the central face clearly recognizable. Age the photographic MEDIUM—do NOT make the character look older.

To unify the media transition: add subtle abrasion along the photo border, allow existing light creases to pass continuously across cardstock and photo, and render overlapping stamp ink as slightly drier/broken on smoother photo paper versus softly absorbed into matte cardstock. Keep all core text and the fictional prop notice sharp and legible.

Avoid glossy studio retouching, modern HDR sharpening, overall defocus, heavy Gaussian blur, uniform digital noise, or dark stains. Do NOT add new graphics, text, or personal data.
```

### 3C. 全卡介质协同做旧（中文模板）

当底卡像“崭新仿古特种纸”、文字印章像数码矢量图层，或仅照片白边磨旧但人脸仍偏现代高清时使用。`[REF_2]` 为可选的纯材质老化参考，严禁复制其中任何文字、头像或图案。

```text
以 [REF_1] 为唯一内容、文字、排版与人物身份基底，进行全卡物理介质协同做旧，使卡纸、包边、油墨、印章、辅件与黑白／彩色肖像真正像共同保存了数十年。[REF_2]（如有）仅参考旧纸氧化、折缝磨白、包边起毛与油墨老化质感，绝不复制其中的任何文字、人像、邮票币值或图案。

严格锁定原图画幅、全部文字拼写与位置、版式结构、人物身份与实际年龄，以及底部的虚构道具标识。不要重新设计证件，也不要把人物变老。

同步完成以下四层物理老化：
1. 卡纸与包边：沿纸张外缘增加不均匀氧化泛黄与轻度持握暗圈；沿既有折痕做出纤维磨白、细微裂纹与积尘；布边／包边呈现轻微起毛、磨损和四角磕碰，不再笔挺崭新。
2. 油墨与印章入纸感（消除数码矢量味）：铅印字保留轻微压痕与边沿不均；打字机填入字呈现色带干湿深浅不一、个别笔画轻微断墨与粗纤维毛边渗墨；手写签名呈现钢笔墨水渗入纸纤维的自然浓淡；橡胶圆章呈现用力偏压的干墨缺口，并在跨压照片或贴纸边缘台阶时出现物理断墨空隙。
3. 肖像光学与乳剂老化（消除“白边旧但人脸高清”）：整体压低面部、毛发和衣料的现代数码毛孔锐化与高微反差，模拟老式光学冲印小寸照的柔和解析力、轻微抬黑与暖奶油高光、有机不规则银盐颗粒与轻度乳剂褪化；同时保留照片四角轻微磨蚀、翘边阴影和金属订书钉／铆钉周边的微锈氧化与压陷。
4. 贴纸与辅件：纸面褪色变哑光，齿孔边缘软化起毛并有轻微卷边或翘起阴影。

保护面部五官辨识度、核心资料及底部虚构标识 100% 拼写准确且清晰可读。禁止全图高斯模糊、全图均匀噪点、整体褐色滤镜或遮挡核心文字的浓重污渍，不新增任何文字或图案。
```

### 3D. Full-Card Cohesive Prop Aging (English Template)

Use when the base card looks like freshly printed "faux-vintage" cardstock, typography/stamps look like crisp vector overlays, or only the photo border looks worn while the face stays modern HD. `[REF_2]` is an optional material-only aging reference—never copy any text, portrait, or graphics from it.

```text
Using [REF_1] as the sole content, text, layout, and character-identity base, perform FULL-CARD COHESIVE PHYSICAL AGING so the cardstock, edge binding, inks, stamps, fasteners, stickers, and portrait look like they survived decades together in an archival folder. If [REF_2] is provided, use it STRICTLY for physical material aging reference (oxidized paper tone, frayed binding, worn creases, dry ink absorption)—do NOT copy ANY text, names, foreign words, currency, stamps, or portraits from [REF_2].

Strictly lock the aspect ratio, layout, ALL existing text strings with 100% verbatim spelling and positions, character identity and biological age, and the bottom fictional prop notice. Do NOT redesign the card or age the person's face.

Age all four physical layers cohesively:
1. Cardstock & binding: add uneven perimeter oxidation/yellowing and subtle handling patina away from core text; turn crisp fold lines into physically worn creases with whitish exposed paper fibers and faint embedded dust/grime; add light fraying, softened weave, bumped corners, and edge abrasion to any cloth/paper binding so nothing looks freshly trimmed.
2. Ink & stamp physics (eliminate crisp vector look): give fixed printed lettering subtle letterpress ink texture; give typewriter entries uneven ribbon pressure, slight density variation, occasional dry strokes, and organic ink bleed into rough paper fibers; give the handwritten signature natural fountain-pen absorption with faint ink variation; render rubber stamps with uneven hand-pressed pressure, drier/broken ink patches, and a realistic physical ink gap/skip where a stamp crosses a raised photo or sticker edge.
3. Portrait optical & emulsion aging (eliminate "aged border, HD face"): soften modern digital pore, lash, hair, and fabric micro-sharpness across the ENTIRE face and clothing inside the photo to match vintage optical darkroom ID-print resolution; blend in irregular fine silver-halide grain, gently lifted blacks, warm silver-gelatin cream highlights, and uneven light emulsion fading; add subtle edge wear, soft corner lift shadow, and faint rust/oxidation patina plus paper indentation around metal staples/rivets.
4. Stickers/labels: desaturate slightly into matte aged paper, soften perforated teeth with tiny curled fibers, and add subtle edge lift.

Keep the central face clearly recognizable and EVERY text field plus "FICTIONAL FILM PROP — NOT VALID ID" sharp enough to read effortlessly. Avoid global Gaussian blur, uniform digital noise, uniform brown sepia wash, or dark blotches hiding core text. Do NOT add new graphics, foreign text, or personal data.
```

## 4. 替换头像并保护版式

### 4A. 中文模板

```text
以 [REF_1] 的证件为唯一版式与材质基底，仅将<照片槽位置>的人物替换为 [REF_2] 中<位置>的目标角色。[REF_3] 仅作为<角度／服装／细节>补充。

保持原照片槽的位置、尺寸、裁切逻辑、固定件、印章跨压、签名、全部文字、纸张和磨损不变。新头像延续原证件照片的镜头视角、印制方式、颗粒与旧化程度。照片内只出现目标角色，不重新生成整张证件。
```

### 4B. English Template

```text
Using [REF_1] as the sole layout and material base, replace ONLY the person inside <photo slot location> with the target character from <position> in [REF_2]. Use [REF_3] strictly to supplement <angle / costume / detail>.

Preserve the exact photo slot position, dimensions, crop, fasteners, overlapping stamp ink, signature, all card text, paper texture, and existing wear. Match the replacement portrait to the original photo's camera angle, print method, grain, and aging level. Only the target character may appear inside the photo slot. Do NOT regenerate the rest of the card.
```

若工具支持分层编辑，优先替换头像智能对象，而不是使用整图提示词。

## 5. 分层重建任务

```text
将参考证件重建为可编辑的虚构电影道具工程。正面与背面分别成组；纸张、固定印刷、可编辑文字、主头像、隐藏备选头像、印章签名和做旧效果分别独立。

主头像使用 <参考编号与人物位置>，备选头像只保存且不显示。全部核心文字按以下合同逐字录入：<粘贴文字合同>。保留参考的照片槽、边框、字段区、印章与签名关系，但将机构和资料改为已确认的虚构内容。

做旧层不得破坏文字或头像源对象。交付分层源文件、正面 PNG、背面 PNG 或指定的双面展示图，并重新打开源文件验证字体、链接和图层。
```

## 6. 成品视觉复核

```text
作为道具证件质检员，不重新设计图片。逐项报告：
1. 人物是否与主参考一致，照片内是否只有目标角色。
2. 所有核心文字是否准确、完整、可读；列出疑似错字但不要猜改。
3. 照片槽、边框、签名、印章和正反面是否符合简报。
4. 肖像与纸卡是否存在新旧割裂，是否有全图模糊、均匀噪点或过度磨损。
5. 虚构电影道具标识是否存在。
6. 按“必须修复／可选优化／通过”给出最小修改建议。
```
