# AltRaw 网站文案：简体中文

审核说明：

- `- key: 文字` 是一条文案，左边的 key 不要改。
- 名称后面的 `（0.3.8）` 表示 0.3.8 新增。
- `[文字](网址)` 是链接，`{version}` 会替换成当前版本号。

用 `### id: 标题` 开始功能分区。分区中，@shot 后接截图说明，@media 后接布局名、文件名与图注，@note 为来源。

## 站点

- site.name: AltRaw

- nav.features: 功能

- nav.docs: 文档

- nav.source: GitHub

- nav.home: 首页

- nav.download.page: 下载

- nav.language: English

- nav.download: 下载

- nav.skip: 跳到正文

- nav.label: 主导航

- footer.label: 站点

- footer.issues: 报告问题

- footer.license: 许可证

- footer.copyright: © 2026 AltRaw

- footer.credits: 照片署名


- notfound.title: 页面不存在

- notfound.text: 这个页面不存在，或者已经移动。

## 首页

- home.meta.title: AltRaw：现代 RAW 修图软件，支持 Windows、macOS 和 Linux
- home.meta.description: AltRaw 是免费开源的 RAW 修图软件和图片管理软件，支持 Windows、Apple Silicon Mac 和 Linux。在这里下载安装包、阅读文档或查看源代码。
- home.tagline: 现代 RAW 修图软件
- home.release: 当前版本 {version}，2026 年 12 月 18 日发布。
- home.release.notes: 发布说明
- home.download.windows: 下载 Windows 版
- home.download.windows.note: Windows 10 或 11，x64，Vulkan 1.3
- home.download.mac: 下载 macOS 版
- home.download.mac.note: Apple Silicon，macOS 13.3 或更高版本
- home.download.linux: 下载 Linux 版
- home.download.linux.note: x86_64 AppImage，实验性
- home.checksums: SHA-256 校验值
- home.all: 全部下载
- home.warning: 更新之前，请备份每一个项目文件（.alcd）。0.3.9 以新的压缩格式保存项目，0.3.8 及更早版本可能无法打开这样的项目。在 0.3.8 中使用了清晰度、锐化、径向蒙版或线性渐变蒙版的照片，在 0.3.9 中的观感可能发生变化。
- home.warning.link: 更新之前
- home.older: 历史版本
- home.features: 功能列表
- home.cli: alcedo-cli 命令参考（英文）
- home.screenshot.alt: AltRaw 编辑器，打开了一张草原上羊群的照片，左侧是导航器和矢量示波器卡片，右侧是影调和色调曲线面板

## 下载页

- download.meta.title: 下载 AltRaw：Windows、macOS 和 Linux
- download.meta.description: 下载 AltRaw {version}，支持 Windows、Apple Silicon Mac 和 Linux。
- download.title: 下载
- download.stable.title: AltRaw {version} 稳定版
- download.stable.windows: Windows
- download.stable.windows.note: Windows 10 或 11，x64，.exe 安装包
- download.windows.official: 官方版
- download.windows.official.note: {version}，构建 3021
- download.windows.hotfix: AMD 显卡修复版
- download.windows.hotfix.note: 0.3.8，构建 3017
- download.stable.mac: macOS
- download.stable.mac.note: Apple Silicon，macOS 13.3 或更高版本，.dmg
- download.stable.linux: Linux
- download.stable.linux.note: x86_64 AppImage，实验性
- download.stable.notes.title: 更新之前
- download.stable.note.backup: 先把每一个项目文件（.alcd）复制到安全的位置，例如另一块硬盘。0.3.9 以新的压缩格式保存项目，0.3.8 及更早版本可能无法打开这样的项目。
- download.stable.note.look: 在 0.3.8 中使用了清晰度、锐化、径向蒙版或线性渐变蒙版的照片，在 0.3.9 中的观感可能发生变化。在 0.3.7 或更早版本中编辑过的照片观感会发生变化：ALDRT 取代了 OpenDRT，LMMSE 取代了 RCD 去马赛克。如果已完成作品的观感不能改变，请先用原来的版本导出这些作品。
- download.stable.note.vulkan: 显卡及其驱动必须支持 Vulkan 1.3，请先更新显卡驱动。AMD 显卡须为 GCN 架构或更新的架构。AMD 显卡无法启动 0.3.8 或图像显示错误时，请使用 0.3.9。显卡不支持 Vulkan 1.3 时，请使用 [0.3.8 预览版]({legacy})，它是最后一个带有 CUDA、OpenCL 和 Metal 的版本。
- download.stable.note.linux: Linux：需要 Vulkan 1.3、Wayland 或 X11，以及 glibc 2.35 或更高版本。Ubuntu 上请安装 libvulkan1 和 libopengl0。启动之前用 `chmod +x` 为文件加上执行权限。AI 功能暂不可用，应用内更新不包含 AppImage。
- download.stable.note.report: 遇到问题时，请[在 GitHub 上反馈]({issues})，并附上日志文件夹里的文件（“设置 > 关于”可以打开该文件夹）。
- download.checksums: SHA-256 校验值
- download.notes: 发布说明
- download.older: 历史版本见 [GitHub Releases]({releases})。

## 功能页

- features.meta.title: AltRaw {version} 功能列表
- features.meta.description: AltRaw {version} 的全部功能：RAW 解码、AI 降噪、DCP 相机配置文件、使用 ALDRT 显示变换的场景参考色彩、节点式调色、检视卡片与取色、AI 蒙版、胶片印片光谱胶片模拟、LUT、Vulkan 渲染引擎、支持挂载文件夹和项目维护的图库、搜索、版本与编辑预设、导出和 alcedo-cli。
- features.title: 功能
- features.summary: AltRaw {version} 的全部功能，按领域列出。
- features.contents: 目录

- features.cameras: 支持的相机
- features.formats: RAW 格式

### raw: RAW 处理

@shot Develop 节点的 RAW 解码页：相机配置文件、白平衡，以及识别出镜头的镜头校正，左侧是睡莲照片
- **RAW 解码**：直接打开 Bayer 和 Fujifilm X-Trans RAW、手机和无人机拍摄的 DNG，以及 Nikon Z 8、Z 9、Z 6 III 和 Z 50 II 的高效率 NEF 文件。
- **去马赛克**：Bayer 默认使用 LMMSE，也可选择神经网络。X-Trans 默认使用神经网络，另有传统插值可选。放大到实际像素，比较细枝边缘的颜色和叶片纹理。
@media dm | dm-branch-lmmse.png | LMMSE | dm-branch-net.png | 神经网络
- **高光重建**：部分颜色通道过曝时，利用其余通道估算缺失的颜色。适合处理逆光下的云层、反光和明亮的灯光。所有通道都过曝的部分无法还原原有细节。
- **白平衡**：沿用相机记录的白平衡，或用吸管在照片上选取中性灰，再微调色温和色调。局部冷暖可在调色节点中单独调整。
- **相机色彩与 DCP**：读取 DNG 内嵌的色彩表。使用自备的 DCP 时，在设置中指定文件夹，按相机型号选择配置文件。配置文件中的曲线可以在色调曲线面板继续调整。
- **镜头校正**：自动匹配镜头配置文件，校正畸变、横向色差和暗角。
- **裁剪与旋转**：设置宽高比，拖动裁剪框外侧旋转照片。用参考网格校正地平线。

### denoise: AI 降噪

@media led | lab-led-in.jpg | 输入 | lab-led-public.jpg | RawNIND | lab-led-altraw.jpg | AltRaw
@note Panasonic S5 II, ISO 4000 [降噪实验对比](https://github.com/zidage/alcedo-denoise-lab)
- **降噪与去马赛克**：处理高感光度或需要大幅提亮阴影的 Bayer RAW 时，可在 RAW 解码中同时降噪和还原色彩。查看上图灯带的连续性和暗处的彩色噪点。
- **批量降噪**：复制 RAW 解码设置，粘贴到同组照片。在编辑器和导出结果中查看降噪效果，图库缩略图仍按常规方式生成。
- **模型与平台**：在「设置 > AI 模型」中下载。支持 Windows 和 Apple Silicon Mac，暂不支持 Linux 或 X-Trans。

### tools: 影调与色彩

@shot Color Grade 节点的色调曲线和白色色阶、黑色色阶滑块，左侧是睡莲照片
- **曝光与明暗部**：按曝光挡位调整全图亮度，分别控制阴影、高光、黑色色阶和白色色阶。提亮阴影时可以保留深黑色。
- **色调曲线**：在直方图上编辑 RGB 总曲线或红、绿、蓝单通道曲线。按相对中灰的曝光挡位查看输入和输出值。可选线性、经典数码、Kodak 2383 和 Velvia 50 等曲线预设。
- **选择性色彩**：用 HSL 吸管点选照片中的颜色，在八个色带中分别调整色相、饱和度和明度。全图另有饱和度和自然饱和度。
- **色轮**：分别调整暗部、中间调和亮部的颜色与亮度。用 Offset 改变整体色偏。
- **细节与默认设置**：分别调整清晰度和锐化。为新导入的 RAW 指定曝光、饱和度、色调曲线和镜头校正等默认值。

### nodes: 节点式调色

@shot 节点面板：Develop、五个带蒙版的 Color Grade 节点和 DRT，旁边是日落峡谷照片
- **调色节点**：在 RAW 显影和显示变换之间添加多个调色节点。可把基础影调、人物肤色和背景色彩分开处理，每个节点单独调整曲线、色轮、LUT 和蒙版。
- **图层与蒙版组**：在节点图中连接、命名和调整顺序，或在图层面板中查看同一组调整及其蒙版缩略图。隐藏图层可比较这一步的效果，锁定可防止误删。

### masks: AI 蒙版与参数蒙版

@media cliff | cliff_t_subject.jpg | 主体 | cliff_t_background.jpg | 背景 | cliff_t_sky.jpg | 天空
- **AI 蒙版**：一键选择主体、背景、天空或人物。多人合影中可以单独加入或移除某个人物。选择其他物体时，可以点选、框选或沿物体绘制路径。
- **选区修整**：用加选和减选修正边缘，再调整扩展和羽化。确认前可以逐步撤销，确认后整个选区保存到项目中。复制调整时会跳过 AI 蒙版。
@media range | range-view.webp | 渐变与明度范围
- **参数蒙版**：拖出线性渐变，控制角度和过渡宽度。用径向蒙版圈出椭圆区域，调整中心、大小、旋转和内外羽化。两种蒙版都能反相，也能改变不透明度。
- **明度范围**：在已有选区内设定明暗上下限和过渡柔和度。例如在天空渐变中只选亮云，保留较暗的山脊。
- **色相范围**：用色相区间限定选区，再提高饱和度门槛，排除带有轻微偏色的灰墙和白云。渐变、径向和已保存的 AI 蒙版都可继续按范围细选。
- **模型与许可**：AI 蒙版需要下载模型，Linux 暂不支持。天空模型的训练数据许可尚不明确，商用前请查看模型说明。

### inspect: 示波器与取色

@media inspect | probe-window.jpg | 脸颊、胸花和额头的三个取样点 (Ryan Breitkreutz, Signature Edits)
- **示波器**：在照片旁同时放置最多三个检视工具。用直方图检查曝光分布，波形图查看画面各处的亮度，RGB 分量图比较通道，矢量示波器查看色相和饱和度。
- **固定取样点**：按 P 固定最多四个点。图中 1、2、3 分别取自脸颊、胸花和额头。调整肤色时，可以同时查看两处皮肤和花瓣的 RGB 数值，以及它们在矢量示波器和曲线上的位置。
- **A/B 对比**：并排或用分割线查看原图与当前调整，也可以比较两个版本。缩放、平移到实际像素，再选择从哪一侧读取示波器和取色值。

### color: 色彩管理与 HDR

@media plot | ap1.svg | [CIE 1931](https://doi.org/10.25039/CIE.DS.xvudnb9b) 标准观察者。AP1 为 ACEScc 调色原色，其余三个三角形为输出色域。
- **调色工作空间**：以 32 位浮点精度处理场景亮度和色彩，在 ACEScc（AP1 原色）中调色。完成调色后，可直接切换 ALDRT 和 ACES 2.0 显示变换，保留原有节点和蒙版。
- **色域与显示器**：选用 ALDRT 或 ACES 2.0 时，分别设置 Rec.709、P3-D65 或 Rec.2020 色域、传递函数和峰值亮度。Windows 下可按各显示器的 ICC 配置文件预览。
- **HDR 预览与输出**：支持 PQ 和 HLG。在配备 HDR 显示屏的 Mac 上可直接预览 HDR，分享照片时可导出 Ultra HDR JPEG。

### aldrt: ALDRT 显示变换

@media tower | aldrt-3w.jpg | ALDRT | aces-3w.jpg | ACES 2.0
@note 同一组调色参数，切换显示变换。东京塔，[Duecki1](https://discuss.pixls.us/t/zojo-ji-and-the-tokyo-tower/61159) [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **高光与色彩**：ALDRT 是 AltRaw 默认的显示变换。设计时参考了 Kodak 5207 负片印到 2383 正片上的色彩变化。随着曝光增加，浅色先趋近白色，饱和度较高的颜色保留得更久。
@media sweep | sweep-clip.png | 直接截断 | sweep-aldrt.png | ALDRT
@note 横向为不同色相，从下往上逐级增加曝光，范围为 −3 EV 至 +5 EV。
- **高光滚降**：直接截断时，红、绿、蓝各通道先后达到上限，亮部容易出现色块。用高光滚降控制颜色逐渐褪向白色的速度，用色相流调整高亮处的颜色走向。
@media plot | aldrt-zh.svg | [ALDRT](https://github.com/zidage/alcedo_display_transform) 中性灰阶曲线，SDR 峰值 100 cd/m²，对比度 1.2。
- **亮度映射**：横轴每增加一挡，场景亮度翻倍。曲线在高光处逐渐变平，把更宽的亮度范围映射到屏幕可显示的范围内。调节中灰和对比度可以改变画面主体的亮度和层次。
- **色彩控制**：用纯度调整色彩浓度，用染料耦合控制颜色随亮度变化的程度。接近目标色域边界时，可单独调整色域色相流。

### film: 胶片模拟

@shot 胶片印片打开了负片浏览器并选中 Kodak Portra 800，照片是维多利亚港夜景
- **负片与印片**：从 Kodak、Fujifilm 和 Agfa 的 30 款彩色负片里选择，再搭配 18 种摄影相纸和电影印片胶片。即使使用同一款负片，换用相纸或电影印片，暗部层次和色彩也会不同。
- **负片扫描**：冲洗店交付的数码照片通常来自负片扫描。扫描仪读取底片，再经反相和校色得到照片。想模拟熟悉的冲扫效果，可以跳过相纸和电影印片，直接选择「负片扫描」。
@media prints | mx_portra400_2383.webp | Kodak Vision 2383 | mx_portra400_endura.webp | Kodak Endura Premier | mx_portra400_scan.webp | 负片扫描
@note Kodak Portra 400，摄影 jeremyrh [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **扫描与输出**：沿用自动校色，或单独调整扫描曝光、对比度、黑位和色彩平衡。扫描可通过 ALDRT 输出 SDR 或 HDR，印片输出 Rec.709 SDR。
- **反转片**：以灯箱方式预览 Velvia 50、Velvia 100、Provia 100F、Astia 100F 和 Ektachrome E100。
- **胶片颗粒**：在「风格」中把颗粒强度设为 0% 到 200%。100% 对应所选片种的颗粒度，0% 可关闭颗粒。另可选择 16 mm、35 mm 或 70 mm 画幅。

### luts: LUT 调色

- **自定义 LUT**：将自己的 3D .cube 文件放入用户 LUT 文件夹，保留原有的子文件夹即可。在调色节点中应用 LUT，也可以配合蒙版只改变局部颜色。
- **官方 LUT 包**：在「设置 > LUT」中下载 Spectral Film LUT 和 spektrafilm，共 113 款胶片 LUT。
- **色彩空间转换**：按 LUT 作者的说明选择输入和输出编码，其余转换自动完成。例如使用从 LogC4 转到 sRGB 的 LUT 时，直接指定这两项即可，无需先把 RAW 导出成 Log 图像。
- **编码与预设**：可选 ACES、ARRI LogC、Canon Log、F-Log、V-Log、N-Log、Apple Log、sRGB、PQ 和 HLG 等编码。可为每个 LUT 保存设置，复制调整时一并带到其他照片。
@shot 网格视图的 LUT 浏览器，每个 LUT 都在一张泳池航拍照片上预览
- **LUT 浏览器**：在当前照片上并排预览效果，按来源、品牌或印片材料筛选。选定后可在 0% 到 100% 之间调整强度。

### effects: 颗粒、柔光与光晕

- **独立颗粒**：保留自己的调色，直接在「后期处理 > 纹理」中添加颗粒。无需选择胶片模拟或套用 LUT。用画幅改变颗粒大小，用 0% 到 200% 的强度控制颗粒的明显程度。
@media forest | expose_forest.webp | 林间光束，Kodak Vision3 250D / Duraflex Plus，摄影 bestman8 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **柔光**：在亮处加入柔和的散射光，保留中间调的纹理。用强度滑块控制灯光周围的柔化程度。
- **光晕**：在明暗交界处加入偏红的光晕。夜景中的灯牌和反光边缘尤其明显。
@media soft | hal_soft.webp | 柔光 60，胶片光晕 1 | hal_red.webp | 柔光 0，胶片光晕 8
@note Kodak Vision3 500T / Vision 2383，Signature Edits se034

### history: 版本与批量编辑

@shot 对比视图用分割线比较未调整的照片和当前状态
- **编辑历史**：从任意一步分出新版本，分别命名和比较。历史保存在项目中，关闭软件再打开仍可撤销。
- **编辑预设**：把版本拖入预设区保存，拖回版本区即可作为新版本应用。在图库里可以一次应用到多张照片，也可以通过 .alcpreset 文件分享。
- **选择性复制**：复制完整调色，或单独选择版本、节点、白平衡、镜头校正和裁剪等设置。例如同步同组照片的白平衡，保留各自的构图。

### library: 图库与选片

@shot 图库检查器中的颜色标签、待删除标记和“按自定义标签”筛选
- **RAW 导入**：将存储卡或硬盘中的照片和文件夹拖入影集。拍摄 RAW + JPEG 时，可以只导入 RAW，并跳过影集中已有的文件。
- **挂载文件夹**：让影集跟随磁盘上的文件变化。照片在挂载范围内移动后仍保留编辑记录。按磁盘查看挂载的文件夹，硬盘离线时可重新定位。
- **组合筛选**：同时按拍摄日期、相机、镜头、星级和自定义标签筛选。例如选出某天用某支长焦镜头拍摄的四星照片，再按编辑时间排序，按相机分组。
- **选片与标记**：在自适应行或经典网格中浏览。用颜色标签、星级和待删除标记选片。筛选后，批量评分和粘贴调整只作用于仍然可见的选中照片。
- **项目维护**：重新定位离线磁盘上的文件夹，检查重复记录、缺失文件和已变化的原片。清理项目记录时保留磁盘上的原文件。
- **非 RAW 照片**：也可导入 JPEG、PNG、TIFF 和 OpenEXR，读取内嵌的色彩配置文件。可在输入面板指定色彩空间。

### search: 搜索与 AI 标签

@shot 搜索面板中的命令、相机筛选和照片预览
- **拍摄信息**：组合日期、相机、镜头、焦距、ISO、光圈、快门和评分。输入 iso800 只查 ISO 800，可在搜索窗口预览结果。
- **自然语言搜索**：直接描述画面，例如「海边的日落」。搜索和自动打标签需先下载并启用多语言模型。Linux 上仍可使用拍摄信息搜索。

### export: 导出

@shot 图库的导出标签页：预设、导出位置、文件命名和元数据
- **文件格式**：导出 JPEG、Ultra HDR JPEG、8 或 16 位 PNG、8 至 32 位 TIFF，以及 16 或 32 位浮点 OpenEXR。
- **尺寸与预设**：按长边、边界框或打印尺寸和 DPI 设置输出。选择网页、社交媒体、打印或存档所需的参数并保存为预设。
- **文件名与隐私**：用拍摄日期、相机、镜头、评分和序号组合文件名。分别选择是否保留 EXIF、ICC 和 GPS 信息。相机和镜头序列号以及编辑历史不写入文件。
- **导出队列**：批量导出时，缺失原片的项目留在队列中，其余照片继续导出。

### engine: GPU 预览

- **交互预览**：拖动滑块时实时预览，松开后查看完整画质。放大时按实际像素检查焦点、噪点和锐化边缘。
- **显卡与驱动**：Windows、Apple Silicon Mac 和 Linux 版均需 Vulkan 1.3。Linux 版为实验性版本，暂不支持 AI 功能。

### cli: 命令行与自动化

- **alcedo-cli**：通过脚本打开项目、导入、搜索、评分、渲染预览和批量导出。用 alcedo-cli schema 查询参数和返回值。
- **智能体编辑**：允许智能体在后台操作项目，或接管当前编辑窗口。接管期间仍可缩放、平移和查看示波器。可以随时停止接管，在历史中检查或撤销调整。

### models: AI 模型

- **下载**：在「设置 > AI 模型」中查看模型大小、许可证和下载进度。Linux 暂不支持 AI 功能。

### app: 应用

- **界面语言**：英文和简体中文。
- **欢迎页**：最近的项目以预览显示，包括前几张照片组成的封面、照片数量、已编辑照片数量和拍摄日期范围。
- **后台任务**：顶部工具栏中的状态灯在有任务运行或出错时展开。点击状态灯可以展开或收起。
- **侧面板**（0.3.8）：拖动编辑器两侧面板的边缘可以调整宽度，拖过最小宽度即可折叠面板。
- **错误提示**（0.3.8）：错误统一显示在一个提示中，包含原因和可复制的详细信息：渲染错误、导出队列中失败的照片、导入和保存失败，以及 AI 蒙版、AI 标签、LUT、AI 模型和挂载文件夹的错误。
- **日志**：“设置 > 关于”可以打开日志文件夹，旧的日志会话会自动清理。

### requirements: 系统要求

AltRaw 支持 64 位 Windows、Apple Silicon Mac 和 x86_64 Linux，均使用 Vulkan 1.3。

- **Windows**：Windows 10 或 11，x64，显卡及驱动需支持 Vulkan 1.3。
- **macOS**：macOS 13.3 或更高版本，Apple Silicon（M1 或更新）。Vulkan 通过 MoltenVK 运行，MoltenVK 随应用提供。
- **Linux**（0.3.8）：实验性。x86_64，需要 Vulkan 1.3 驱动，可用于 Wayland 或 X11 会话。AppImage 在 Ubuntu 22.04 上构建，可以在 glibc 2.35 及以上的发行版上启动。需要发行版提供 Vulkan 加载器和 libOpenGL（Ubuntu 上是 libvulkan1 和 libopengl0）。目前只在软件 Vulkan 驱动上运行过。应用内更新只覆盖 Windows 和 macOS，Linux 请从发布页面下载新的 AppImage。
- **不支持 Vulkan 1.3 的显卡**：请使用 [0.3.8 预览版](https://github.com/zidage/AltRaw/releases/tag/v0.3.8-preview)，它是最后一个带有 CUDA、OpenCL 和 Metal 的版本。
- **内存**：至少 8 GB，大型图库建议 16 GB 或以上。
- **应用内下载**：AI 模型和胶片 LUT 需要在“设置”中单独下载。
- **从 0.3.8 升级**：更新之前请备份每一个项目文件（.alcd）。0.3.9 以新的压缩格式保存项目，0.3.8 及更早版本可能无法打开这样的项目。在 0.3.8 中使用了清晰度、锐化、径向蒙版或线性渐变蒙版的照片，在 0.3.9 中的观感可能发生变化。
- **从 0.3.7 或更早版本升级**：更新之前请备份每一个项目文件（.alcd）。0.3.8 及之后的版本一旦打开项目就会修改项目文件，这个修改无法撤销。在 0.3.7 或更早版本中编辑过的照片观感会发生变化，因为 ALDRT 取代了 OpenDRT，LMMSE 取代了 RCD。更新后缩略图会重新渲染。0.3 无法打开 0.2.9 及更早版本的项目。

### components: 开源组件

AltRaw 以 Apache License 2.0（Apache-2.0）发布，使用了以下项目。0.1.2 到 0.3.8 预览版之间的版本以 GPL-3.0-only 发布。AI 降噪模型沿用 RawNIND 权重的许可证，以 GPL-3.0 和 CC BY 4.0 发布。完整列表和许可证见 [THIRD_PARTY_NOTICE.txt](https://github.com/zidage/AltRaw/blob/main/THIRD_PARTY_NOTICE.txt)。

- **RAW 与元数据**：LibRaw、Lensfun。
- **图像与数据**：OpenImageIO、OpenCV、OpenColorIO、DuckDB。
- **界面**：Qt、QuickQanava。
- **GPU**：Vulkan、MoltenVK。
- **色彩**：ACES 2.0 输出变换（aces-core）、rawtoaces-data。ALDRT 依据 Naka 与 Rushton（1966）的色调曲线、ITU-R BT.2390 和 BT.2408，以及 ACES Reference Gamut Compression 编写。
- **胶片**：Jan Lohse 的 spectral_film_lut、Andrea Volpato 的 spektrafilm、fotufilm-engine、Realistic Film Grain Rendering（IPOL 2017）。
- **AI**：SAM 2.1、S3OD、DINOv3、CLIP、RawNIND（UtNet2）、ONNX Runtime、DirectML。
- **去马赛克**：依据 Zhang 与 Wu（2005）编写的 LMMSE、DemosaicNet（Gharbi 等，2016）。
- **高光重建**：依据 Zhang 与 Brainard（2004）编写。
- **商标**：ACES 是美国电影艺术与科学学院（A.M.P.A.S.）的商标。AltRaw 是独立项目，与 A.M.P.A.S.、Academy Software Foundation 以及本页提到的其他作者均无关联，也未获得其背书。Kodak、Fujifilm 等胶片名称是其所有者的商标，仅用于标明胶片印片所模拟的胶片。

### credits: 照片署名

来自 discuss.pixls.us 的照片以 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可使用，展示这些照片的截图同样以该许可共享。

- **Arches National Park (Utah, USA)**：作者 LaurentFromSF，discuss.pixls.us，CC BY-SA 4.0。
- **日落时的峡谷**：作者 jeremyrh，discuss.pixls.us，CC BY-SA 4.0。
- **Aqueduct in the Bergpark**：作者 mino，discuss.pixls.us，CC BY-SA 4.0。
- **LUT 浏览器**：照片由 Ryan Breitkreutz（@ryanbreitkreutz）拍摄，来自 Signature Edits 免费 RAW 照片。
- **首页**：zidage。

- **色度图**：根据 [CIE 1931 标准观察者数据](https://doi.org/10.25039/CIE.DS.xvudnb9b) 绘制，CC BY-SA 4.0。
- **字体**：[Manrope](../../assets/manrope-OFL.txt)，SIL OFL 1.1。
