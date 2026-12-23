<div align="center">

# 空间计量经济学：GeoDa 与 R 实践

**Spatial Statistics & Econometrics · Practical Notes**

以 Luc Anselin 空间分析与空间计量方法为理论主线，面向可复现的 GeoDa 操作、R 代码、地图与经济学案例。

[📖 **在线阅读讲义**](https://openstat-lab.github.io/Spatial-Statistics-GRP/) · [📂 **GitHub 仓库**](https://github.com/openstat-lab/Spatial-Statistics-GRP) · [🛠 **部署说明**](#-如何在线发布)

> **发布状态说明：** 在线阅读链接是 GitHub Pages 的预期地址；只有生成 `docs/` 并在仓库 Settings → Pages 启用 `main /docs` 后才能访问。

</div>

---

## 📖 课程导航（前三章）

| 章节 | 主要内容 | 在线阅读 | 查看源代码 |
|:--|:--|:--|:--|
| 第 1 章 · 启动 R | RStudio、路径、数据与矢量图导出 | [阅读第 1 章](https://openstat-lab.github.io/Spatial-Statistics-GRP/01-introduction.html) | [01-introduction.Rmd](01-introduction.Rmd) |
| 第 2 章 · 导入数据与空间权重 | GeoDa、Columbus、Queen/Rook、GAL | [阅读第 2 章](https://openstat-lab.github.io/Spatial-Statistics-GRP/02-spatial-data.html) | [02-spatial-data.Rmd](02-spatial-data.Rmd) |
| 第 3 章 · 空间自相关分析 | 空间滞后、Moran's I、置换检验与散点图 | [阅读第 3 章](https://openstat-lab.github.io/Spatial-Statistics-GRP/03-weights.html) | [03-weights.Rmd](03-weights.Rmd) |

> 前三章目前是教学初稿；后续章节文件仅作储备，暂不参与本次 Bookdown 构建。链接采用 `split_by: rmd` 生成稳定的章节网页文件名。

## 🧪 实验特色

- **先操作再解释**：GeoDa 图形界面 → R 复现 → 统计检验 → 经济学解释。
- **代码与公式对应**：记录参数、空间权重定义、随机种子、输出及解释。
- **可复现成果**：优先输出 SVG/PDF 矢量图，保存必要的表格与数据说明。
- **数据安全**：使用可合法分发的示例数据；原书、译文、往届资料需确认授权后再公开。

## 🚀 本地运行

需要先安装 [R](https://cran.r-project.org/) 和 [RStudio](https://posit.co/download/rstudio-desktop/)。将本仓库克隆或下载并解压，**在包含 `index.Rmd` 的目录**打开 RStudio，然后在 Console 执行：

```r
source("install.R")
source("check-first3.R")
bookdown::render_book("index.Rmd", output_format = "bookdown::gitbook")
```

构建成功后打开 `docs/index.html`；如不存在，先检查 `_bookdown.yml` 中 `output_dir: "docs"` 和控制台报错。第一次运行需要联网安装 R 包。当前版本尚未完成本地 R/GeoDa 全流程实测验收。

## 🌐 如何在线发布

1. 在 RStudio 中成功生成 `docs/index.html`。
2. 用 GitHub Desktop **Commit** 并 **Push origin**，确认 GitHub 仓库里能看到 `docs/index.html`。
3. 在仓库 [Settings → Pages](https://github.com/openstat-lab/Spatial-Statistics-GRP/settings/pages) 中选择 **Deploy from a branch**，分支选 `main`，目录选 `/docs`，保存。
4. 等部署完成后访问 [在线讲义首页](https://openstat-lab.github.io/Spatial-Statistics-GRP/)。若返回 404，先检查 Pages 部署状态和 `docs/index.html` 是否已提交。

## 📁 项目结构

```text
Spatial-Statistics-GRP/
├── README.md                 # GitHub 课程主页
├── index.Rmd                 # Bookdown 首页
├── 01-introduction.Rmd       # 第一章
├── 02-spatial-data.Rmd       # 第二章
├── 03-weights.Rmd            # 第三章
├── _bookdown.yml             # 章节顺序与输出目录
├── _output.yml               # HTML / PDF 输出配置
├── install.R                 # 安装依赖
├── check-first3.R            # 前三章检查
├── data/                     # 数据（运行后可能生成）
├── outputs/                  # 实验结果（运行后可能生成）
└── docs/                     # 构建后生成的网站
```

## 📚 参考与贡献

理论参考以 Luc Anselin 的空间数据分析、空间回归教学资料为主；参考文献见 [`references.bib`](references.bib)。本项目为课程讲义编写与教学复现工程，不代表原著作者或 GeoDa 官方。欢迎通过 [Issues](https://github.com/openstat-lab/Spatial-Statistics-GRP/issues) 提交代码错误、公式勘误、数据来源和图形改进建议。
