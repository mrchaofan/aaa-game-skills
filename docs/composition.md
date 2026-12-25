# Skill composition and quality gates / 技能组合与验收

每个 Skill 可独立工作；组合时由通用原则约束流程，专项对象负责结构细节，材质及表面效果作为正交维度。不要重复执行相同的参考图门禁或验收步骤。

## 典型组合

| 任务 | 专项组合 |
|---|---|
| 高精度玩家汽车 | 3d-modeling-core + game-vehicle-modeling + pbr-material-authoring |
| 可换装人物和局部表面状态 | character-garment-modeling + surface-effects |
| 动物或虚构生物 | creature-animal-modeling + pbr-material-authoring |
| 办公楼与家具 | architecture-modeling + furniture-interior-modeling + prop-modeling |
| 复杂机械设备 | mechanical-industrial-modeling + pbr-material-authoring |
| 山地城市局部 | terrain-geology-modeling + road-infrastructure-modeling + architecture-modeling + vegetation-modeling + world-building |
| 近景飞行器或船舶 | aircraft-modeling 或 watercraft-modeling + 3d-modeling-core + pbr-material-authoring |

## 共享统一流程

1. **Contract** — 对象、参考、真实比例、观察尺度、单位、目标格式及性能预算。
2. **Reference** — 有图/无图只在获取阶段区分；合格真实参考作为锚点；生成视图仅辅助、检查并锁定。没有可用生图工具时用尺寸或灰盒替代并说明。
3. **Blockout** — 在确认比例、主轮廓、硬点和装配关系后才增加精度。
4. **Surface / geometry** — 根据对象采用参数曲面、细分、有机雕刻、程序化生成等合适技术；重要分件、开口、曲面、厚度与真实结构通过几何表示。
5. **Material** — 使用共享 PBR 材质和必要纹理；将动态污渍、积灰、润湿、磨损等与基材解耦。
6. **Runtime model** — 按近远景精度、目标引擎和预算生成游戏网格、LOD、碰撞代理及必要枢轴、蒙皮和配置。
7. **Actual render & QA** — 实际模型同视角渲染、灰模、条光/曲面、装配、拓扑、必要交互、引擎导入和预算检查。
8. **Deliver** — 可编辑源、交换格式、参考版本、资产清单、验证证据、已知限制；不得将未验证内容称为完成。

## 失败定位

- 参考本身错误：修复/重新生成辅助参考，不改用户权威原图。重新验收受影响视图。
- 尺度、相机或姿态偏差：先配准，重渲染后再评估几何。
- 曲面或轮廓错误：回到硬点、参数曲面、控制网和局部装配。
- 材质或光照错误：检查真实通道、纹理、坐标和反射设置。
- 几何穿插、边界、动态变形错误：修复相关模型，复测受影响姿态、零件和视角。
- 性能不达标：分析实际预算、优化几何/材质/透明、合批及 LOD；不能在核心资产 LOD0 用不合格贴图假冒重要结构。

## 建模质量门禁

每项记录通过、失败或未验证，关键缺陷不可用其他项得分抵消。

| Gate | 证据 |
|---|---|
| 参考与比例 | 多视角、已知尺寸、原图/生成推定区分 |
| 几何结构 | 灰模、无贴图、网格、局部剖视/分件（适用时） |
| 曲面与轮廓 | 反射/高光、曲率连续、轮廓对照（适用时） |
| 材质 | 实际 PBR 渲染、贴图/通道、表面尺度 |
| 部件/变形 | 装配、枢轴、必要的开合/蒙皮姿态 |
| 实时资产 | 实际 LOD、三角面、材质/纹理、碰撞、导出 |
| 来源与交付 | 文件可打开、设计/版本、假设、测试证据、限制 |

通用门禁只要求适用项目；工具缺失或目标不要求的检查应标注，而不是虚构成功。
