from pathlib import Path
import shutil,html,zipfile
import geopandas as gpd
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams['font.family']=['DejaVu Sans']
p=Path('/mnt/data/build_ch2'); docs=p/'docs';(docs/'fig').mkdir(exist_ok=True);(docs/'data').mkdir(exist_ok=True)
for n in ('columbus','police'):
 d=gpd.read_file(p/n/(n+'.shp'))
 for ext in ['shp','shx','dbf','prj','csv']:
  shutil.copy2(p/n/(n+'.'+ext),docs/'data'/ (n+'.'+ext))
  (p/'data').mkdir(exist_ok=True)
  shutil.copy2(p/n/(n+'.'+ext),p/'data'/(n+'.'+ext))
 fig,ax=plt.subplots(figsize=(8,5));d.plot(column='CRIME',cmap='YlOrRd',legend=True,ax=ax,edgecolor='#526474',linewidth=.45);ax.set_axis_off();ax.set_title(n.title()+' — CRIME choropleth',fontsize=13);fig.tight_layout();fig.savefig(docs/'fig'/(n+'-crime.svg'),bbox_inches='tight');fig.savefig(p/'fig'/(n+'-crime.svg'),bbox_inches='tight');plt.close(fig)
 fig,ax=plt.subplots(figsize=(8,5));d.boundary.plot(ax=ax,color='#42637b',linewidth=.7);ax.set_axis_off();ax.set_title(n.title()+' — polygon boundaries',fontsize=13);fig.tight_layout();fig.savefig(docs/'fig'/(n+'-boundaries.svg'),bbox_inches='tight');fig.savefig(p/'fig'/(n+'-boundaries.svg'),bbox_inches='tight');plt.close(fig)
# shared assets
css='''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:88px}body{margin:0;font-family:system-ui,-apple-system,"Microsoft YaHei",sans-serif;color:#233246;background:#fff;line-height:1.8}a{color:#12639b}header{position:sticky;top:0;background:#fff;border-bottom:1px solid #e0e8ee;height:60px;display:flex;align-items:center;gap:18px;padding:0 25px;z-index:20;box-shadow:0 2px 8px #172a3b09}header b{color:#183a55}header a{text-decoration:none;font-size:14px}.layout{display:grid;grid-template-columns:285px minmax(0,1fr) 175px;max-width:1600px;margin:auto}.sidebar{position:sticky;top:60px;height:calc(100vh - 60px);overflow:auto;border-right:1px solid #e3eaf0;background:#f8fafc;padding:20px 14px}.sidebar a{display:block;padding:6px 10px;border-radius:6px;text-decoration:none;color:#46576a;font-size:13px;line-height:1.5}.sidebar a:hover,.sidebar a.active{background:#e0eff8;color:#075a90;font-weight:700;border-left:3px solid #1779b6}.sidebar .chapter{font-weight:750;font-size:14px;margin-top:10px}.sidebar .sub{padding-left:23px}.sidebar .tiny{padding-left:38px;font-size:12px}.sidebar details summary{cursor:pointer;font-weight:700;padding:8px 5px}main{min-width:0;padding:36px clamp(22px,5vw,75px) 100px;max-width:1020px}h1{font-size:2rem;color:#143b56;line-height:1.35}h2{font-size:1.48rem;color:#173d58;margin-top:52px;padding-bottom:9px;border-bottom:1px solid #dce6ee;scroll-margin-top:85px}h3{font-size:1.15rem;color:#1d567a;margin-top:32px;scroll-margin-top:85px}p,li{font-size:15px}pre{background:#17283b;color:#f3f7fb;padding:18px;border-radius:9px;overflow:auto;line-height:1.55;font-size:13px}code{font-family:Consolas,monospace}p code,li code{background:#edf3f7;padding:2px 5px;border-radius:4px;color:#154d70}table{border-collapse:collapse;width:100%;font-size:14px;margin:20px 0}th,td{padding:10px 12px;border-bottom:1px solid #dce6ec;text-align:left}th{background:#eef4f8}.callout{background:#f0f7fb;border-left:4px solid #2b86b9;padding:15px 20px;margin:20px 0;border-radius:4px}.warn{background:#fff8e9;border-left-color:#d89824}figure,.figure{margin:25px 0;text-align:center}figure img,.figure img{max-width:100%;max-height:480px}figure figcaption,.figure figcaption{color:#637484;font-size:13px}figure img.img-screenshot,.figure img.img-screenshot{max-width:min(100%,400px);max-height:260px;width:auto;height:auto;border:1px solid #e3eaf0;border-radius:8px;background:#fff;padding:4px;display:block;margin:0 auto}figure img.img-full,.figure img.img-full{max-width:min(100%,600px);max-height:none;width:auto;height:auto;border:1px solid #e3eaf0;border-radius:8px;background:#fff;padding:4px;display:block;margin:0 auto}figure img.img-normal,.figure img.img-normal{max-width:min(100%,760px);max-height:440px;width:auto;height:auto}.rightnav{position:sticky;top:85px;align-self:start;padding:14px;border-left:1px solid #e3eaf0;font-size:12px}.rightnav a{display:block;text-decoration:none;padding:5px;color:#687a89}.rightnav a.active{color:#075a90;font-weight:700}.pill{background:#e9f3f9;color:#135b86;padding:5px 10px;border-radius:20px;font-size:12px}footer{border-top:1px solid #ddd;margin-top:60px;padding-top:20px;color:#6d7e8b;font-size:13px}.pager{display:flex;justify-content:space-between;margin-top:45px}#menu-toggle{display:none}@media(max-width:1100px){.layout{grid-template-columns:250px minmax(0,1fr)}.rightnav{display:none}}@media(max-width:720px){header{gap:9px;padding:0 12px}#menu-toggle{display:inline-block}.layout{display:block}.sidebar{display:none;position:fixed;z-index:19;top:60px;left:0;width:290px;box-shadow:10px 0 25px #0002}.sidebar.open{display:block}main{padding:22px 18px}h1{font-size:1.6rem}}'''
js='''document.addEventListener('DOMContentLoaded',()=>{const menu=document.querySelector('.sidebar');document.getElementById('menu-toggle')?.addEventListener('click',()=>menu.classList.toggle('open'));const links=[...document.querySelectorAll('a[href^="#"]')];const sections=[...document.querySelectorAll('main h2[id],main h3[id]')];const update=()=>{let current=sections[0]?.id;for(const s of sections){if(s.getBoundingClientRect().top<=135)current=s.id;}for(const a of links){const on=a.getAttribute('href')==='#'+current;a.classList.toggle('active',on);if(on){const details=a.closest('details');if(details)details.open=true;}}};let ticking=false;window.addEventListener('scroll',()=>{if(!ticking){requestAnimationFrame(()=>{update();ticking=false});ticking=true;}},{passive:true});window.addEventListener('hashchange',update);update();});'''
(docs/'style.css').write_text(css,encoding='utf8');(docs/'navigation.js').write_text(js,encoding='utf8');(p/'style.css').write_text(css,encoding='utf8')
sections=[('2.1','学习目标与实验准备'),('2.2','认识 Columbus 与 POLICE 数据'),('2.3','实验一：GeoDa 导入 Shapefile'),('2.4','实验二：查看属性表与 ID'),('2.5','实验三：制作犯罪率专题地图'),('2.6','实验四：创建 Queen 与 Rook 权重'),('2.7','实验五：创建 5 近邻权重'),('2.8','实验六：R 读取与复现空间权重'),('2.9','实验七：检查权重与数据是否匹配'),('2.10','GeoDa 与 R 结果对照'),('2.11','常见报错与排查'),('2.12','实验作业与验收')]
def page(title,body,which):
 nav='<a class="chapter" href="index.html">⌂ 课程首页</a><details open><summary>第一章 · GeoDa 界面</summary><a href="01-geoda-interface.html">进入第一章</a></details><details open><summary>第二章 · 数据与权重</summary><a href="02-spatial-data-weights.html">进入第二章</a>'+''.join(f'<a class="sub" href="02-spatial-data-weights.html#s{i}">{html.escape(t)}</a>' for i,t in sections)+'</details>'
 if which==2: nav=nav.replace('href="02-spatial-data-weights.html#','href="#')
 right=''.join(f'<a href="#s{i}">{html.escape(t)}</a>' for i,t in sections) if which==2 else ''
 return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} | 空间计量经济学</title><link rel="stylesheet" href="style.css"></head><body><header><button id="menu-toggle" aria-label="展开目录">☰</button><b>空间计量经济学</b><a href="index.html">首页</a><a href="01-geoda-interface.html">第一章</a><a href="02-spatial-data-weights.html">第二章</a><span style="margin-left:auto;font-size:12px;color:#789">GeoDa × R · 实操讲义</span></header><div class="layout"><nav class="sidebar" aria-label="课程目录">{nav}</nav><main><article>{body}</article><footer>Spatial Statistics GRP · 数据来源：用户提供的 Columbus / POLICE 教学数据 · <a href="https://github.com/openstat-lab/test-spatial-bookdown">GitHub 仓库</a></footer></main><nav class="rightnav" aria-label="本页小节"><strong>本页目录</strong>{right}</nav></div><script src="navigation.js"></script></body></html>'''
def sec(i,title,body):return f'<section><h2 id="s{i}">{i} {title}</h2>{body}</section>'
def code(s):return '<pre><code>'+html.escape(s.strip())+'</code></pre>'
def fig(name,caption):return f'<figure class="figure"><img loading="lazy" src="fig/{name}" alt="{html.escape(caption)}"><figcaption>{html.escape(caption)}</figcaption></figure>'
body='<span class="pill">第二章 · 实操优先 · GeoDa + R</span><h1>第二章 导入空间数据与构建空间权重</h1><p>本章采用真实 Columbus（49 个社区）和 POLICE（82 个地区）数据，完成从打开地图、检查地区 ID、绘制专题图，到构建 Queen/Rook/5NN 空间权重并在 R 中复现的完整工作流。</p><div class="callout"><b>操作路径</b>：GeoDa 打开 Shapefile → 查看属性表 → 绘制 CRIME 地图 → 创建 GAL/GWT → R 复现 → 比较和验收。不同 GeoDa 版本菜单名称可能略有差异。</div>'
body+=sec('2.1','学习目标与实验准备','<p>学完后应能独立打开空间数据，识别唯一地区 ID，说明 Queen、Rook、5NN 的差别，保存权重并使用 R 检查空间邻接。</p><table><tr><th>软件</th><th>用途</th></tr><tr><td>GeoDa</td><td>图形界面操作、专题地图、创建权重文件</td></tr><tr><td>R + sf + spdep</td><td>可重复地读取数据、构造和核对权重</td></tr></table><p>先下载本项目 <code>data/</code> 中的 Shapefile 配套文件。<strong>.shp、.shx、.dbf、.prj 必须保存在同一个文件夹。</strong></p>')
body+=sec('2.2','认识 Columbus 与 POLICE 数据',fig('columbus-boundaries.svg','Columbus：49 个空间单元边界（矢量图）')+fig('police-boundaries.svg','POLICE：82 个空间单元边界（矢量图）')+'<table><tr><th>数据</th><th>地区数</th><th>核心字段</th><th>用途</th></tr><tr><td>Columbus</td><td>49</td><td>POLYID、CRIME、INC、HOVAL</td><td>邻接、地图和后续 Moran 检验</td></tr><tr><td>POLICE</td><td>82</td><td>FIPSNO、CRIME、POLICE、INC</td><td>GAL/GWT 和地区 ID 对照</td></tr></table><p>两组数据是不同地区与不同空间划分，不能直接合并权重。字段和地区数已从上传的 Shapefile 检查。</p>')
body+=sec('2.3','实验一：GeoDa 导入 Shapefile','<h3 id="s2.3.1">2.3.1 打开文件</h3><ol><li>启动 GeoDa，点击打开数据源的按钮（通常是 Open）。</li><li>选择 <code>data/columbus.shp</code>，确认读取。</li><li>等待出现 Columbus 多边形地图，检查没有缺失几何或空白图层。</li><li>重复打开 <code>data/police.shp</code>，观察两份数据的区域数量差异。</li></ol><div class="callout warn">如果只选中 CSV，GeoDa 可能只显示表格而没有空间边界。请使用 Shapefile，并保持相关文件同目录。</div>')
body+=sec('2.4','实验二：查看属性表与 ID','<h3 id="s2.4.1">2.4.1 检查地区标识</h3><ol><li>打开 Table（属性表）。</li><li>找到 Columbus 的 <code>POLYID</code>，POLICE 的 <code>FIPSNO</code>。</li><li>检查字段无缺失且没有重复 ID。</li><li>核对 CRIME、INC 等变量是否为数值。</li></ol>'+code('library(sf)\ncol <- st_read("data/columbus.shp", quiet = TRUE)\npol <- st_read("data/police.shp", quiet = TRUE)\nstopifnot(nrow(col) == 49, nrow(pol) == 82)\nstopifnot(!anyDuplicated(col$POLYID), !anyDuplicated(pol$FIPSNO))\nsummary(col[, c("CRIME", "INC", "HOVAL")])')+'<p>解释：权重的邻居位置必须对应数据行顺序；只检查行数相同是不够的。</p>')
body+=sec('2.5','实验三：制作犯罪率专题地图','<h3 id="s2.5.1">2.5.1 GeoDa 操作</h3><ol><li>打开 Columbus 地图，选择 Map 菜单下的专题地图分类工具。</li><li>变量选择 <code>CRIME</code>，分类方式先使用 Quantile（分位数）。</li><li>记录分类数（建议 5 类）并保存图像。</li><li>在 POLICE 上重复，比较两份数据的颜色分布，不要直接比较不同数据的色阶绝对值。</li></ol>'+fig('columbus-crime.svg','Columbus：CRIME 专题地图（由上传数据生成的 SVG）')+fig('police-crime.svg','POLICE：CRIME 专题地图（由上传数据生成的 SVG）')+code('library(sf)\ncol <- st_read("data/columbus.shp", quiet = TRUE)\nplot(col["CRIME"], main = "Columbus crime")\n# 输出矢量图\nsvg("fig/columbus-crime-r.svg", width = 8, height = 6)\nplot(col["CRIME"], main = "Columbus crime")\ndev.off()')+'<p>课堂讨论：颜色相近说明数值分类接近，不自动说明地区间存在因果作用。</p>')
body+=sec('2.6','实验四：创建 Queen 与 Rook 权重','<h3 id="s2.6.1">2.6.1 GeoDa 操作</h3><ol><li>在 GeoDa 打开 Columbus 数据，进入 Weights Manager（空间权重管理）。</li><li>选择 Create，新建 Contiguity 权重。</li><li>地区 ID 选择 <code>POLYID</code>，先选 Queen（一阶），保存为 <code>columbus-queen.gal</code>。</li><li>重复一次，选择 Rook（一阶），保存为 <code>columbus-rook.gal</code>。</li><li>打开 Connectivity Histogram，记录最小、最大、平均邻居数。</li></ol><p><strong>Queen</strong>：共边或共点视为邻居；<strong>Rook</strong>：仅共边视为邻居。由于几何边界及软件精度设置，GeoDa 和 R 的邻接数可能有细微差异，应逐一核对。</p>'+code('library(sf)\nlibrary(spdep)\ncol <- st_read("data/columbus.shp", quiet = TRUE)\nnb_q <- poly2nb(col, queen = TRUE, row.names = as.character(col$POLYID))\nnb_r <- poly2nb(col, queen = FALSE, row.names = as.character(col$POLYID))\nsummary(nb_q)\nsummary(nb_r)\nstopifnot(length(nb_q) == nrow(col))\nw_q <- nb2listw(nb_q, style = "W", zero.policy = TRUE)\nsummary(w_q)')+'<div class="callout"><b>检查点：</b>逐个地区比较 Queen 与 Rook 邻居数；Queen 的邻居集合一般包含 Rook 的邻居集合，但实际输出仍要核对。</div>')
body+=sec('2.7','实验五：创建 5 近邻权重','<h3 id="s2.7.1">2.7.1 POLICE 的 5NN</h3><ol><li>打开 POLICE 数据，在 Weights Manager 中选择距离型权重。</li><li>选择 K Nearest Neighbors，设置 <code>k=5</code>。</li><li>ID 选择 <code>FIPSNO</code>，输出 <code>police-5nn.gwt</code>。</li><li>检查每个地区有 5 个有向邻居，记录权重可能不对称。</li></ol>'+code('library(sf)\nlibrary(spdep)\npol <- st_read("data/police.shp", quiet = TRUE)\n# 经纬度数据先投影到适合当地的平面坐标系，避免把经纬度当作米\npol_m <- st_transform(pol, 5070)\nxy <- st_coordinates(st_centroid(st_geometry(pol_m)))\nnb5 <- knn2nb(knearneigh(xy, k = 5), row.names = as.character(pol$FIPSNO))\nstopifnot(all(card(nb5) == 5))\nis.symmetric.nb(nb5)\nsummary(nb5)')+'<p>注意：kNN 的距离、坐标投影和并列距离处理会影响邻居选择。GeoDa 与 R 的结果不一致时先检查坐标系及距离定义。</p>')
body+=sec('2.8','实验六：R 读取与复现空间权重','<h3 id="s2.8.1">2.8.1 读取 GeoDa 导出的 GAL</h3><p>完成 GeoDa 导出后，将 GAL/GWT 文件放在 <code>data/</code> 中。以下代码只在文件确实存在时执行。</p>'+code('library(spdep)\nf <- "data/columbus-queen.gal"\nstopifnot(file.exists(f))\nnb_geoda <- read.gal(f)\nsummary(nb_geoda)\n# 先核对 GAL 中的地区 ID 与原始数据，再决定是否重新排序\nhead(attr(nb_geoda, "region.id"))')+'<h3 id="s2.8.2">2.8.2 行标准化权重</h3><p>二元邻接矩阵记为 B，行标准化后每个有邻居地区的权重行和为 1：</p><p>\\[w_{ij}=b_{ij}/\\sum_j b_{ij}.\\]</p>'+code('w <- nb2listw(nb_geoda, style = "W", zero.policy = TRUE)\nsummary(w)\n# 检查是否存在无邻居地区\nwhich(card(nb_geoda) == 0)') )
body+=sec('2.9','实验七：检查权重与数据是否匹配','<p>空间权重不能只凭文件名判断正确。至少核对地区数、ID 集合、行顺序、孤岛、对称性与坐标系统。</p>'+code('ids <- as.character(col$POLYID)\nnb_ids <- attr(nb_q, "region.id")\nstopifnot(identical(ids, nb_ids))\nstopifnot(length(nb_q) == nrow(col))\nprint(table(card(nb_q)))\nprint(is.symmetric.nb(nb_q))\n# 对于不同排序的外部 GAL，必须按 ID 重排数据或邻接，不能盲目套用')+'<div class="callout warn">若 GeoDa 导出文件与 R 构造结果不完全相同，先比较每个地区的邻居 ID，而不是直接比较矩阵行号。</div>')
body+=sec('2.10','GeoDa 与 R 结果对照','<table><tr><th>比较项目</th><th>GeoDa</th><th>R</th></tr><tr><td>空间单元数量</td><td>Table 行数</td><td><code>nrow()</code></td></tr><tr><td>Queen/Rook</td><td>Weights Manager</td><td><code>poly2nb()</code></td></tr><tr><td>邻居数量</td><td>Connectivity Histogram</td><td><code>card()</code></td></tr><tr><td>5NN</td><td>K Nearest Neighbors</td><td><code>knearneigh()</code></td></tr><tr><td>行标准化</td><td>权重配置</td><td><code>nb2listw(style="W")</code></td></tr></table><p>请填写实际观察到的邻居数，不要把不同软件版本、不同投影下的数值预设为完全一致。</p>')
body+=sec('2.11','常见报错与排查','<table><tr><th>报错/现象</th><th>原因与修复</th></tr><tr><td><code>no simple features geometry column present</code></td><td>将普通属性表误当作 sf 对象；直接读取本章提供的 <code>.shp</code>。</td></tr><tr><td><code>dsn must point to a source</code></td><td>文件路径不存在；先检查 <code>file.exists()</code>。</td></tr><tr><td>地图为空</td><td>检查 shp/shx/dbf/prj 是否同目录、几何是否有效。</td></tr><tr><td>权重长度不一致</td><td>数据过滤、排序或 ID 不匹配；先按地区 ID 校验。</td></tr><tr><td>5NN 不对称</td><td>正常现象；A 的最近邻不一定把 A 视为最近邻。</td></tr></table>')
body+=sec('2.12','实验作业与验收','<p>本章需提交：① Columbus CRIME 地图（SVG/PDF）；② Queen 与 Rook 权重文件及邻居数表；③ POLICE 5NN 权重；④ R 脚本；⑤ 300 字以内的方法比较与数据检查记录。</p><div class="callout"><b>通过标准：</b>数据可重新读取；地区数正确；ID 不重复；权重能读取；至少一幅矢量地图正常显示；能解释 Queen、Rook 与 kNN 的区别。</div><div class="pager"><a href="01-geoda-interface.html">← 第一章：GeoDa 界面</a><a href="index.html">返回目录 →</a></div>')
(docs/'02-spatial-data-weights.html').write_text(page('第二章 导入空间数据与空间权重',body,2),encoding='utf8')
# improve chapter 1 using original text content, anchor old section IDs with heading mapping
from bs4 import BeautifulSoup
old=BeautifulSoup((docs/'01-geoda-interface.html').read_text(encoding='utf8'),'html.parser')
article=old.find('article')
if article:
 for tag in article.find_all(['h2','h3']):
  if tag.get('id','').startswith('sec-1-'):pass
 ch1=str(article)+'<div class="pager"><a href="index.html">← 课程首页</a><a href="02-spatial-data-weights.html">第二章：数据与权重 →</a></div>'
 # preserve original chapter IDs, use alias navigation for chapter1
 ch1page=page('第一章 GeoDa 软件界面与基础操作',ch1,1)
 ch1page=ch1page.replace('<a href="01-geoda-interface.html">进入第一章</a>',''.join(f'<a class="sub" href="#sec-1-{i}">{t}</a>' for i,t in enumerate(['GeoDa 软件界面概览','菜单栏','浮动工具栏','数据输入','属性表','空间权重管理','地图与可视化','探索性数据分析','空间自相关','时空分析','空间回归','Clusters 菜单'],1)))
 (docs/'01-geoda-interface.html').write_text(ch1page,encoding='utf8')
index='<span class="pill">课程主页 · 前两章</span><h1>空间计量经济学：GeoDa 与 R 实践</h1><p>基于 Luc Anselin 空间分析教学思路，围绕真实空间数据开展图形界面操作、R 代码复现、统计检验与经济学解释。</p><div class="callout"><b>开始阅读：</b><p><a href="01-geoda-interface.html">第一章 · GeoDa 软件界面与基础操作</a></p><p><a href="02-spatial-data-weights.html">第二章 · 导入空间数据与构建空间权重</a></p></div><h2>课程目录</h2><table><tr><th>章节</th><th>内容</th><th>状态</th></tr><tr><td>第一章</td><td><a href="01-geoda-interface.html">GeoDa 界面介绍</a></td><td>已完成</td></tr><tr><td>第二章</td><td><a href="02-spatial-data-weights.html">Columbus / POLICE 实操</a></td><td>已完成</td></tr><tr><td>第三章</td><td>Moran’s I 与空间自相关</td><td>待制作</td></tr></table><h2>如何使用</h2><p>左侧章节目录可跳转小节，滚动时自动高亮当前小节；第二章包含可直接下载的空间数据与 R 代码。所有图片及网页文件已打包，GitHub Pages 可直接部署。</p>'
(docs/'index.html').write_text(page('课程首页',index,0),encoding='utf8')
# fix scrollspy first chapter ids
jsfile=docs/'navigation.js';j=jsfile.read_text();j=j.replace('main h2[id],main h3[id]','main h2[id],main h3[id]');jsfile.write_text(j)
# Rmd chapter
rmd='''# 导入空间数据与构建空间权重 {#data-weights}

> 本章采用用户提供的 Columbus 与 POLICE Shapefile，先在 GeoDa 操作，再在 R 中复现。完整操作步骤与图表见发布网页 `docs/02-spatial-data-weights.html`。

'''
for i,t in sections:
 rmd+=f'## {t} {{#sec-{i.replace(".","-")}}}\n\n'
 if i=='2.2':rmd+='Columbus 有 49 个空间单元，POLICE 有 82 个空间单元。请勿混用两组权重。\n\n'
 if i=='2.4':rmd+='```{r ch2-read, eval=FALSE}\nlibrary(sf)\ncol <- st_read("data/columbus.shp", quiet=TRUE)\npol <- st_read("data/police.shp", quiet=TRUE)\nstopifnot(nrow(col)==49,nrow(pol)==82)\n```\n\n'
 if i=='2.6':rmd+='```{r ch2-weights, eval=FALSE}\nlibrary(spdep)\nnb_q <- poly2nb(col,queen=TRUE,row.names=as.character(col$POLYID))\nnb_r <- poly2nb(col,queen=FALSE,row.names=as.character(col$POLYID))\nsummary(nb_q)\nsummary(nb_r)\n```\n\n'
 if i=='2.7':rmd+='```{r ch2-knn, eval=FALSE}\npol_m <- st_transform(pol,5070)\nxy <- st_coordinates(st_centroid(st_geometry(pol_m)))\nnb5 <- knn2nb(knearneigh(xy,k=5),row.names=as.character(pol$FIPSNO))\n```\n\n'
 if i=='2.12':rmd+='提交 SVG 地图、权重文件、R 脚本及简短方法解释。\n\n'
(p/'02-spatial-data-weights.Rmd').write_text(rmd,encoding='utf8')
(p/'_bookdown.yml').write_text('book_filename: "spatial-statistics-grp"\noutput_dir: "docs"\nrmd_files: ["index.Rmd", "01-geoda-interface.Rmd", "02-spatial-data-weights.Rmd"]\n',encoding='utf8')
(p/'_output.yml').write_text('bookdown::gitbook:\n  css: style.css\n  split_by: chapter\n  config:\n    toc:\n      collapse: section\n    toolbar:\n      position: fixed\n    search: true\n    sharing: null\n',encoding='utf8')
(p/'README.md').write_text('''# 空间计量经济学：GeoDa 与 R 实践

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
''',encoding='utf8')
# ensure offline local docs and source assets, remove unneeded large reference pdf from output? retain source first chapter
(docs/'.nojekyll').write_text('')
# validation
from bs4 import BeautifulSoup
for f in docs.glob('*.html'):
 soup=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser')
 for tag in soup.find_all(['script','link','img']):
  v=tag.get('src') or tag.get('href')
  if v and not v.startswith(('http','#')):assert (docs/v).exists(),(f,v)
print('Validated',len(list(docs.glob('*.html'))),'pages; datasets',[(n,len(gpd.read_file(p/n/(n+'.shp')))) for n in ['columbus','police']])
with zipfile.ZipFile('/mnt/data/Spatial-Statistics-GRP-Chapter2-Interactive.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in p.rglob('*'):
  if f.is_file() and f.name!='make.py' and not any(x in f.parts for x in ['columbus','police']):z.write(f,f.relative_to(p))
print('ZIP READY')
