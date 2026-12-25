# 主动获取技术参考图、提示词与验收

本文件供人物、头部、服装参考驱动建模使用。交互、参考状态、重试预算、版本冻结和拟合验收以 [主 Skill](../SKILL.md) 第 2、3、10 节为准。

## 1. 从需要的几何观测决定要生成什么

先明确设计锚点（用户原始图、已有角色、明确批准或自主确定的原创设计）和交付精度。检查每个关键参数的已知证据和缺失观测：

| 拟合区域/参数 | 优先观测与参考 | 需要避免 |
|---|---|---|
| 头宽、眼距、脸部对称性 | 正面中性表情，额头至下巴与两耳可见 | 广角自拍、头部倾斜、遮脸发束 |
| 颧骨宽度、前突、颊部体积、眼眶 | 左右 3/4、左右侧面，并配合正面；柔和有方向的形体光 | 美颜磨皮、浓妆、完全平光、深硬阴影 |
| 鼻梁、鼻尖深度、下颌角、下巴 | 侧面、3/4；鼻翼必要时轻微仰视 | 只用正面轮廓、张嘴、夸张俯仰 |
| 颅顶、后脑、耳廓、发际线 | 露耳及收发的正/侧/背/俯视图，必要时独立无发技术头模 | 用发量推断颅骨；镜像不对称耳 |
| 人体骨架比例、体宽/体厚 | 全身正/侧/背，规范 A-pose 或项目绑定姿态、相同尺度、清楚关节位置 | 外套掩盖体型、自拍俯视、动态姿势 |
| 肢段或手足关节、服装结构 | 相关局部近景、侧面、背面；含稳定相邻标志与尺度 | 局部图裁切掉配准锚点、手指交叠 |
| 发型 | 保留设计发型的正/侧/背、必要俯视，发际线/分缝特写 | 把发束外轮廓作为头骨轮廓 |
| 服装体积、开口、松量及裁片 | 着装整体与结构特写；独立基础人体技术参考 | 把厚衣轮廓直接当身体外沿 |

实际建立覆盖表：区域、待估参数、现有视图、可靠地标/轮廓及可见性、缺失方向、目标分辨率/姿态、证据来源及下一步。根据参考图的实际像素与目标误差决定所需分辨率；近景头部优先高分辨率单视图，不能用仅几十像素的人脸承担精细拟合。

- 若参考缺失或不适合拟合，主动调用实际可用生图工具，先建立原创设计锚点或以用户图为锚条件生成；不得只写提示词就声称生成了图片。现有图合格则复用，不重复生成。
- 对原始照片/已有身份，补图仅为设计推定或软形态先验，真实缺失区域不能靠生图获得真实几何。原创角色的主动生成设计经准入后可以成为设计目标。真实和设计两类误差、覆盖率、状态独立记录。
- 以观测需求驱动：例如正面已有、颧骨前突弱可辨识，就增加对应侧面/3/4 技术参考，不盲目再生成多张正面。对于光度拟合，优先真实一致的已知布光或控制色彩/曝光的多视图；AI 图的“同一灯光”提示不等于标定，单图不可靠则禁用光度项。
- 生成并验收与建模范围相关的四类图：着装外观与结构、独立基础人体、头部几何、最终发型。独立基础人体采用中性技术白模或贴身不透明基础层，不显露私密部位；未成年角色仅允许适龄、非性化、有遮盖的技术参考。仅做服装时复用已有/指定人体，不强制新建头像。

## 2. 生成工序与统一控制提示词

采用锚点条件编辑/生成：原始观测保持不可变；先锁定身份设计和主要比例，再以原锚点和已经验收的相关视图作为身份/设计条件，逐张生成目标视图。优先高分辨率分开输出，若工具只支持拼图，须确认各格有效分辨率、独立拆分与相同尺度。不要把反复复制上一张生成图当作唯一锚点，避免身份累计漂移。

固定命名与相机约定：yaw 0° 正面；写明 camera sees character's anatomical left/right，90° 为对应侧脸、180° 背面；3/4 为指定方向 45°；pitch 明确从上/下看。不要只用“左侧/右侧”或正负角，以免混淆画面与人物左右。用正交或相同长焦投影、统一高度、视野与裁切；不在图内伪造标尺或相机标定数据。可用真实已知尺寸/外部标定锚点；没有则按相对尺度拟合。

每次调用将下列两段组合：基础控制提示词 + 当前视图专用提示词。按覆盖表填写方括号，去掉无关约束，随生成任务记录实际提示词、输入锚点、工具/可用参数、图像文件和版本。

### 基础控制（所有技术图）

> Create ONE high-resolution technical reference for 3D character geometry, not promotional or cinematic artwork. Target identity/design: [explicit anchor images and locked features], target style: [style], preserve observable facial morphology, age, body ratios, asymmetry and garment construction as required by the current task. Target camera: [front / anatomical left or right 45 or 90 degrees / rear / camera above or below], [orthographic or matched long-focal-length perspective], level camera, consistent framing and relative scale; no wide-angle lens or perspective exaggeration. Subject in [neutral expression/pose or specified bind pose], centered with visible margins around all requested geometry and adjacent registration landmarks. Plain matte contrasting background, sharp focus, controlled soft directional form lighting, no deep cast shadows, bloom, beautifying filters, depth of field, decorative text, borders, watermarks or props. Maintain all locked features from the original anchor; change only the specified camera, occlusion state or design explicitly allowed. Do not mirror anatomical asymmetry. If one view cannot show all landmarks, preserve physically correct visibility rather than drawing through surfaces. Unseen features are proposed design, not measured truth.

### 头部中性几何（基础拟合图）

> Show the same character in a neutral resting expression, lips gently touching, eyes naturally open and gaze in the head's forward direction (not following the camera in profile). Keep head orientation and expression fixed; only move the camera. Pull hair back tightly, expose forehead, temples, eyebrows, orbital rims where visible, both ears in the front view, cheekbones, nose, chin, jawline and upper neck. Preserve observable identity and age. Skin without beauty retouching or exaggerated makeup, diffuse base appearance with gentle light-to-dark gradients that preserve actual facial surface form. Show the entire head including crown and chin with margin. For [specific required view], prioritize [specific landmarks and contour]; don't beautify, flatten the cheeks, smooth away orbital volume, or redesign the nose. Do not use a stylized gray sculpt as the photometric target for an original RGB photograph.

### 颧骨/眼眶/鼻梁/下颌局部观测补图

> Using the same identity anchor, generate a technical [anatomical left/right 45-degree or profile; optional elevated/lowered camera] head view. The specific measurement target is [cheekbone lateral width/anterior projection; orbital rim and eye socket transition; nose bridge/tip and alar contour; mandibular angle/chin]. Make [named visible landmarks] unobstructed and include [ear, nose tip, chin and other stable neighboring landmarks] for camera registration. Keep head posture, neutral expression, face proportions, lighting/exposure and relative scale compatible with the geometry anchor. Use gentle controlled oblique light to reveal volume, not dramatic shadows or exaggerated anatomy. Keep actual anatomy and occlusion; do not paint lines that simulate bones or invent exact dimensions. Produce no annotations and no face redesign.

### 头皮、颅顶、后脑

> Produce a separate unobstructed technical scalp/head geometry view of [same anchor], hair tightly slicked back or absent only for this auxiliary image. Show [crown/back/temple/ear] and neighboring neck/head landmarks, compatible camera and proportions. Preserve face, ears and visible skull contours. Hidden skull geometry is an approximate design assumption. Do not alter the final intended hairstyle or claim that inferred hairless shape was measured.

### 全身着装与独立人体

> Show the complete character in [project bind pose or neutral A-pose], at a matching camera height, projection, ground plane and relative scale. Keep visible head, hands, feet, shoulders, pelvis, limb lengths, asymmetry and garment construction [cut, layers, seams, closures], with margins and a plain background. For the independent base-body set only, show a non-sexual technical smooth featureless mannequin surface or close-fitting opaque seamless base layer, age-appropriate coverage and no exposed intimate anatomy. Remove outer garments/accessories only as necessary to reveal relevant shoulder, torso, hip, limb and joint silhouettes. Do not infer exact body measurements from bulky clothes. Never create explicit anatomical images. Preserve body proportions and pose; match corresponding clothed view.

### 最终发型（独立 Groom 目标）

> Preserve the accepted identity and head proportions. Show the specified hairstyle [style, length, hairline, part, texture, color] in [requested view] with the same expression, projection, scale and neutral lighting. Expose hairline, root direction, temples, crown, whorl, layering and silhouette where physically visible; no face redesign, accessories or sculpted helmet-like hair. Treat hair as a separate grooming asset, not skull geometry.

### 针对失败项重新生成

> Keep original identity/design anchor and accepted views unchanged. Regenerate only [failed view] to resolve [precise issue: e.g., left ear occluded, incorrect camera angle, inconsistent nose shape, cropped crown, changed jaw width, distorted pose, insufficient detail]. Preserve [locked features and anatomical sidedness]. Follow [target view, desired relevant landmarks, expression, camera, framing and lighting]. Do not alter reliable evidence or match a defective candidate mesh.

## 3. 两阶段验收与补图触发

**二维准入：** 实际查看每张图，不以工具成功状态替代视觉检查。

- 身份、年龄段、风格、已知解剖比例、非对称、服装主款和原始设计约束一致；不同发型/去外衣仅允许为了几何可见性。
- 关键部位无遮挡，目标真实边缘和轮廓可分辨；图像分辨率与局部目标误差匹配；姿态、角度、尺度、投影和布光可配准；没有明显美颜、异常解剖、扭曲、镜像、裁切或不相关背景。
- 将头部/皮肤、发丝、眼口、眉睫、服装、配饰和其他遮挡分别记录，标注有效区域、来源和置信度；拒绝/局部补生成失败视图，保留可靠证据。不要对受遮挡区域伪造地标。

**三维准入：** 先生成低频临时网格，估计真实可用的相机参数，计算重投影/轮廓残差并检查区域数据雅可比。判断是参考不一致、相机/表情错误、形状参数表达不足还是观测方向不足。生成图名义角度不等于相机真值；若跨视图存在无法解释的相貌漂移，不强迫同一网格同时匹配互斥的形状。

- 遮挡/透视/视角/清晰度失败：按第 1 节指定缺失观测、调用对应提示词补图；二维复验后才纳入三维准入。
- 相机配准失败：优先修正配准或限制相机自由度，不随意更换身份参考。
- 真正数据不足：按目标参数选择下一有效视角；对真实人物补图仍只能是设计先验。保留弱辨识/不可辨识状态，不能报告真实隐藏深度已测。
- 形状表达能力不足或模型错误：修正实际网格/参数基底，不生成更像错误模型的新参考。
- 参考预算按主 Skill 2.2 共享且有界。新版本通过复验后才冻结；必要变更须记录原因、重跑初始/最佳/当前候选的同版评价，保留前版，不在迭代中不断改变目标。

## 4. 保存与后续对照

保存每张图、实际提示词、来源锚点/版本、相机约定及估计值、姿态、可信区域掩码、覆盖缺口、验收结果及推定区域。后续用真实 DCC/程序渲染作同视角叠图、误差图和灰模；严禁让生图生成的效果图冒充实际网格渲染。以主 Skill 第 3.3、10 节的固定评价与最终导出复验为准。
