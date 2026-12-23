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


## 第二章补充：POLICE 空间数据获取与合并

第二章新增 11 张根据团队操作截图重新绘制的 SVG 教学图，位于 `docs/fig/workflow/`。在线网页 `docs/02-spatial-data-weights.html` 中新增 **2.A 专项实操**，左侧目录支持跳转与滚动高亮。SVG 可使用 Inkscape 修改。

图示是结构化教学重绘，不是 GeoDa 原界面的逐像素复刻。


## 第二章：完整数据可视化补充

新增 18 张 GeoDa 原图 + 18 张 SVG 数据重绘图，位于 `docs/fig/original-visualization/` 与 `docs/fig/vector-visualization/`。第二章 2.13 节可逐图查看。原图用于操作示范，SVG 用于可缩放统计图教学；条件地图 SVG 仅为分组汇总示意。


### 第二章：空间数据获取原图

`docs/fig/original-workflow/` 包含 11 张 GeoDa 原始操作截图，第二章“边界与 CSV 合并（11 步）”中逐步展示原图和 SVG。
