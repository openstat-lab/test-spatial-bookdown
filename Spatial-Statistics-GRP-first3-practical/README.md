# Spatial Statistics GRP — 前三章实操版

本包基于先前 V2 Bookdown 项目，完成前三章：
1. 启动 R 与可复现输出
2. GeoDa/R 导入数据与空间权重
3. Moran's I、置换检验与 GeoDa 对照

## 快速开始

```r
setwd("你的项目目录")
source("install.R")
bookdown::render_book("index.Rmd", "bookdown::gitbook")
```

在 `docs/index.html` 查看网页。所有生成数据与图表放在 `data/geoda/` 和 `outputs/`。

## 上传 GitHub

将 ZIP **解压后的文件**复制到 Git 仓库根目录（含 `index.Rmd`、`_bookdown.yml`），保留 `.git` 文件夹。用 GitHub Desktop Commit / Push。构建 HTML 后，将 `docs/` 提交，GitHub Pages 选择 `main` 分支 `/docs`。

## 内容与质量说明

- 第 1-3 章为新写的教学初稿；其他章节源文件仍保留作未来开发，但不参与当前构建。
- R 和 GeoDa 的实测运行仍需在有 R / GeoDa 的电脑上完成。本环境未提供 Rscript。
- 课堂 PDF 作为参考，不直接分发到公开仓库；需检查原书、译文、图片的版权与授权。
- 各章脚本使用 `spData::columbus`，运行时不依赖下载受版权限制的书籍数据。
- 如需按原书章节编号持续开发，建议把后续第 4 章开始的内容单独编排，避免与当前 V2 原章节编号混淆。
