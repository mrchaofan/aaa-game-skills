# AAA Game Skills

**A geometry-first collection of agent skills for high-quality, real-time 3D game asset modeling.**

面向 AI Agent 的 AAA 游戏 3D 建模技能集合。适用于程序化建模、Blender/DCC、CAD/NURBS、图像到 3D 等可以生成可编辑三维资产的工作流。聚焦**建模、对象分件、几何细节、材质、表面状态和模型验收**；不包含玩法、关卡设计、UI、音频或独立游戏运行时系统。

> AAA 是制作目标和验收流程，不是对任何模型、引擎或 Agent 输出质量的保证。

## 核心原则 / Principles

- **Geometry First:** 重要轮廓、开口、接缝、厚度、遮挡、反射和交互结构由真实几何表达。
- **Surface First, Mesh Later:** 光滑复杂硬表面优先通过参数化曲面、曲线、控制网、放样/扫掠和可控离散化表达，避免直接堆叠大量离散顶点和噪音。选择适合对象的表示方法，而非强制所有对象使用 NURBS。
- **Parts & Assembly:** 按真实结构和制造逻辑拆分零件；源部件的独立性与运行时合批分离。
- **Material-first appearance:** 采用 PBR 和可复用材质参数；贴图主要表达微结构、标记、印花和合理烘焙。
- **Reference-driven:** 有参考图和无参考图共用一套建模流程，参考图先验收、锁定，再用实际 3D 渲染对照和修正。
- **Runtime-ready:** 保留可编辑源、高低模、LOD、碰撞代理、尺寸、枢轴和导出契约。以实际目标预算优化，而非统一固定面数。

## 技能目录 / Skill catalog

### 共享建模能力

| Skill | 内容 |
|---|---|
| [3d-modeling-core](skills/3d-modeling-core/SKILL.md) | 参数化曲面、几何优先、参考图及网格验收 |
| [pbr-material-authoring](skills/pbr-material-authoring/SKILL.md) | 可复用 PBR 材质、程序化着色、低贴图依赖 |
| [surface-effects](skills/surface-effects/SKILL.md) | 灰尘、泥土、湿润、磨损、划痕、伤痕、动态遮罩与 Decal |

### 对象建模 / Asset families

| Skill | 内容 |
|---|---|
| [game-vehicle-modeling](skills/game-vehicle-modeling/SKILL.md) | 汽车工业曲面、钣金分件、灯具、机械结构、内外饰 |
| [character-garment-modeling](skills/character-garment-modeling/SKILL.md) | 参数化人体、解剖约束、四边形拓扑、细分曲面、雕刻、独立服装及蒙皮 |
| [hair-fur-modeling](skills/hair-fur-modeling/SKILL.md) | 参数化导向曲线、程序化发丝/Groom、毛皮、发片及 LOD、绑定和仿真 |
| [creature-animal-modeling](skills/creature-animal-modeling/SKILL.md) | 动物与原创生物、皮毛羽鳞、可变形拓扑 |
| [architecture-modeling](skills/architecture-modeling/SKILL.md) | 建筑结构、模块、门窗、楼层与室内外 |
| [prop-modeling](skills/prop-modeling/SKILL.md) | 通用物品、日用道具、硬表面及交互部件 |
| [furniture-interior-modeling](skills/furniture-interior-modeling/SKILL.md) | 家具、软包、柜门、室内陈设 |
| [mechanical-industrial-modeling](skills/mechanical-industrial-modeling/SKILL.md) | 工业设备、机械结构、参数化零件装配 |
| [aircraft-modeling](skills/aircraft-modeling/SKILL.md) | 飞行器、机身、机翼、舱门、起落架、座舱 |
| [watercraft-modeling](skills/watercraft-modeling/SKILL.md) | 船体曲面、甲板、舷侧、舱室及船舶部件 |

### 环境资产 / Environment assets

| Skill | 内容 |
|---|---|
| [terrain-geology-modeling](skills/terrain-geology-modeling/SKILL.md) | 高度场、地貌、岩壁、岩石、洞穴、分块 |
| [vegetation-modeling](skills/vegetation-modeling/SKILL.md) | 参数化分枝、树叶、草丛、植被变体及 LOD |
| [road-infrastructure-modeling](skills/road-infrastructure-modeling/SKILL.md) | 样条道路、立交、高架、桥梁、隧道和轨道 |
| [world-building](skills/world-building/SKILL.md) | 城市或自然场景的三维资产组装、空间关系和分块 |

## 使用方式 / Usage

每个目录都是一个独立的技能包，包含标准 `SKILL.md` frontmatter 和可选的本地参考资料。复制**整个技能目录**到支持 Skills 的 Agent/CLI 所要求的位置；各平台的安装方式可能不同，请遵循该平台说明。不要只复制引用了本地资料的主文件。

建议始终先应用通用建模原则，再加载任务所需的对象专项及材质/表面效果规范。专项可独立触发；不要将本库的全部技能无条件注入所有任务。

示例：

```text
使用 $3d-modeling-core 和 $game-vehicle-modeling，
根据参考图生成一辆可驾驶的写实双门跑车。
先检查参考图，使用连续参数化基准曲面，再切割形成钣金分件，
保留真实缝隙、独立灯组、轮组与内饰。最终由实际模型输出多视角灰模、
反射与参考渲染对照。
```

```text
使用 $character-garment-modeling 和 $surface-effects，
以指定参考图制作可换装的人物模型，
保留独立人体、衣服及共享骨架，附加可随人物蒙皮变形的表面状态。
```

更多组合示例与质量门禁：[docs/composition.md](docs/composition.md)。

## 仓库布局 / Repository layout

```
aaa-game-skills/
├── skills/                        # 可独立使用的建模 Skill
│   ├── 3d-modeling-core/
│   │   └── SKILL.md
│   ├── game-vehicle-modeling/
│   │   ├── SKILL.md
│   │   └── references/
│   └── ...
├── docs/composition.md            # 组合与验收
├── scripts/validate_skills.py     # 结构和本地引用校验
└── LICENSE
```

## 验证 / Validation

```sh
python3 scripts/validate_skills.py
```

校验检查 Skill 的 YAML frontmatter、目录命名、必要字段、本地引用与占位符。它不替代对实际 3D 模型、资源性能和引擎导入的验证。

## 许可 / License

[MIT](LICENSE)。本仓库仅包含原创技能工作流文本及工具，不随附第三方模型、纹理、品牌资产或游戏资产。使用外部参考与资产时，请确认拥有相应权限。
