# 教学验收标准

| 项目 | 必须交付 | 检查方法 |
|---|---|---|
| 数据 | Columbus 49 个空间单元 | `nrow(columbus)` |
| 空间权重 | Queen/Rook 邻接、零邻居检查 | 第三章表格与地图 |
| GeoDa | Shapefile、GAL 权重、Moran 截图 | GeoDa 手动操作 |
| ESDA | Moran I、置换检验、LISA 解释 | 第四、五章 |
| 模型 | OLS/SAR/SEM/SLX/SDM | 第六至九章 |
| 空间效应 | SAR impacts | 第七章 |
| 稳健性 | 更换权重后比较 | 课堂作业 |
| 复现 | 新 R 会话 `source("check.R")` | 全流程自动检查 |

注意：`check.R` 验证构建与基础数值，不自动验证 GeoDa 界面操作、全部教学解释或 PDF 中文字体。
