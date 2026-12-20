"""Teste HTTP local temporário: respostas e MIME; não executa JavaScript."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from urllib.request import urlopen
from urllib.parse import quote
import functools,json
ROOT=Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
def testar():
 report={'ambiente':'servidor HTTP local Python; sem navegador','resultados':[]}
 server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)))
 thread=Thread(target=server.serve_forever,daemon=True);thread.start()
 try:
  files=list(ROOT.glob('*.html'))+list((ROOT/'assets').rglob('*'))+list((ROOT/'materiais').rglob('*.pdf'))+list((ROOT/'materiais').rglob('*.html'))
  for f in files:
   if not f.is_file():continue
   rel=f.relative_to(ROOT).as_posix()
   with urlopen(f'http://127.0.0.1:{server.server_port}/'+quote(rel))as r:
    body=r.read();report['resultados'].append({'arquivo':rel,'status':r.status,'mime':r.headers.get_content_type(),'bytes':len(body)})
    assert r.status==200 and body
 finally:server.shutdown();server.server_close();thread.join()
 (ROOT/'validacao/http.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print('HTTP local:',len(report['resultados']),'arquivos com resposta 200; servidor encerrado.')
if __name__=='__main__':testar()
