# 空间计量经济学：GeoDa 与 R 实践

**[📖 在线阅读讲义](https://openstat-lab.github.io/test-spatial-bookdown/)** · [第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) · [第二章](https://openstat-lab.github.io/test-spatial-bookdown/02-spatial-data-weights.html)

> 在线链接在 GitHub Pages 成功部署后生效。当前版本包含已生成的 HTML，无需先运行 R。

## 章节

| 章节 | 内容 | 在线阅读 |
|---|---|---|
| 第一章 | GeoDa 界面与基础操作 | [阅读第一章](https://openstat-lab.github.io/test-spatial-bookdown/01-geoda-interface.html) |
| 第二章 | 导入空间数据与空间权重（Columbus / POLICE） | [阅读第二章](https://openstat-lab.github.io/test-spatial-bookdown/02-spatial-data-weights.html) |

## 特色

- 左侧多级章节目录：滚动时自动高亮当前小节，支持折叠、点击定位与手机端展开。
- 真实空间数据：`data/columbus.*`、`data/police.*`。
- GeoDa 实操与 R 代码对照，附矢量专题地图和验收标准。
- `docs/` 已包含静态网页，GitHub Pages 选择 `main /docs` 发布。

## 发布

将本压缩包**内部文件**复制到仓库根目录（不是再套一层文件夹），确保根目录有 `docs/index.html`，然后 Commit / Push。仓库 Settings → Pages → Deploy from a branch → `main` / `docs`。

## 数据与参考

Columbus 和 POLICE 来源于团队提供的教学数据压缩包。课程教学思路参考 Luc Anselin 空间数据分析与空间计量方法；不要将观察到的空间相关直接解释为因果效应。
