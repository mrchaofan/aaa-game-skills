# 程序化 Groom 与游戏资产实现

## 数据与算法

- 建议表示：`ScalpMesh` 含位置、法线、三角面、UV、各区域密度/长度掩膜；`Guide` 含 group、root binding、控制点、局部截面、发型参数；`Strand` 含 root binding、guide IDs/weights、采样点、半径、切线、颜色属性。将曲线与生成随机种子保留为源，不把渲染三角形当作唯一权威数据。
- 以面积加权抽样、密度掩膜和 Poisson/分层采样获得发根；按指定分缝、发旋、发束或地理区域作局部近邻查询。发根三角形 + 重心权重可在变形时重新求取位置；根部切线/法线构建局部坐标系，避免只绑定世界坐标。
- 导向线可用分段三次 Bézier、B-Spline 或多控制点样条；先按归一化弧长重采样，使用同组近邻加权插值得到候选形状，再恢复候选发根位置、局部旋转、目标长度和根部方向。不要直接平均世界坐标导致发根漂移或越过分缝。
- 使用连续平滑的局部标架（例如 parallel transport frame），在切线垂直平面中添加卷曲、波浪和小幅低频扰动；发根扰动衰减至零。聚束可基于发束中心、距离和弧长权重计算，并保留根位置与发梢分散。由主发束到子发束，再到细碎发。长发须避免曲率突变、错误自交与穿头。
- 细长几何可用专用曲线数据、屏幕对齐窄带、曲线扫掠的带状网格或其他引擎支持表示。不要用每段高边数圆管，否则几何、内存及阴影成本难以伸缩。
- 生成发片时依据 guide 弧长和横向局部标架构建窄带网格，必要时用多条横向列形成曲面；沿弧长设置 v，横向设置 u；使用发束投影/烘焙的纹理覆盖、切线、颜色、深度；测试 Alpha 裁切带来的轮廓与远景闪烁。与骨架或仿真 guide 建立映射。
- 运行时若需要求解，每条 guide 表示为连杆节点与固定根；保持段长、弯曲/扭转、碰撞、局部静止形状及阻尼，先求 guides 后插值渲染发丝。与头皮空间变换、蒙皮顺序一致。发片可用骨骼或导向线变形代理；静态资产不需要自己实现 GPU 求解器。

## 实现选择与导出

| 工作环境 | 优先使用 | 交付注意 |
|---|---|---|
| Blender | Curves + Geometry Nodes：Generate/Interpolate、Clump、Curl、Surface Attachment | 保存可编辑 .blend、核对实际导出能力；普通网格目标可转换 Cards/Mesh 并检查材质 |
| Unreal Engine | Groom Asset + Groom Binding，Strands/Cards/Mesh LOD | 使用受支持的 Alembic 曲线约定及引擎版本，实际验证绑定、光照、LOD、平台能力 |
| Unity 或自研实时渲染器 | 已确认兼容的 strand renderer 或发片/mesh；可研究开源 GPU 毛发实现 | 核对目标平台、渲染管线、依赖和授权；可用曲线格式和仿真数据不等于普通模型格式都支持 |
| 仅程序化网格输出 | 参数化 guides → 可弯曲 hair cards/合适的发丝代理 → 网格材质 | 保留独立源曲线和参数；如无法生成高质量透明覆盖/切线材质，明确视觉限制 |

## 技术参考（官方文档与项目）

- Blender Hair Curves Generation: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/hair/index.html
- Unreal Groom rendering/simulation: https://dev.epicgames.com/documentation/unreal-engine/hair-rendering-and-simulation-in-unreal-engine
- Unreal Hair Physics: https://dev.epicgames.com/documentation/unreal-engine/hair-physics-in-unreal-engine-overview
- Unreal Groom performance: https://dev.epicgames.com/documentation/en-us/unreal-engine/groom-scalability-and-performance-with-unreal-engine
- AMD TressFX: https://github.com/GPUOpen-Effects/TressFX
- Unity Demo Team Hair: https://github.com/Unity-Technologies/com.unity.demoteam.hair
- Marschner et al., Light Scattering from Human Hair Fibers, SIGGRAPH 2003: https://www.cs.cornell.edu/~srm/publications/SG03-hair-abstract.html

参照目标工具当前版本与许可证核实可用功能；以上不表示这些工具已安装，也不随附外部模型或纹理。
