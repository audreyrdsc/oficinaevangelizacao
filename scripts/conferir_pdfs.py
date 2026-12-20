"""Verificações estruturais e textuais dos PDFs. Complementa a inspeção visual."""
from pathlib import Path
import sys,json,re,hashlib
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'conteudos'));sys.path.insert(0,str(ROOT/'scripts'))
import programa as c
import referencias as refs
from gerar_pdfs import clean
def norm(t):return re.sub(r'\s+','',clean(t))
def conferir():
 result=[]
 for file in (ROOT/'materiais/pdf').glob('*.pdf'):
  r=PdfReader(file);texts=[p.extract_text()or'' for p in r.pages];erros=[]
  for i,p in enumerate(r.pages):
   if abs(float(p.mediabox.width)-595.276)>1 or abs(float(p.mediabox.height)-841.89)>1:erros.append(f'página {i+1}: tamanho não A4')
   if len(texts[i])<80:erros.append(f'página {i+1}: quase sem texto')
   if f'{i+1} de {len(r.pages)}'not in texts[i]:erros.append(f'página {i+1}: numeração ausente')
  body=[]
  def visitor(text,cm,tm,font,size):
   if 60<float(tm[5])<800:body.append(text)
  for page in r.pages:page.extract_text(visitor_text=visitor)
  texto=norm(''.join(body));prompts=[e['prompt']for e in c.EXERCICIOS]if file.name=='caderno-exercicios.pdf'else [m['prompt']for m in c.MODULOS]+[r['prompt']for r in c.RECURSOS if file.name=='guia-pratico-ilustrado.pdf' or r['id']!='planejamento']
  if file.name=='caderno-exercicios.pdf':prompts.append(c.PROJETO['prompt'])
  for n,t in enumerate(prompts,1):
   if norm(t)not in texto:erros.append(f'prompt {n}: não localizado integralmente')
  for m in c.MODULOS:
   if file.name!='caderno-exercicios.pdf'and norm(m['titulo'])not in texto:erros.append('Módulo ausente: '+m['titulo'])
  if file.name!='caderno-exercicios.pdf':
   for f in c.MULTIMIDIA:
    for k in ['nome','uso','limite','alternativa']:
     if norm(f[k])not in texto:erros.append('Multimídia ausente: '+f['nome']+' / '+k)
   h=c.HISTORICO_IA
   esperados=[t[k]for t in h['linha_tempo']for k in ['periodo','titulo','texto']]+[t[k]for t in h['tecnologias']for k in ['nome','definicao','aplicacoes']]+h['diagrama']['niveis']+[h['diagrama']['legenda'],h['diagrama']['nota']]
   for t in esperados:
    if norm(t)not in texto:erros.append('Histórico ausente: '+t[:65])
   urls=[str(a.get_object().get('/A',{}).get('/URI',''))for p in r.pages for a in p.get('/Annots',[])]
   if h['aprofundamento']['url']not in urls:erros.append('Link do histórico IBM ausente')
  inteiro=norm(''.join(texts))
  if norm('Referências e condições de uso')in inteiro:erros.append('Título antigo de referências ainda presente')
  for t in ['Referências e fontes',refs.CREDITO,refs.CESSAO,refs.ORIENTACAO]:
   if norm(t)not in inteiro:erros.append('Referência ou crédito ausente: '+t[:50])
  if r.metadata.author!=refs.AUTOR:erros.append('Autoria dos metadados divergente')
  urls={str(a.get_object().get('/A',{}).get('/URI',''))for p in r.pages for a in p.get('/Annots',[])}
  esperados=[f['url']for f in refs.DOUTRINARIAS+refs.HISTORICO]+[f[k]for f in refs.FERRAMENTAS for k in ['url','fonte']]+['../../referencias.html','../../referencias.html#pedagogicas']
  for u in esperados:
   if u not in urls:erros.append('Fonte central ausente: '+u)
  links=sum(len(p.get('/Annots',[]))for p in r.pages)
  result.append(dict(arquivo=file.name,paginas=len(r.pages),links=links,prompts_conferidos=len(prompts),erros=erros,sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
 (ROOT/'validacao/pdfs-conferencia.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2));return any(x['erros']for x in result)
if __name__=='__main__':sys.exit(conferir())
