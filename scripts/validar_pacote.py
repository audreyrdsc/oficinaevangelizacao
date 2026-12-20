from pathlib import Path
from urllib.parse import urlparse,unquote
from html.parser import HTMLParser
import zipfile,posixpath,json
ROOT=Path(__file__).resolve().parents[1]
class P(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.ids=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id'in d:self.ids.append(d['id'])
  for k in ['href','src','poster']+(['data']if t=='object'else[]):
   if k in d:self.refs.append(d[k])
def testar():
 erros=[]
 with zipfile.ZipFile(ROOT/'Oficina_FEAP_Revisada.zip')as z:
  nomes=set(z.namelist());pages={}
  for name in nomes:
   if name.endswith('.html'):
    p=P();p.feed(z.read(name).decode('utf-8'));pages[name]=p
  for name,p in pages.items():
   for ref in p.refs:
    u=urlparse(ref)
    if u.scheme or ref.startswith('//'):continue
    target=posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(u.path)))if u.path else name
    if target not in nomes:erros.append(name+': '+ref)
    elif u.fragment and target in pages and u.fragment not in pages[target].ids:erros.append(name+': âncora '+ref)
  assert z.testzip()is None
 result={'arquivo':'Oficina_FEAP_Revisada.zip','arquivos':len(nomes),'htmls':len(pages),'erros_locais':erros,'modelo_publico':'excluído; ligação para página explicativa','publicacao_externa':False}
 (ROOT/'validacao/pacote-validacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2));assert not erros
if __name__=='__main__':testar()
