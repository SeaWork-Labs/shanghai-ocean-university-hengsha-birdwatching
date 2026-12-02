# 杂志级插画资产说明 (assets/images/)

> 本目录存放随 Skill 发布的示例视觉资产,风格统一为水彩 / 淡彩插画。
> **全部为 AI 生成插画,非实拍,不得作为物种鉴定或记录证据。** 对外使用须标注「AI 插画·非实拍」。

## 资产清单

| 文件 | 尺寸 | 用途 | 说明 |
|---|---|---|---|
| `magazine-spread-great-knot-flock.png` | 1536 × 1024 | 杂志跨页 / 公众号封面 | 黄昏滩涂鸻鹬类混群(大滨鹬 + 斑尾塍鹬),左上留白可叠字。**图注写「鸻鹬类混群」**,不逐只定种 |
| `poster-reed-parrotbill.png` | 1024 × 1536 | 竖版海报 / 展览物料 | 晨光中的震旦鸦雀(国二),诊断特征(黑眉纹、浅色脸、长尾、攀苇)准确,上下留白可叠标题 |
| `illustration-xinzhou-wetland.png` | 1536 × 1024 | 内文插图 / 报道配图 | 人工湿地水面低角度视角,须浮鸥(黑顶冠)低飞 + 鹭群 + 鸭群,适合讲「圈围—湿地—生态农业」 |
| `plate-breeding-plumage-shorebird.png` | 1024 × 1024 | 图鉴卡 / 卡片装饰 | 繁殖羽鸻鹬的**版式**示例。**不是**勺嘴鹬鉴定图,图注只能写「繁殖羽鸻鹬类」 |

## 复现 prompt 记录

### 1. magazine-spread-great-knot-flock.png

```
Editorial watercolour and gouache illustration for a nature magazine double-page spread:
a flock of Great Knots (Calidris tenuirostris) and Bar-tailed Godwits feeding on a vast
Yangtze Estuary intertidal mudflat at golden hour, warm low sunlight raking across wet
rippled mud, soft atmospheric haze on the horizon, distant reeds and polder silhouette.
Subject cluster off-centre to the lower right, generous empty wash space upper left for
headline typography. Loose brushwork, translucent washes, watercolour paper texture,
muted ochre-slate-teal palette. print-ready.
Negative: no realistic photo style, no camera sharpness, no drone viewpoint, no text, no watermark, no map elements.
```

### 2. poster-reed-parrotbill.png

```
Vertical exhibition poster illustration in ink wash and soft gouache on textured rice paper:
a Reed Parrotbill (Paradoxornis heudei) clinging sideways to a tall reed stem in early morning
light, distinctive pale buff face with black brow and moustachial stripe, long tapered tail,
a second bird softly blurred deeper in the reedbed. Thin mist, warm apricot light from the left,
cool grey-green reed mass. Strong vertical composition with negative space top and bottom.
Negative: no photo style, no drone viewpoint, no text, no watermark.
```

### 3. illustration-xinzhou-wetland.png

```
Panoramic editorial illustration in soft watercolour and coloured pencil: a managed artificial
wetland at late afternoon, shallow reed-rimmed ponds. A flock of Whiskered Terns (Chlidonias
hybrida) in breeding plumage hawking low over water — full black crown and nape extending to
the eye, white cheeks, dark grey mantle, shallowly-forked tail, dark red-black bill and legs.
Grey herons and little egrets at the far waterline, dabbling ducks mid-distance.
Level eye-height viewpoint, not elevated. Pale gold and sage green palette, wide cinematic
composition with soft negative space upper sky.
Negative: no photo style, no drone or bird's-eye viewpoint, no text, no watermark.
```

### 4. plate-breeding-plumage-shorebird.png

```
Field-guide plate illustration in refined watercolour with fine ink linework: a breeding-plumage
shorebird (generic Calidris-type wader) standing in clean side profile on a wet low-tide mudflat
with shallow reflection and a few brine shrimp, soft diffuse overcast light. Square composition,
single subject centred with generous breathing room, pale ivory paper background with subtle
vignette, museum plate aesthetic, ultra-fine feather detail.
Negative: no photo style, no drone viewpoint, no text, no numbers, no watermark.
```

## 已知局限(重要)

- **生图模型不可靠地渲染单一诊断特征**。本次实测:要求「勺嘴鹬的勺形嘴尖」连续两次均未成功(产出更像弯嘴滨鹬 / 黑腹滨鹬),因此**未收录**该图,改为通用「繁殖羽鸻鹬」版式。
- 结论:**图鉴卡与识别类交付物不要指望生图提供鉴定依据**。需要精确形态时,改用:
  1. 文字辨识要点 + 易混淆种对比表(见 `examples/02-进阶春季迁徙.md`);
  2. 简笔剪影 / 线稿(可人工核校);
  3. 引用公开图鉴或授权照片(须注明来源与版权)。
- 平台会在生成图右下角保留「AI 生成」水印,发布前不要裁掉——它同时起到 AI 内容标识作用。
- 单张生成消耗独立积分,批量出图前先确认数量:**主图 1 张 + 同风格变体 ≤ 3 张**。

## 使用检查清单

- [ ] 图注已标注「AI 插画·非实拍」?
- [ ] 是否避开了精确点位、坐标、堤线走向?
- [ ] 涉及国一 / 国二物种时,文案是否同步脱敏(点位类型 + 数量级)?
- [ ] 是否避免把混群图写成一个种的「实录照」?
