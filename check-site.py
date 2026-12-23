from pathlib import Path
root=Path(__file__).resolve().parent
required=["README.md","index.Rmd","01-geoda-interface.Rmd","docs/index.html","docs/01-geoda-interface.html","docs/style.css"]
required += [str(x.relative_to(root)) for x in (root/"fig").glob("*.png")]
for p in required: assert (root/p).is_file(),p
html=(root/"docs/01-geoda-interface.html").read_text(encoding="utf-8")
import re
for link in re.findall(r'(?:src|href)="([^"]+)"',html):
 if link.startswith(('http','#')):continue
 assert (root/"docs"/link.split('#')[0]).exists(),link
print("PASS: static site and local image links")
