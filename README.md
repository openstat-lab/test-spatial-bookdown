[Uploading README (1).md…]()
# 空间计量经济学：GeoDa 与 R 实践

> 第一章已完成：GeoDa 软件界面与基础操作（以团队提供的 GeoDa 1.22.1 资料为基础）。

## 📖 在线阅读

**[打开课程首页](https://openstat-lab.github.io/test-spatial-bookdown/)** · **[直接阅读第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html)**

> 上述网址需要将本项目上传到 `openstat-lab/test-spatial-bookdown`，并在 Settings → Pages 选择 `main` / `docs` 后才会生效。

## 课程目录

| 章节 | 内容 | 在线入口 | 状态 |
|---|---|---|---|
| 第一章 | GeoDa 软件界面与基础操作 | [阅读](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) | 已完成 |
| 第二章 | 数据与空间权重 | — | 待制作 |
| 第三章 | 空间自相关 | — | 待制作 |

## 本次交付

- `docs/`：**已经生成的静态网页**，可直接用于 GitHub Pages，不需要先运行 R。
- `01-geoda-interface.Rmd`：可继续编辑的 Bookdown 章节源码。
- `fig/`：团队提供的原始界面图片。
- `source-geoda-menu-toolbar.tex` 和 `GeoDa-original-interface-reference.pdf`：原始资料，便于对照审阅。
- `_bookdown.yml`、`_output.yml`、`index.Rmd`：Bookdown 工程配置。

## 本地查看

直接双击 `docs/index.html`，或在 Positron 中打开该文件后用浏览器预览。图片均为相对路径。

## GitHub Pages 发布

1. 将本项目**文件夹内部所有文件**复制到仓库根目录，保证 `README.md` 与 `docs/` 同级。
2. GitHub Desktop：Commit to main → Push origin。
3. GitHub 仓库 Settings → Pages → Deploy from a branch → `main` → `/docs` → Save。
4. 等待部署完成后点击上面的在线阅读链接。

## Bookdown 重新编译（可选）

```r
install.packages(c("bookdown", "rmarkdown", "knitr"))
bookdown::render_book("index.Rmd", "bookdown::gitbook")
```

**注意**：本交付的 `docs/` 为已经制作的可部署静态 HTML，**并非经过本环境 R 运行的 Bookdown 编译结果**。如果重新运行 Bookdown，将重建 `docs`，建议先备份或在分支测试。

## 编辑规范

以团队提供的 GeoDa 1.22.1 LaTeX 源文和图片为章节依据；不编造实际操作结果。版本差异、截图来源、后续增补需记录。原书、译文和第三方资料应核对公开授权后再上传。
