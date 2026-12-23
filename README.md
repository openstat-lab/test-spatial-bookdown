# 空间计量经济学：GeoDa 与 R 实践

**[📖 在线阅读讲义](https://openstat-lab.github.io/test-spatial-bookdown/)** · [第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) · [第二章](https://openstat-lab.github.io/test-spatial-bookdown/02-spatial-data-weights.html)
**[📖 在线阅读讲义](https://openstat-lab.github.io/test-spatial-bookdown/)** · [第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) · [第二章](https://openstat-lab.github.io/test-spatial-bookdown/02-spatial-data-weights.html) · [第三章](https://openstat-lab.github.io/test-spatial-bookdown/03-spatial-autocorrelation.html)

> 在线链接在 GitHub Pages 成功部署后生效。当前版本包含已生成的 HTML，无需先运行 R。
> 在线链接在 GitHub Pages 成功部署后生效。仓库已包含生成好的静态 HTML（`docs/`），无需先运行 R 即可阅读；所有公式由 MathJax v3 渲染（需联网加载 CDN）。

本讲义基于 Luc Anselin 的空间数据分析与空间计量教学思路，围绕真实空间数据（Columbus、POLICE）组织 GeoDa 图形界面操作、R 代码复现、统计检验与结果解释。当前版本包含前三章，每章均提供“学习目标 → 实验步骤 → R 代码与输出 → GeoDa 对照 → 常见报错 → 作业验收”的完整闭环。

## 章节

| 章节 | 内容 | 在线阅读 |
|---|---|---|
| 第一章 | GeoDa 界面与基础操作 | [阅读第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) |
| 第二章 | 导入空间数据与空间权重（Columbus / POLICE） | [阅读第二章](https://openstat-lab.github.io/test-spatial-bookdown/02-spatial-data-weights.html) |
| 第一章 | GeoDa 软件界面与基础操作（12 个功能区 + 实操验收） | [阅读第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) |
| 第二章 | 导入空间数据与构建空间权重（Columbus / POLICE，Queen / Rook / 5NN） | [阅读第二章](https://openstat-lab.github.io/test-spatial-bookdown/02-spatial-data-weights.html) |
| 第三章 | 空间自相关分析：全局 Moran's I、三种推断、空间滞后与 Moran 散点图 | [阅读第三章](https://openstat-lab.github.io/test-spatial-bookdown/03-spatial-autocorrelation.html) |

## 特色

- 左侧多级章节目录：滚动时自动高亮当前小节，支持折叠、点击定位与手机端展开。
- 真实空间数据：`data/columbus.*`、`data/police.*`。
- GeoDa 实操与 R 代码对照，附矢量专题地图和验收标准。
- `docs/` 已包含静态网页，GitHub Pages 选择 `main /docs` 发布。
- **左侧多级章节目录**：滚动时自动高亮当前小节，支持折叠、点击定位与手机端展开；右侧提供本页小节目录。
- **真实空间数据**：`data/columbus.*`（49 个社区，ID 为 `POLYID`）与 `data/police.*`（82 个县，ID 为 `FIPSNO`），`.shp/.shx/.dbf/.prj/.csv` 配套齐全。
- **GeoDa 实操与 R 代码对照**：每章实验同时给出 GeoDa 操作路径与 `sf` + `spdep` 的 R 代码，并附实际运行输出（`r-output` 块）。
- **公式规范排版**：Moran's I、期望、方差（正态/随机化）与置换 p 值等公式用 MathJax 渲染，行间公式置于 `.math-block` 容器。
- **矢量专题地图与教学重绘**：`docs/fig/` 下包含矢量边界图、专题地图与按原图重绘的 SVG 步骤示意图（可用 Inkscape 修改）。
- **原图证据优先**：第三章 3.A 专项实操完整展示 71 张 GeoDa 原始操作截图，标注版仅作阅读辅助（详见下文）。
- **动态交互图**：第三章提供 Columbus / POLICE 的 Moran 散点图、空间滞后、置换分布、邻接网络等交互面板（`docs/fig/ch3/ch3-widget.js`）。
- **`docs/` 已包含静态网页**：GitHub Pages 选择 `main / docs` 发布即可。

## 发布
## 目录结构

将本压缩包**内部文件**复制到仓库根目录（不是再套一层文件夹），确保根目录有 `docs/index.html`，然后 Commit / Push。仓库 Settings → Pages → Deploy from a branch → `main` / `docs`。
```text
.
├── index.Rmd / 01-geoda-interface.Rmd / 02-spatial-data-weights.Rmd / 03-spatial-autocorrelation.Rmd
├── _bookdown.yml / _output.yml           # bookdown 配置
├── make.py / make_vector.py              # 静态站点与矢量图生成脚本
├── check-site.py                         # 站点与本地链接自检
├── data/                                 # Columbus 与 POLICE 空间数据（shp/shx/dbf/prj/csv）
├── columbus/ / police/                   # 同上数据的副本目录
├── fig/                                  # 根目录图片（与 docs/fig 对应）
├── docs/                                 # GitHub Pages 静态站点
│   ├── index.html
│   ├── 01-geoda-interface.html
│   ├── 02-spatial-data-weights.html
│   ├── 03-spatial-autocorrelation.html
│   ├── style.css / navigation.js
│   ├── data/                             # 网页可下载的数据副本
│   └── fig/
│       ├── ch3/                          # 第三章交互图数据、SVG 图与 ch3-widget.js
│       ├── ch3-original/                 # 第三章 71 张 GeoDa 原始操作截图
│       ├── ch3-annotated/                # 第三章 26 张红框编号辅助标注图
│       ├── ch3-workflow/                 # 第三章 17 张 SVG 步骤示意图
│       ├── workflow/                     # 第二章 11 张 SVG 操作示意图
│       ├── original-workflow/            # 第二章 11 张 GeoDa 原始操作截图
│       ├── original-visualization/       # 第二章 18 张 GeoDa 原图
│       └── vector-visualization/         # 第二章 18 张 SVG 数据重绘图
└── GeoDa-original-interface-reference.pdf # GeoDa 1.22.1 原始界面参考资料
```

## 数据与参考
## 各章内容说明

Columbus 和 POLICE 来源于团队提供的教学数据压缩包。课程教学思路参考 Luc Anselin 空间数据分析与空间计量方法；不要将观察到的空间相关直接解释为因果效应。
### 第一章：GeoDa 软件界面与基础操作

对应 `docs/01-geoda-interface.html`。依据团队提供的 GeoDa 1.22.1 LaTeX 资料整理，覆盖界面概览、菜单栏、浮动工具栏、数据输入、属性表、空间权重管理、地图与地理可视化、EDA、空间自相关、时空分析、空间回归与 Clusters 菜单（1.1–1.12），每节配界面截图与实操验收要点。

## 第二章补充：POLICE 空间数据获取与合并
### 第二章：导入空间数据与构建空间权重

第二章新增 11 张根据团队操作截图重新绘制的 SVG 教学图，位于 `docs/fig/workflow/`。在线网页 `docs/02-spatial-data-weights.html` 中新增 **2.A 专项实操**，左侧目录支持跳转与滚动高亮。SVG 可使用 Inkscape 修改。
对应 `docs/02-spatial-data-weights.html`，包含：

图示是结构化教学重绘，不是 GeoDa 原界面的逐像素复刻。
- **2.1–2.12 实验主线**：认识 Columbus / POLICE 数据 → GeoDa 导入 Shapefile → 查看属性表与 ID → 制作犯罪率专题地图 → 创建 Queen / Rook 权重 → 创建 5 近邻权重 → R 读取与复现权重 → 检查权重与数据是否匹配 → GeoDa 与 R 结果对照 → 常见报错与验收。
- **2.13 完整数据可视化**：18 张 GeoDa 原图（`docs/fig/original-visualization/`）+ 18 张 SVG 数据重绘图（`docs/fig/vector-visualization/`），覆盖平行坐标图、气泡图、三维散点图、散点图、散点图矩阵、条件地图、条件散点图、条件箱线图、条件直方图、箱线图、直方图。原图用于操作示范，SVG 用于可缩放统计图教学；条件地图 SVG 仅为分组汇总示意。
- **2.A 专项实操（边界与 CSV 合并，11 步）**：`docs/fig/original-workflow/` 的 11 张 GeoDa 原始操作截图与 `docs/fig/workflow/` 的 11 张 SVG 教学图逐步对照。SVG 是结构化教学重绘，不是 GeoDa 原界面的逐像素复刻，可用 Inkscape 修改。

### 第三章：空间自相关分析（Moran's I 与空间滞后）

## 第二章：完整数据可视化补充
对应 `docs/03-spatial-autocorrelation.html`，包含：

新增 18 张 GeoDa 原图 + 18 张 SVG 数据重绘图，位于 `docs/fig/original-visualization/` 与 `docs/fig/vector-visualization/`。第二章 2.13 节可逐图查看。原图用于操作示范，SVG 用于可缩放统计图教学；条件地图 SVG 仅为分组汇总示意。
- **3.1–3.12 实验主线**：从邻接表 `nb` 到权重对象 `listw`（B / W / C / U / minmax / S）→ 全局 Moran's I 公式与检验框架（正态、随机化、置换三种推断）→ Columbus 正态与随机化推断 → 置换检验与参考分布 → POLICE 数据空间自相关 → 空间滞后变量 `lag.listw` → Moran 散点图 → GeoDa 对照操作 → 常见报错与验收。所有 R 代码均在 R 4.6.2 + `spdep` 上实际运行，网页中给出对应输出。
- **3.A 专项实操：GeoDa 创建权重与 Moran 散点图（原图逐步）**，位于 `docs/03-spatial-autocorrelation.html#s3.workflow`，按“创建权重（步骤 1–5）→ 全局 Moran 散点图（步骤 6–11）→ 相关图/距离散点图（步骤 12）→ Cluster Maps 局部 LISA（步骤 13–16）”组织，每一步同时给出 GeoDa 原始截图与 SVG 示意；其余 Cluster Maps 方法以 7 个可展开图组（`<details>`）完整收录。截图使用 POLICE 数据（82 县，ID 为 `FIPSNO`，变量 `police`、`pop`），本章 R 代码主要使用 Columbus（49 社区，ID 为 `POLYID`），两者 GeoDa 菜单路径相同。

第三章 3.A 的图片资产区分如下（**原图是操作证据，标注图与 SVG 只是辅助**）：

### 第二章：空间数据获取原图
| 目录 | 数量 | 性质 | 说明 |
|---|---|---|---|
| `docs/fig/ch3-original/` | 71 张 | **GeoDa 原始操作截图（证据）** | 来自团队提供的“创建空间权重矩阵”5 张与“绘制 morans'I 散点图”66 张，WebP 格式，**未做任何修改，71 张全部在正文直接展示**（主流程 26 张 + 7 个折叠图组 45 张）。 |
| `docs/fig/ch3-annotated/` | 26 张 | **辅助标注图（非原图）** | 在对应原图上加红框编号（①②③）的阅读辅助版，**只作辅助，放在原图之后，不替代原图**。 |
| `docs/fig/ch3-workflow/` | 17 张 | **重新绘制的 SVG 步骤示意图（非原图）** | 1100×600，可用 Inkscape 修改；编号与原图红框一一对应，字段名与数值（如 `police.gal`、Moran's I = 0.087、mean neighbors 5.29、LISA 图例 76/6/0/0 等）取自原图。 |
| `docs/fig/ch3/` | 12 个文件 | **交互图与统计图** | `ch3-columbus.json`、`ch3-police.json`、`ch3-summary.json`、`ch3-widget.js` 及 8 张 SVG（邻接网络、Moran 散点图、置换分布、空间滞后分布等）。 |

`docs/fig/original-workflow/` 包含 11 张 GeoDa 原始操作截图，第二章“边界与 CSV 合并（11 步）”中逐步展示原图和 SVG。
## 本地预览

## 第三章补充：GeoDa 原图实操（权重 + Moran 散点图 + LISA）
静态站点无需构建即可打开。由于交互图需要读取 `fig/ch3/*.json`，建议通过本地 HTTP 服务器访问（直接 `file://` 打开可能被浏览器同源策略拦截）：

第三章新增 **3.A 专项实操：GeoDa 创建权重与 Moran 散点图（原图逐步）**，位于 `docs/03-spatial-autocorrelation.html#s3.workflow`：
```bash
cd docs
python -m http.server 8000
```

- `docs/fig/ch3-original/`：71 张 GeoDa 原始操作截图（WebP，来自团队提供的“创建空间权重矩阵”5 张与“绘制 morans'I 散点图”66 张），包括权重创建/保存/摘要、Univariate/Bivariate/EB Rate Moran 散点图、Spatial Correlogram、Distance Scatter Plot，以及 Cluster Maps 下 Univariate/Bivariate Local Moran、Local G/G*、Univariate/Multivariate Local Geary、Local Moran with EB Rate、Quantile LISA、Median Local Moran、Local Neighbor Match Test。
- `docs/fig/ch3-original/` 的 **71 张原图全部在正文直接展示**（主流程 26 张 + 7 个折叠图组 45 张），作为操作证据，未做任何修改。
- `docs/fig/ch3-annotated/`：26 张带红框编号（①②③）的辅助标注版，只作阅读辅助，放在原图之后，不替代原图。
- `docs/fig/ch3-workflow/`：17 张重新绘制的 SVG 步骤示意图（1100×600，可用 Inkscape 修改），编号与原图红框一一对应，字段名与数值（如 police.gal、Moran's I = 0.087、mean neighbors 5.29、LISA 图例 76/6/0/0 等）取自原图。
然后在浏览器打开 `http://localhost:8000/`。

正文按“创建权重（步骤 1–5）→ 全局 Moran 散点图（步骤 6–11）→ 相关图/距离散点图（步骤 12）→ Cluster Maps 局部 LISA（步骤 13–16）”组织，每一步同时给出 GeoDa 原始截图与 SVG 示意；其余 Cluster Maps 方法以 7 个可展开图组（`<details>`）完整收录。截图使用 POLICE 数据（82 县，ID 为 `FIPSNO`，变量 `police`、`pop`），本章 R 代码主要使用 Columbus（49 社区，ID 为 `POLYID`），两者 GeoDa 菜单路径相同。
## 自检与发布

```bash
python check-site.py
```

`check-site.py` 会检查必需文件（Rmd、HTML、`style.css`、`ch3-widget.js`、`fig/*.png`）是否存在，并验证第一章 HTML 中的本地图片链接。

发布步骤：仓库 Settings → Pages → Deploy from a branch → 选择 `main` / `docs`。请确保根目录有 `docs/index.html`，且 `docs/.nojekyll` 一并提交。

## 数据与参考

- Columbus 和 POLICE 来源于团队提供的教学数据压缩包；`data/` 与 `docs/data/` 各保留一份。
- 课程教学思路参考 Luc Anselin 空间数据分析与空间计量方法；**不要将观察到的空间相关直接解释为因果效应**。
- GeoDa 界面参考：`GeoDa-original-interface-reference.pdf`（GeoDa 1.22.1）。
- 第一章导航修复说明见 `INTERACTION-FIX.md`。

## 更新记录

- 新增第三章：空间自相关分析（Moran's I、正态/随机化/置换推断、空间滞后、Moran 散点图）+ 3.A 原图实操（71 张原图、26 张标注辅助图、17 张 SVG 示意图）+ 交互图。
- 修复第三章及全站 MathJax 配置，确保行内 `\(...\)` 与行间 `\[...\]` 公式正确渲染。
- 第二章新增 2.13 完整数据可视化（18 张原图 + 18 张 SVG）与 2.A 边界与 CSV 合并 11 步（11 张原图 + 11 张 SVG）。
- 统一第一章 `<section id>` 与第二章 `<h2 id>` 的目录高亮与右侧本页目录。
