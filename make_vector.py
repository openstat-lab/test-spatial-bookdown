import os,html,zipfile,re
from pathlib import Path
root=Path('/mnt/data/ch2_vector_work'); dest=root/'docs'/'fig'/'workflow'; dest.mkdir(parents=True,exist_ok=True)
steps=[
('01','准备空间边界与属性数据','文件资源管理器','文件夹：data / columbus / police','police_base.shp','police_data.csv','边界文件包含 shp、shx、dbf、prj；CSV 保存统计属性。'),
('02','连接空间边界文件','连接数据源','文件 → ESRI Shapefile (*.shp)','police_base.shp','连接','选择边界文件，不能先把 CSV 当作空间边界。'),
('03','确认导入 Shapefile','选择空间文件','当前文件夹：data','police_base.shp','打开','导入后检查地图和 82 个县域。'),
('04','从属性表启动合并','表格 - police_base','表格 → 合并','表格','合并','进入按关键值合并数据的对话框。'),
('05','选择外部 CSV','合并 - police_base','选择数据源 → CSV (*.csv)','police_data.csv','连接','外部 CSV 只提供统计属性，不包含多边形边界。'),
('06','检查 CSV 字段类型','GeoDa CSV 文件配置','第一行是字段名：YES','FIPS  Integer','POLICE  Integer','检查 FIPS 是否正确读取；然后点击确定。'),
('07','配置按关键值合并','合并 - police_base','合并（按关键值）','当前表键：FIPS','导入表键：FIPS','两侧键值应唯一且格式一致，不能仅凭行顺序合并。'),
('08','选择需要导入的变量','合并 - police_base','字段选择：排除 / 包含','排除：FIPS','包含：POLICE、POP、TAX、TRANSFER、INC、CRIME…','避免重复导入已有的 FIPS，保留用于分析的统计变量。'),
('09','检查合并后的属性表','表格 - police_base','合并结果（示意字段）','FIPS | POLICE | POP | TAX','INC | CRIME | UNEMP | OWN','核对合并前后都是 82 行，并抽查 FIPS 与变量值。'),
('10','保存合并结果','文件菜单','文件 → 另存','保存','另存为…','合并后先保存工作成果，不要只停留在当前会话。'),
('11','导出空间与统计格式','另存为','文件类型','ESRI Shapefile (*.shp)','Comma Separated Value (*.csv)','分别保存空间数据和属性表；CSV 本身不保存面几何。')]

def esc(s):return html.escape(s,quote=True)
def rect(x,y,w,h,fill='#fff',stroke='#d5dfeb',rx=10,sw=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def text(x,y,s,size=24,color='#21364b',weight=400):return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{esc(s)}</text>'
for n,title,window,route,a,b,note in steps:
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="600" viewBox="0 0 1100 600" role="img" aria-label="{esc(title)}">', '<style>text{font-family:"Noto Sans CJK SC","Microsoft YaHei",Arial,sans-serif}</style>',rect(0,0,1100,600,'#f5f8fc','none',0),rect(36,30,1028,538,'#ffffff','#cbd7e5',16),rect(36,30,1028,65,'#e9f1f8','#cbd7e5',16),text(65,74,f'步骤 {int(n):02d}  {title}',29,'#153b60',700),text(68,139,window,21,'#54718b',600),rect(66,160,968,64,'#eef5ff','#c4d7f1',8),text(89,200,route,23,'#234c76',600),rect(66,253,968,207,'#fbfcff','#d8e1eb',10)]
    if n=='01':
        parts += [rect(110,285,400,115,'#edf5ff','#6b99c5',10,2),text(135,330,'▣  police_base.shp',28,'#1b547f',700),text(135,369,'边界 + 配套 .shx / .dbf / .prj',18),rect(555,285,420,115,'#f0fbf6','#64aa85',10,2),text(580,330,'▤  police_data.csv',28,'#22734e',700),text(580,369,'统计属性表（FIPS 等字段）',18)]
    elif n in ('07','08'):
        parts += [rect(115,280,410,128,'#edf5ff','#6b99c5',9,2),text(140,320,a,23,'#174e7b',700),rect(560,280,420,128,'#f0fbf6','#64aa85',9,2),text(582,320,b,20,'#24764e',600)]
    else:
        parts += [rect(112,283,420,112,'#edf5ff','#6b99c5',10,2),text(134,327,a,23,'#174e7b',700),rect(564,283,420,112,'#fff4e9','#d5a16e',10,2),text(585,327,b,22,'#9b541e',700)]
    parts += [text(72,504,'检查要点：'+note,19,'#43566b'),text(74,546,'图示为根据课堂截图重新绘制的可编辑 SVG；不代表 GeoDa 的逐像素界面。',16,'#758698'),'</svg>']
    (dest/(f'{n}-'+{'01':'files','02':'connect','03':'open','04':'merge-menu','05':'csv-source','06':'csv-config','07':'keys','08':'fields','09':'merged','10':'save','11':'formats'}[n]+'.svg')).write_text(''.join(parts),encoding='utf-8')

page=root/'docs'/'02-spatial-data-weights.html'; content=page.read_text(encoding='utf-8')
items=''.join(f'<figure class="figure"><img loading="lazy" src="fig/workflow/{n}-{slug}.svg" alt="步骤{n}：{title}"><figcaption>步骤 {int(n)}：{title}。{note}</figcaption></figure>' for (n,title,_,_,_,_,note),slug in zip(steps,['files','connect','open','merge-menu','csv-source','csv-config','keys','fields','merged','save','formats']))
section='<section><h2 id="s2.workflow">2.A 专项实操：POLICE 边界与 CSV 属性合并（11 步）</h2><p>以下流程依据团队新增的 11 张 GeoDa 操作截图整理，采用重新绘制的 SVG 教学示意图。实际按钮和菜单以安装的 GeoDa 版本为准。重点是按 <code>FIPS</code> 关联 82 个县域的边界与统计属性。</p>'+items+'<div class="callout"><b>验收：</b>合并后仍为 82 行；FIPS 唯一且与原表匹配；CRIME、INC 等属性没有错位；另存的 Shapefile 配套文件齐全，CSV 可单独读取。<b>注意：</b>仅保存 CSV 不会保留空间几何。</div></section>'
content=content.replace('<section><h2 id="s2.5">',section+'<section><h2 id="s2.5">')
content=content.replace('<a class="sub" href="#s2.5">','<a class="sub" href="#s2.workflow">专项：边界与 CSV 合并（11 步）</a><a class="sub" href="#s2.5">')
content=content.replace('<a href="#s2.5">','<a href="#s2.workflow">边界与 CSV 合并（11 步）</a><a href="#s2.5">')
page.write_text(content,encoding='utf-8')
readme=root/'README.md'; readme.write_text(readme.read_text(encoding='utf-8')+'\n\n## 第二章补充：POLICE 空间数据获取与合并\n\n第二章新增 11 张根据团队操作截图重新绘制的 SVG 教学图，位于 `docs/fig/workflow/`。在线网页 `docs/02-spatial-data-weights.html` 中新增 **2.A 专项实操**，左侧目录支持跳转与滚动高亮。SVG 可使用 Inkscape 修改。\n\n图示是结构化教学重绘，不是 GeoDa 原界面的逐像素复刻。\n',encoding='utf-8')
with zipfile.ZipFile('/mnt/data/Spatial-Statistics-GRP-Chapter2-Vector-Workflow.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in root.rglob('*'):
        if f.is_file() and f.name!='make_vector.py':z.write(f,f.relative_to(root))
print('SVG count',len(list(dest.glob('*.svg'))),'zip created')
