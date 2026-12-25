# 参考图生成、质量检查与 3D 对照操作规范

适用于参考驱动或新设计的人物、头部和服装。交互规则、技术准入状态及拟合验收以 [主 Skill](../SKILL.md) 的第 2、3、10 节为准；本文件仅提供操作和提示词。

## 1. 建立参考集

- 记录用户身份与风格要求、必需特征、已有模板、实际尺寸、设计授权及未知区域；原图保持不可变。为每张图记录来源（原始观测、批准的设计、生成推定）、用途、版本、视角、相机、姿态、遮挡及可信区域。
- 有图先实际查看，按任务范围确定覆盖缺口；保留有效区域，只补缺失或不合格视图。无人物参考且需新建人物时，按主 Skill 2.1 确定偏好，生成同一身份的主视图锚点与必要辅助图。服装单独任务采用已有或指定人体，不强制新设计相貌。
- 按需形成四类参考：着装整体与局部；独立基础人体（中性技术白模或贴身无缝基础层，不显露私密部位）；头部几何（去除遮脸遮耳发束）；最终发型（发际线、分缝、发旋、发束与轮廓）。未成年角色使用适龄非性化有遮盖技术参考。各组共享身份、体型与可配准姿态，允许辅助几何视图改变头发和衣服的遮挡状态。
- 优先同一锚点条件生成或编辑。按目标选正面、左右侧、背面、左右 3/4、局部近景及必要俯仰视图。统一画面比例、相机高度、投影类型、表情、姿态和基础布光；保留原始姿态图作为对应验收参考。拼图须检查单视图分辨率并拆分保存；不以相同随机种子或名义角度证明图像一致。
- 发现并实际使用可用生成工具；不虚构 API、参数、生成结果。工具不可用时交付相应提示词或按主 Skill 采用替代基准。

## 2. 可复用生图提示词

按任务填充方括号；保留来源身份与用户明确规格。只生成所需参考，不强制固定角度数量。生成图中未知部位的设计推定需独立标注。

### 着装/全身参考

> Create technical 3D character modeling reference images, not promotional artwork. Target style: [realistic or specified stylized target]. Use the same identity from [anchor/reference], body proportions [specification], and garment design [cut, layering, fasteners, seams, materials, accessories]. Produce only [required views]. For technical front/profile/back views use orthographic or matched long focal length, consistent neutral A-pose or project bind pose, scale, ground line, camera height and neutral lighting; show complete required silhouette and structural boundaries without cropping, motion blur, exaggerated perspective or depth of field. Keep observable identity, garment construction, asymmetry and material divisions unchanged. Do not mirror asymmetric details or invent conspicuous new features. Use a clean background without text, watermarks or layout overlap.

### 独立基础人体参考

> Use the same identity and body proportions as [anchor]. Show a non-sexual technical base-body reference with a smooth featureless mannequin surface or close-fitting seamless base layer, no exposed intimate anatomy, and age-appropriate coverage. Remove outer garments, shoes and accessories only as necessary to expose the relevant shoulder, torso, hip, limb and joint silhouettes. Preserve scale, neutral pose, identity and observable anthropometry; do not infer exact measurements from loose garments. Match the required projection and camera framing of the corresponding clothed view.

### 头部几何参考

> Create high-resolution technical character head geometry references in [target style] of the SAME identity from [anchor/reference]. Preserve observable facial identity, apparent age, proportions, forehead, brow ridge, orbital shape, eye spacing, nose bridge/tip/alar shape, zygomatic projection, cheek volume, jaw angle, chin and ear shape. Neutral expression, gently closed lips, forward gaze, minimal cosmetic or lighting effects. Pull hair tightly back to expose forehead, temples, ears and jaw. For required crown/back cranial geometry, use a separate hairless technical head reference without redesigning visible features; unseen anatomy is an approximation. Show the whole relevant head and neck, scalp, chin and ears where visible. Use orthographic projection or matched long focal length, consistent scale, sharp detail, plain neutral background, fixed diffuse lighting with gentle directional form cues. Produce individual [yaw 0°, ±45°, ±90°, 180°; optional ±135° and pitch ±15–30° as required] views. Preserve the same head geometry and expression across views; do not mirror asymmetric features, smooth away cheekbones/orbital structure, distort perspective or add decoration.

### 最终发型参考

> Preserve identity and visible head proportions from [anchor]. Show the specified hairstyle [style, length, hairline, parting, texture, color] in [required views], matching pose, projection, scale and neutral lighting of the geometry set where possible. Clearly show hairline, temples, crown, whorl, root directions, layered volume and silhouette; no face redesign or added accessories. Treat hair as a separate grooming asset, not skull geometry.

### 局部修复

> Preserve all accepted features and the original identity anchor. Correct only [view/region/concrete failure]. Maintain [locked proportions, design, asymmetry, pose, projection and material details]. Do not redesign the character or alter reliable reference evidence to match a faulty 3D mesh.

## 3. 参考图技术检查

实际查看图像及标注，按范围逐项检查：

- 权威约束：身份、年龄段、风格、体型、主款式与已知细节一致；生成推定不覆盖真实观测。
- 解剖与结构：五官、关节、手足、服装版型、开口、层级及装饰合理；风格化以目标设计为准。
- 跨视图：相貌、比例、左右非对称及服装结构相容；发型几何辅助图允许收拢/去发，基础人体图允许移除外衣。不能仅凭外观相似断言深度正确。
- 投影、清晰度、遮挡：视角与尺度可配准，关键部位可见，未知部位标注；先检查 2D 地标和观测覆盖，粗网格可用后再核验相机重投影与轮廓残差。
- 可靠区域独立设掩码：头部/皮肤、头发、眉睫、眼口、配饰、服装和其他遮挡；保留每区域的有效面积或标志点数。

定位不合格视图及区域，以原锚点局部重生或编辑；保留通过检查的参考。按主 Skill 2.2 处理重试预算、READY/PARTIAL/BLOCKED 与版本冻结；按 2.1 决定是否等待设计认可。关键冲突不得用平均质量抵消。

## 4. 实际 3D 对照

- 在实际 DCC 或几何程序中设置参考相机与姿态；先配准尺度、焦距、表情、投影和光照，再判断形状差异。使用实际模型渲染而非生图重绘冒充渲染。
- 保存初始与各外层检查点的同视角渲染、参考并排图、透明叠图、关键点偏差、轮廓差异及局部灰模。独立检查发型设计与颅面几何、服装与基础人体。灰模仅关闭纹理/法线贴图、AO 和后期，保留真实几何法线。
- 按主 Skill 3.3 进行参数化数值更新、分区域诊断、复测与回滚。参考矛盾则核实来源并版本化重建基准；配准问题先修正相机；网格问题修正参数或实际几何；证据不足则标记推定，不强行拟合。开发验证与最终独立测试分离。
- 报告适用的实测结果、参考来源与版本、推定区域、未验证项、实际模型文件及门禁状态。不以外观效果代替几何、拓扑、变形和导出验证。
