"""Valida conteúdo e referências locais e prepara DOM para testes de unidade.
Não substitui testes visuais ou de acessibilidade em navegador.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
from collections import Counter
import json,re,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'conteudos'))
import programa as c
import laboratorio as lab
VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
class Parser(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.refs=[];self.copies=[];self.errors=[];self.stack=[];self.tree={'tag':'document','attrs':{},'children':[]};self.nodes=[self.tree];self.h1=0
 def handle_starttag(self,t,a):
  d=dict(a);node={'tag':t,'attrs':d,'children':[]};self.nodes[-1]['children'].append(node)
  if t=='h1':self.h1+=1
  if 'id'in d:self.ids.append(d['id'])
  for k in ['href','src','poster']+(['data']if t=='object'else[]):
   if k in d:self.refs.append(d[k])
  if 'data-copy'in d:self.copies.append(d['data-copy'])
  if t=='img' and 'alt' not in d:self.errors.append('Imagem sem alt')
  if t not in VOID:self.stack.append(t);self.nodes.append(node)
 def handle_endtag(self,t):
  if t in VOID:return
  if not self.stack or self.stack[-1]!=t:self.errors.append('Fechamento inválido: '+t)
  else:self.stack.pop();self.nodes.pop()
 def handle_data(self,t):self.nodes[-1]['children'].append(t)
def validar():
 (ROOT/'validacao').mkdir(exist_ok=True)
 report={'tipo':'análise estática, sem navegador','paginas':{},'erros':[],'exercicios_por_trilha':[sum(e['trilha']==n for e in c.EXERCICIOS)for n in range(1,9)],'total_minutos':sum(m['tempo']for m in c.MODULOS)+15}
 por_trilha=[sum(m['trilha']==n for m in lab.MISSOES)for n in range(1,9)]
 principais_por_trilha=[sum(m['trilha']==n and m.get('papel')=='principal' for m in lab.MISSOES)for n in range(1,9)]
 papeis={p:sum(m.get('papel')==p for m in lab.MISSOES)for p in ['principal','opcional']}
 report['laboratorio']={'versao':lab.VERSAO,'trilhas':len(lab.TRILHAS),'missoes':len(lab.MISSOES),'missoes_principais':papeis['principal'],'missoes_opcionais':papeis['opcional'],'missoes_por_trilha':por_trilha,'principais_por_trilha':principais_por_trilha,'niveis':[n['id'] for n in lab.NIVEIS]}
 if len(lab.TRILHAS)!=8 or papeis!={'principal':16,'opcional':16} or por_trilha!=[4]*8 or principais_por_trilha!=[2]*8:report['erros'].append('Laboratório: esperado oito trilhas, duas missões principais e duas opcionais por trilha')
 if [n['id'] for n in lab.NIVEIS]!=['Explorador','Criador','Investigador','Integrador']:report['erros'].append('Laboratório: níveis de aprendizagem divergentes do plano')
 ids_missoes=[m['id']for m in lab.MISSOES]
 if len(ids_missoes)!=len(set(ids_missoes)):report['erros'].append('Laboratório: IDs de missão duplicados')
 campos_lab=['situacao','objetivo','competencias','modulos','nivel','tempo','tipo','dependencias','ferramentas','alternativa','materiais','passos','prompt','produto','criterios','exemplo','perguntas','desafio','proxima','criterios_revisao']
 for m in lab.MISSOES:
  if m.get('papel') not in {'principal','opcional'}:report['erros'].append(m['id']+': papel inválido')
  for k in campos_lab:
   if not m.get(k):report['erros'].append(m['id']+': campo ausente ou vazio '+k)
  if any(not 1<=n<=8 for n in m.get('modulos',[])):report['erros'].append(m['id']+': módulo relacionado inválido')
 parsers={};fixtures={}
 for f in list(ROOT.glob('*.html'))+list((ROOT/'materiais').rglob('*.html')):
  name=f.relative_to(ROOT).as_posix();p=Parser();p.feed(f.read_text(encoding='utf-8'));parsers[name]=p;fixtures[name]=p.tree
 for name,p in parsers.items():
  errs=p.errors+['ID repetido: '+i for i,n in Counter(p.ids).items()if n>1]
  if p.stack:errs.append('Tags sem fechamento: '+str(p.stack))
  if p.h1!=1:errs.append('Deve haver um h1')
  for ref in p.refs:
   u=urlparse(ref)
   if u.scheme or ref.startswith('//'):continue
   target=((ROOT/unquote(u.path).lstrip("/")) if u.path.startswith("/") else (ROOT/name).parent/unquote(u.path)).resolve() if u.path else ROOT/name
   if not target.exists():errs.append('Caminho ausente: '+ref)
   elif u.fragment and target.relative_to(ROOT).as_posix() in parsers and u.fragment not in parsers[target.relative_to(ROOT).as_posix()].ids:errs.append('Âncora ausente: '+ref)
  for id in p.copies:
   if id not in p.ids:errs.append('Destino de cópia ausente: '+id)
  report['paginas'][name]={'ids':len(p.ids),'botoes_copiar':len(p.copies),'erros':errs}
  report['erros']+= [name+': '+e for e in errs]
 css=ROOT/'assets/css/estilos.css'
 for ref in re.findall(r'url\(["\']?([^\)"\']+)',css.read_text(encoding='utf-8')):
  if not urlparse(ref).scheme and not (css.parent/ref).exists():report['erros'].append('CSS: '+ref)
 assert report['total_minutos']==180
 assert report['exercicios_por_trilha']==[4,6,7,7,8,7,9,6]
 required=['titulo','objetivo','nivel','tempo','tipo','ferramenta','alternativas','necessarios','passos','prompt','campos','esperado','criterios','reflexao','desafio','limite']
 for e in c.EXERCICIOS:
  for k in required:
   if not e.get(k):report['erros'].append(e['id']+': campo vazio '+k)
  assert len(e['passos'])>=3 and len(e['prompt'])>30, e['id']
 prompts=[m['prompt']for m in c.MODULOS]+[r['prompt']for r in c.RECURSOS]+[e['prompt']for e in c.EXERCICIOS]+[c.PROJETO['prompt']]
 report['prompts_distintos_fonte']=len(set(prompts))
 report['comandos_fonte']=len(prompts)
 def pre_texts(n):
  if isinstance(n,str):return []
  if n['tag']=='pre':return [''.join(n['children'])]
  return [t for child in n['children'] for t in pre_texts(child)]
 report['prompts_distintos_html']=len(set(t for tree in fixtures.values()for t in pre_texts(tree)))
 (ROOT/'validacao/estatica.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 (ROOT/'validacao/dom-fixtures.json').write_text(json.dumps(fixtures,ensure_ascii=False),encoding='utf-8')
 print(json.dumps(report,ensure_ascii=False,indent=2));return len(report['erros'])
if __name__=='__main__':sys.exit(bool(validar()))
