from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
class Parser(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for k in ['src','href']:
   if k in a:links.append(a[k])
  if 'srcset' in a:links.extend(x.split()[0] for x in a['srcset'].split(','))
  if 'id' in a:ids.append(a['id'])
pages=list(Path('.').rglob('*.html'))
n=0
for p in pages:
 links=[];ids=[]
 Parser().feed(p.read_text())
 assert len(ids)==len(set(ids)),p
 for link in links:
  u=urlsplit(link)
  if u.scheme:continue
  if u.path:assert (p.parent/u.path).is_file(),(p,link)
  if u.fragment:assert u.fragment in ids,(p,link)
  n+=1
print(len(pages),'pages,',n,'internal links and asset references passed')
