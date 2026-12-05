import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, datetime, pathlib
queries=['日月光 高雄 擴廠 產能','日月光 K12 K22 K61','日月光 K18B K28','日月光 楠梓 第三園區 楠電','日月光 高雄 先進封裝 設備 檢測']
p=pathlib.Path('data/news.json'); old=json.loads(p.read_text()) if p.exists() else {'items':[]}; items={i['url']:i for i in old['items']}; success=0
for q in queries:
 try:
  url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':q+' when:90d','hl':'zh-TW','gl':'TW','ceid':'TW:zh-Hant'})
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=25) as r: root=ET.fromstring(r.read())
  for i in root.findall('./channel/item'):
   u=i.findtext('link',''); t=i.findtext('title',''); date=i.findtext('pubDate','')
   if u and t: items[u]={'title':t,'url':u,'date':date,'query':q}
  success+=1
 except Exception as e: print(q,e)
if not success: raise SystemExit('All feeds failed; retaining previous data')
from email.utils import parsedate_to_datetime
def sort(i):
 try:return parsedate_to_datetime(i['date']).timestamp()
 except:return 0
p.write_text(json.dumps({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'items':sorted(items.values(),key=sort,reverse=True)[:200]},ensure_ascii=False,indent=2))
