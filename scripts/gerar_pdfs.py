"""PDFs A4 sincronizados com conteudos/programa.py, usando pypdf instalado.
Sem chamadas de rede. Fontes PDF padrão Helvetica/Helvetica-Bold (WinAnsi).
Renderizar os resultados antes de declarar revisão visual concluída.
"""
from pathlib import Path
import sys,re,json,unicodedata,hashlib
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject,NameObject,ArrayObject,NumberObject,FloatObject,DecodedStreamObject,TextStringObject
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'conteudos'))
import programa as c
import referencias as refs
OUT=ROOT/'materiais/pdf';OUT.mkdir(parents=True,exist_ok=True)
# Métricas padrão Helvetica. Caracteres latinos acentuados usam a largura da base.
ASCII_WIDTHS=[278,278,355,556,556,889,667,191,333,333,389,584,278,333,278,278,556,556,556,556,556,556,556,556,556,556,278,278,584,584,584,556,1015,667,667,722,722,667,611,778,722,278,500,667,556,833,722,778,667,778,722,667,611,722,667,944,667,667,611,278,278,278,469,556,333,556,556,500,556,556,278,556,556,222,222,500,222,833,556,556,556,556,333,500,278,556,500,722,500,500,500,334,260,334,584]
WIDTHS={chr(i+32):w for i,w in enumerate(ASCII_WIDTHS)}
def clean(t):
 return str(t).translate(str.maketrans({'→':' > ','↗':'','–':'-','—':'-','•':' / ','−':'-','✓':'[x]','☐':'[ ]','\u00a0':' '})).encode('cp1252','replace').decode('cp1252')
def width(t,size,bold=False):
 total=0
 for ch in clean(t):
  base=unicodedata.normalize('NFD',ch)[0]
  total+=WIDTHS.get(base,WIDTHS.get(ch,556))
 # A pequena reserva evita estouro em Helvetica-Bold, cujas métricas são maiores.
 return total*size/1000*(1.065 if bold else 1)
def wrap(t,size,maxwidth,bold=False):
 lines=[]
 for para in clean(t).split('\n'):
  line=''
  for word in para.split():
   if width(word,size,bold)>maxwidth:
    if line:lines.append(line);line=''
    chunk=''
    for ch in word:
     if width(chunk+ch,size,bold)>maxwidth:lines.append(chunk);chunk=''
     chunk+=ch
    line=chunk
   elif width((line+' '+word).strip(),size,bold)<=maxwidth:line=(line+' '+word).strip()
   else:lines.append(line);line=word
  if line:lines.append(line)
  elif not para:lines.append('')
 return lines
def textop(t,x,y,size=10.5,bold=False,color=(.1,.14,.23)):
 encoded=clean(t).encode('cp1252').hex().upper()
 return f'BT /{"FB" if bold else "FR"} {size} Tf {color[0]} {color[1]} {color[2]} rg 1 0 0 1 {x:.2f} {y:.2f} Tm <{encoded}> Tj ET\n'
def cor_hex(valor):
 return tuple(int(valor.lstrip('#')[i:i+2],16)/255 for i in (0,2,4))

def caixa_arredondada(x,y,w,h,raio,fundo,borda):
 r=raio;k=r*.55228475;f=' '.join(f'{v:.4f}'for v in cor_hex(fundo));b=' '.join(f'{v:.4f}'for v in cor_hex(borda))
 return (f'q {f} rg {b} RG .8 w {x+r:.2f} {y:.2f} m '
  f'{x+w-r:.2f} {y:.2f} l {x+w-r+k:.2f} {y:.2f} {x+w:.2f} {y+r-k:.2f} {x+w:.2f} {y+r:.2f} c '
  f'{x+w:.2f} {y+h-r:.2f} l {x+w:.2f} {y+h-r+k:.2f} {x+w-r+k:.2f} {y+h:.2f} {x+w-r:.2f} {y+h:.2f} c '
  f'{x+r:.2f} {y+h:.2f} l {x+r-k:.2f} {y+h:.2f} {x:.2f} {y+h-r+k:.2f} {x:.2f} {y+h-r:.2f} c '
  f'{x:.2f} {y+r:.2f} l {x:.2f} {y+r-k:.2f} {x+r-k:.2f} {y:.2f} {x+r:.2f} {y:.2f} c h B Q\n')

class PDF:
 def __init__(self,title,desc):
  self.title=title;self.pages=[];self.annotations=[];self.outlines=[];self.images={};self.flow=[];self.y=775;self.newpage()
  self.image('logo',100,fitheight=65)
  self.heading(title,1);self.para('Oficina de Inteligência Artificial aplicada à Evangelização Espírita 2027')
  self.para('3ª Jornada Pedagógica / AIJ/AP / FEAP. Revisão: '+c.DATA_REVISAO)
  self.para(desc);self.para('165 minutos de módulos + 15 minutos de intervalo = 180 minutos presenciais. Laboratório: extraclasse.')
  self.para('Este guia usa ferramentas externas e contas próprias. Não exige contratação, API ou chave de acesso. Disponibilidade e cotas podem mudar.')
  self.para('Textos e esquemas autorais são exemplos pedagógicos; referências doutrinárias devem ser conferidas nas obras. O evangelizador decide o uso final.')
  self.image('capa',450,fitheight=300)
  self.para(refs.CREDITO,size=9,bold=True)
  self.para(refs.CESSAO,size=9)
  self.para(refs.TERCEIROS,size=8.5)
  self.newpage();self.toc_index=1;self.newpage()
 def newpage(self):
  self.pages.append([]);self.annotations.append([]);self.y=775
 def ensure(self,h):
  if self.y-h<65:self.newpage()
 def heading(self,t,level=2):
  size={1:24,2:17,3:13,4:11.5}[level];lh=size*1.25;lines=wrap(t,size,495,True)
  self.ensure(max(len(lines)*lh+35,160 if level==2 else 95 if level==3 else 60))
  if level==2:self.outlines.append((clean(t),len(self.pages)-1))
  self.y-=10
  for line in lines:self.pages[-1].append(textop(line,50,self.y,size,True,(.20,.21,.50)));self.y-=lh
  self.y-=8
 def para(self,t,size=10.5,bold=False,url=None,prompt=False):
  lines=wrap(t,size,483 if prompt else 495,bold);lh=size*1.45
  for line in lines:
   self.ensure(lh+5);x=56 if prompt else 50
   if prompt:self.pages[-1].append(f'.94 .95 .98 rg 50 {self.y-4:.2f} 495 {lh+2:.2f} re f\n')
   self.pages[-1].append(textop(line,x,self.y,size,bold,(.12,.20,.36) if url else (.1,.14,.23)))
   if url:self.annotations[-1].append((x,self.y-3,x+min(495,width(line,size,bold)),self.y+size,url))
   self.y-=lh
  self.y-=7
 def items(self,xs):
  for i,t in enumerate(xs,1):self.para(str(i)+'. '+t)
 def command(self,t):self.heading('Prompt para copiar e personalizar',4);self.para(t,size=10,prompt=True)
 def image(self,nome,w=360,fitheight=None):
  f=ROOT/f'validacao/pdf-assets/{nome}.jpg';data=f.read_bytes()
  iw,ih=json.loads((ROOT/'validacao/pdf-assets/dimensoes.json').read_text(encoding='utf-8'))[nome];h=w*ih/iw
  if fitheight and h>fitheight:h=fitheight;w=h*iw/ih
  self.ensure(h+20);self.images[nome]=(data,iw,ih)
  self.pages[-1].append(f'q {w:.2f} 0 0 {h:.2f} 50 {self.y-h:.2f} cm /Im{nome} Do Q\n');self.y-=h+14
 def notes(self):
  self.ensure(100)
  self.heading('Anotações e decisão de revisão',4)
  self.ensure(58)
  for i in range(3):self.pages[-1].append(f'.7 .73 .78 RG .5 w 50 {self.y:.2f} m 545 {self.y:.2f} l S\n');self.y-=18
  self.y-=6
 def paper_preview(self):
  self.ensure(445);x=110;top=self.y;w=290;h=w*297/210;bottom=top-h
  self.pages[-1].append(f'q 1 1 1 rg .35 .4 .65 RG 1 w {x} {bottom:.2f} {w} {h:.2f} re B Q\n')
  self.pages[-1].append(textop('Uma palavra de cuidado',x+22,top-38,14,True,(.2,.21,.5)))
  self.pages[-1].append(textop('Olá,',x+22,top-64,10.5))
  for i in range(18):
   yy=top-92-i*(8*72/25.4)*(w/595.276)
   self.pages[-1].append(f'.66 .70 .78 RG .45 w {x+22} {yy:.2f} m {x+w-22} {yy:.2f} l S\n')
  self.pages[-1].append(textop('Com carinho,',x+22,bottom+42,10.5))
  _,iw,ih=self.images['logo'];logo_h=55*ih/iw
  self.pages[-1].append(f'q 55 0 0 {logo_h:.2f} {x+w-85} {bottom+20:.2f} cm /Imlogo Do Q\n')
  self.y=bottom-18
 def save(self,name):
  toc=[textop('Sumário',50,775,20,True,(.2,.21,.5))];y=737
  for title,page in self.outlines:
   for line in wrap(title,10,450):toc.append(textop(line,50,y,10));y-=15
   toc.append(textop(str(page+1),520,y+15,10));y-=7
  self.pages[self.toc_index]=toc
  assert y>60,'Sumário requer segunda página'
  writer=PdfWriter();fonts={}
  for key,font in [('FR','Helvetica'),('FB','Helvetica-Bold')]:
   fonts[NameObject('/'+key)]=writer._add_object(DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject('/'+font),NameObject('/Encoding'):NameObject('/WinAnsiEncoding')}))
  imgs={}
  for n,(data,w,h) in self.images.items():
   obj=DecodedStreamObject();obj.set_data(data);obj.update({NameObject('/Type'):NameObject('/XObject'),NameObject('/Subtype'):NameObject('/Image'),NameObject('/Width'):NumberObject(w),NameObject('/Height'):NumberObject(h),NameObject('/ColorSpace'):NameObject('/DeviceRGB'),NameObject('/BitsPerComponent'):NumberObject(8),NameObject('/Filter'):NameObject('/DCTDecode')});imgs[NameObject('/Im'+n)]=writer._add_object(obj)
  for i,commands in enumerate(self.pages):
   page=writer.add_blank_page(width=595.276,height=841.89)
   header=textop('FEAP / Oficina de IA para Evangelizadores',50,814,8.5,True,(.2,.21,.5))
   footer=textop(f'{clean(self.title)}  /  {i+1} de {len(self.pages)}',50,32,8)
   stream=DecodedStreamObject();stream.set_data((header+''.join(commands)+footer).encode('ascii'))
   page[NameObject('/Contents')]=writer._add_object(stream)
   page[NameObject('/Resources')]=DictionaryObject({NameObject('/Font'):DictionaryObject(fonts),NameObject('/XObject'):DictionaryObject(imgs)})
   ann=ArrayObject()
   for x1,y1,x2,y2,url in self.annotations[i]:
    a=DictionaryObject({NameObject('/Type'):NameObject('/Annot'),NameObject('/Subtype'):NameObject('/Link'),NameObject('/Rect'):ArrayObject([FloatObject(v)for v in [x1,y1,x2,y2]]),NameObject('/Border'):ArrayObject([NumberObject(0)]*3),NameObject('/A'):DictionaryObject({NameObject('/S'):NameObject('/URI'),NameObject('/URI'):TextStringObject(url)})});ann.append(writer._add_object(a))
   if ann:page[NameObject('/Annots')]=ann
  writer.add_metadata({'/Title':self.title,'/Author':refs.AUTOR,'/Copyright':refs.CESSAO,'/Subject':'Guia de IA aplicada à Evangelização Espírita / revisão '+c.DATA_REVISAO})
  writer._root_object[NameObject('/Lang')]=TextStringObject('pt-BR')
  for t,p in self.outlines:writer.add_outline_item(t,p)
  with (OUT/name).open('wb')as f:writer.write(f)
  return {'arquivo':name,'paginas':len(self.pages),'links':sum(map(len,self.annotations))}

def referencias(d):
 d.newpage()
 d.heading('Referências e fontes')
 d.para('Consulta: '+c.DATA_REVISAO+'. Bibliografia e documentação reunidas para conferência; a paginação pode variar entre edições.')
 d.heading('Obras doutrinárias',3)
 for f in refs.DOUTRINARIAS:
  d.para(f['titulo']+'. '+f['local'],bold=True,url=f['url']);d.para(f['nota'])
 d.heading('Referência pedagógica',3)
 for f in refs.PEDAGOGICAS:
  d.para(f['titulo']+'. '+f['local'],bold=True,url='../../referencias.html#pedagogicas');d.para(f['nota'])
 d.para('O planejamento sobre caridade é uma sugestão autoral de aplicação dessa estrutura, não uma transcrição do modelo.')
 d.heading('Histórico e conceitos de IA',3)
 for f in refs.HISTORICO:d.para(f['titulo'],size=9.5,url=f['url'])
 d.heading('Ferramentas: acessos e documentação',3)
 d.para('As condições dos serviços podem mudar. Confira os recursos disponíveis antes da atividade.',size=9.5)
 for f in refs.FERRAMENTAS:
  d.ensure(50)
  d.para(f['nome']+' - acesso oficial',size=9.5,url=f['url'])
  d.para(f['nome']+' - documentação e condições atuais',size=9.5,url=f['fonte'])
 d.heading('Uso responsável das fontes',3);d.para(refs.ORIENTACAO);d.para(refs.TERCEIROS,size=9.5)
 d.para('Consultar Referências e fontes no guia HTML',url='../../referencias.html')
def quadro(d):
 d.heading('Ferramentas: comparação e primeiros passos')
 for f in c.FERRAMENTAS:
  d.heading(f['nome'],3);d.para(f['uso']);d.para('Aplicação: '+f['exemplo']);d.para('Gratuidade e limites: '+f['limite']);d.para('Alternativa: '+f['alternativa']);d.para('Acessar '+f['nome'],url=f['url'])
 d.para('Use conta própria e endereço oficial; crie conta gratuita antecipadamente se desejar. Não informe cartão para a oficina. Nova conversa inicia contexto; o anexo, quando disponível, recebe somente documento permitido e sem dados pessoais. Se houver limite, continue manualmente ou use alternativa acessível.')
def r_block(d,r):
 d.heading(r['categoria']+' - '+r['titulo'],3);d.para('Finalidade e exemplo editorial: '+r['exemplo']);d.para('Ferramenta: '+r['ferramenta']+'. Alternativas: '+r['alternativas']);d.items(r['passos']);d.command(r['prompt']);d.para('Personalizar: '+r['campos']);d.para('Revisão: '+r['revisao'])

def historico(d):
 h=c.HISTORICO_IA
 d.heading('Breve histórico da IA',3);d.para(h['introducao']);d.para('Aprofundamento opcional para consulta. O cronograma presencial permanece em 180 minutos.')
 d.heading('1. Breve histórico da Inteligência Artificial',4)
 for t in h['linha_tempo']:
  d.ensure(90);d.heading(t['periodo']+' - '+t['titulo'],4);d.para(t['texto'])
 # Quadro com altura calculada antes de desenhar, sem separar uma linha entre páginas.
 widths=[125,180,190];size=9.5;lh=13.8
 rows=[['Tecnologia','O que é','Exemplos de aplicação']]+[[t['nome'],t['definicao'],t['aplicacoes']]for t in h['tecnologias']]
 wrapped=[[wrap(t,size,w-16,i==0 or j==0)for j,(t,w)in enumerate(zip(row,widths))]for i,row in enumerate(rows)]
 heights=[max(map(len,row))*lh+18 for row in wrapped]
 d.ensure(sum(heights)+65);d.heading('2. Principais tecnologias e tipos de IA',4)
 for i,(row,height)in enumerate(zip(wrapped,heights)):
  x=50;top=d.y
  for j,(lines,w)in enumerate(zip(row,widths)):
   color='.92 .94 .98'if i==0 else'1 1 1'
   d.pages[-1].append(f'q {color} rg .73 .78 .86 RG .5 w {x} {top-height:.2f} {w} {height:.2f} re B Q\n')
   for k,line in enumerate(lines):d.pages[-1].append(textop(line,x+8,top-13-k*lh,size,i==0 or j==0))
   x+=w
  d.y-=height
 d.y-=12
 # Vetor com texto real: corresponde ao diagrama responsivo do HTML.
 d.ensure(655);d.heading('3. Como essas tecnologias se relacionam',4)
 top=d.y;bottom=top-400
 boxes=[(50,495,400,'#fbfcff','#7b85ad','#343582'),(65,465,335,'#f0f4fb','#6c87a9','#155d93'),(80,435,270,'#edf7f2','#5b826d','#17623e'),(95,405,205,'#f2f1fa','#8279a7','#343582')]
 for i,(x,w,height,fill,stroke,ink)in enumerate(boxes):
  box_top=top-50*i
  d.pages[-1].append(caixa_arredondada(x,bottom+15*i,w,height,14,fill,stroke))
  label=h['diagrama']['niveis'][i];fs=16 if i==0 else 14
  d.pages[-1].append(textop(label,x+(w-width(label,fs,True))/2,box_top-27,fs,True,cor_hex(ink)))
 for i,r in enumerate(h['diagrama']['ramos']):
  x=110+195*i;w=180;box_top=top-200;box_bottom=bottom+60
  stroke='#8279a7'if i==0 else'#5b826d';accent=cor_hex('#343582'if i==0 else'#137043')
  d.pages[-1].append(caixa_arredondada(x,box_bottom,w,box_top-box_bottom,10,'#ffffff',stroke))
  d.pages[-1].append(f'q {accent[0]} {accent[1]} {accent[2]} RG 2.2 w {x+11} {box_top-.5:.2f} m {x+w-11} {box_top-.5:.2f} l S Q\n')
  title=r['titulo'];d.pages[-1].append(textop(title,x+(w-width(title,13,True))/2,box_top-25,13,True,cor_hex('#343582'if i==0 else'#17623e')))
  yy=box_top-52
  for item in r['itens']:
   for line in wrap(item,11,w-24):d.pages[-1].append(textop(line,x+(w-width(line,11))/2,yy,11,False,cor_hex('#19243c')));yy-=17
   yy-=6
 d.y=bottom-20;d.para(h['diagrama']['legenda'],size=9.5);d.para(h['diagrama']['nota'],size=9.5)
 d.para('Para aprofundar: '+h['aprofundamento']['titulo'],url=h['aprofundamento']['url'])
 d.heading('Fontes e notas de consulta',4);d.para('Consulta em '+h['consulta']+'. Os períodos sintetizam marcos e expansão; não são datas de invenção de todas as técnicas.',size=9.5)
 for f in h['fontes']:d.para(f['titulo'],size=9.5,url=f['url'])

def quadro_multimidia(d):
 widths=[85,135,145,130];size=9.2;lh=13.4
 header=[wrap(t,size,w-16,True)for t,w in zip(['Ferramenta','Características e aplicação','Conta gratuita e cuidados','Alternativa e fonte'],widths)]
 def altura(row):return max(map(len,row))*lh+20
 def desenhar(row,cabecalho=False,f=None):
  x=50;top=d.y;height=altura(row)
  for j,(lines,w)in enumerate(zip(row,widths)):
   fundo='.92 .94 .98'if cabecalho or j==0 else'1 1 1'
   d.pages[-1].append(f'q {fundo} rg .73 .78 .86 RG .5 w {x} {top-height:.2f} {w} {height:.2f} re B Q\n')
   for k,line in enumerate(lines):
    yy=top-15-k*lh;url=f['url']if f and j==0 else f['fonte']if f and j==3 and k==len(lines)-1 else None
    d.pages[-1].append(textop(line,x+8,yy,size,cabecalho or j==0,(.12,.20,.36)if url else(.1,.14,.23)))
    if url:d.annotations[-1].append((x+8,yy-3,x+8+min(w-16,width(line,size,j==0)),yy+size,url))
   x+=w
  d.y-=height
 rows=[]
 for f in c.MULTIMIDIA:
  texts=[f['nome'],f['uso'],f['limite'],f['alternativa']]
  row=[wrap(t,size,w-16,j==0)for j,(t,w)in enumerate(zip(texts,widths))];row[3]+=['','Condições oficiais'];rows.append((f,row))
 d.ensure(altura(header)+altura(rows[0][1])+70);d.heading('Seção A - Produção multimídia',3)
 desenhar(header,True)
 for f,row in rows:
  if d.y-altura(row)<65:d.newpage();desenhar(header,True)
  desenhar(row,f=f)
 d.y-=14

def module(d,m,extras=True):
 d.heading(f'Módulo {m["n"]:02} - {m["titulo"]} ({m["tempo"]} min)')
 d.heading('Objetivos',3);d.para(m['objetivo'])
 if m['n']==1:historico(d)
 for label,key in [('Conhecimentos essenciais','conceito'),('Demonstração do facilitador','demo')]:d.heading(label,3);d.para(m[key])
 d.para('Ferramentas: '+', '.join(m['ferramentas']));d.heading('Atividade presencial: passo a passo',3);d.items(m['pratica']);d.command(m['prompt']);d.heading('Exemplo e revisão',3);d.para(m['exemplo']);d.para(m['revisao']);d.para('Alternativa: '+m['alternativa']);d.para('Síntese: '+m['sintese']);d.para('Orientação do facilitador: '+m['facilitador']);d.para(f'Continue em casa: laboratório, trilha {m["n"]}; fora dos 180 minutos.')
 if m['n']==2:
  d.heading('Comparação de prompts e construtor',3);d.para('Genérico: crie uma atividade sobre caridade. Contextualizado: informe público, objetivo e duração. Estruturado: acrescente papel, tarefa, formato, condições e restrições. Refinado: peça uma mudança específica e confira o resultado. No HTML, marque componentes no construtor e copie o comando. Neste PDF, selecione o texto e personalize antes de enviar.')
  d.command('Vou colar uma atividade sobre caridade para 7 a 9 anos em 15 minutos. Se estiver ausente, peça-a. Preserve o objetivo e a duração; troque a escrita por expressão oral ou desenho e explique as mudanças. Não invente citações. Use português do Brasil.')
 if m['n']==4:
  d.heading('Exemplo autoral completo: encontro de 60 minutos',3);d.para('Público: 12 crianças de 7 a 9 anos; tema caridade; objetivo reconhecer atitude de auxílio e explicar como praticá-la; papel, lápis, cartões e cartolina. Fonte: questão 886, conferida. Proposta diferente do modelo de afetividade.')
  for t,s in c.EXEMPLO_PLANO:d.heading(t,4);d.para(s)
  d.para('No formulário HTML personalize tema, subtema, público, quantidade, contexto, objetivo, tempo, fonte e recursos. Os campos apenas montam texto localmente; não há chamada a uma IA.')
 if m['n']==6:
  d.image('inicio',390);d.para('Antes: quadros locais esquemáticos, não resultados atribuídos a uma ferramenta.');d.image('fim',390);d.para('Depois: livros junto ao peito; comparar preservação dos personagens e do cenário.')
 if m['n']==7:
  quadro_multimidia(d)
  d.para('O vídeo local tem 15 segundos, resolução 800 x 450 e não possui faixa de áudio. Alternativa: dois quadros com leitura ao vivo e transcrição. Roteiro não é arquivo de áudio ou vídeo pronto.')
  d.heading('Seção B - Impressão',3);d.para('A4: 210 x 297 mm; margens iniciais de 15 mm. Imagens raster: resolução suficiente no tamanho final; 300 ppp é referência comum. Prefira vetores para contornos e linhas. Revise texto editável, contraste, espaço de escrita, direitos e área de corte. Exporte PDF ou use Imprimir / Salvar como PDF; abra o arquivo e faça prova a 100%, inclusive em escala de cinza.')
 if m['n']in [4,8]:d.heading('Checklist de revisão humana',3);d.items(['[ ] '+x for x in c.CHECKLIST])
 if extras:
  for r in c.RECURSOS:
   if r['id']in m['recursos']:r_block(d,r)
def montar_caderno():
 d=PDF('Caderno de exercícios','54 exercícios completos em oito trilhas, com campos de reflexão, conclusão e projeto integrador. Práticas extraclasse; registre as decisões sem dados de participantes.')
 for n,t in enumerate(c.TRILHAS,1):
  d.heading(f'Trilha {n} - {t}')
  for e in [e for e in c.EXERCICIOS if e['trilha']==n]:
   d.heading('[ ] '+e['titulo'],3);d.para(f'{e["nivel"]} / {e["tempo"]} min estimados / {e["tipo"]}');d.para('Objetivo: '+e['objetivo']);d.para('Ferramenta: '+e['ferramenta']+'. Alternativas: '+e['alternativas']);d.para('Conhecimentos necessários: '+e['necessarios']);d.items(e['passos']);d.command(e['prompt']);d.para('Campos personalizáveis: '+e['campos']);d.para('Resultado esperado: '+e['esperado']);d.para('Critérios de avaliação: '+e['criterios']);d.para('Reflexão: '+e['reflexao']);d.para('Desafio: '+e['desafio']);d.para('Limite gratuito: '+e['limite']);d.notes()
 d.heading(c.PROJETO['titulo']);d.para('Desafio integrador: aproximadamente 3 horas distribuídas em vários dias; sem exigência de ferramenta paga.');d.items(c.PROJETO['passos'])
 d.heading('Personalizar o planejamento',3)
 d.para('No Laboratório de Práticas HTML, o prompt é escrito automaticamente conforme os campos, escolhas e checklists. Este caderno contém o exemplo inicial; use-o como base ou abra o formulário para obter seu próprio comando.')
 d.para('Abrir o construtor do projeto no guia HTML',url='../../exercicios-praticos.html#projeto-integrador')
 for grupo in c.PROJETO_CONFIG['grupos']:
  d.heading(grupo['titulo'],4);d.para('Campos: '+ '; '.join(f['rotulo'] for f in grupo['campos'])+'.')
 d.para('Complementos opcionais: '+', '.join(e['rotulo'] for e in c.PROJETO_CONFIG['extras'])+'. Os checklists registram declarações do participante e não certificam o conteúdo. Não são enviados dados pelo formulário nem persistidas suas escolhas.')
 d.para('Copie o comando personalizado e, se escolheu usar o documento completo, anexe modelo.pdf à IA. Revise texto, seis momentos, fontes e soma dos tempos. Só depois peça o PDF final. Se a ferramenta não gerar um arquivo real, solicite HTML completo, salve e use Imprimir > Salvar como PDF, em A4. Uma descrição ou link fictício não é um PDF.')
 d.command(c.PROJETO['prompt']);d.ensure(330);d.heading('Revisão final e autoavaliação',3);d.para('Autoavaliação: '+c.PROJETO['avaliacao']);d.items(['[ ] '+t for t in c.CHECKLIST]);d.notes();referencias(d);return d.save('caderno-exercicios.pdf')

def registrar(reports):
 caminho=ROOT/'validacao/pdfs-geracao.json'
 anteriores=json.loads(caminho.read_text(encoding='utf-8')).get('materiais',[]) if caminho.exists() else []
 materiais={r['arquivo']:r for r in anteriores};materiais.update({r['arquivo']:r for r in reports})
 fontes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in ['conteudos/programa.py','conteudos/projeto_integrador.py','conteudos/historico_ia.py','conteudos/referencias.py']}
 caminho.write_text(json.dumps({'fontes_sha256':fontes,'materiais':list(materiais.values()),'ultima_operacao':[r['arquivo']for r in reports],'observacao':'Geração não equivale a inspeção visual.'},ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(reports,ensure_ascii=False,indent=2))

def montar():
 if '--somente-caderno' in sys.argv:registrar([montar_caderno()]);return
 reports=[]
 d=PDF('Oficina completa','Roteiro para conduzir os oito módulos presenciais; objetivos, conceitos, práticas, exemplos e prompts.')
 d.heading('Apresentação e cronograma');d.para('Resultado esperado: um planejamento revisado e recursos coerentes com o objetivo do encontro. Aprofundamentos são consulta ou extraclasse; realizar uma prática principal por módulo.')
 for m in c.MODULOS:
  if m['n']==5:d.para('Intervalo: 15 minutos.')
  d.para(f'{m["n"]:02}. {m["titulo"]}: {m["tempo"]} minutos.')
 quadro(d)
 for m in c.MODULOS:
  if m['n']==5:d.heading('Intervalo - 15 minutos');d.para('Descanse, salve o roteiro e organize o retorno. A próxima etapa usa o planejamento revisado para criar um recurso.')
  module(d,m)
 d.heading('Síntese e continuidade',3)
 d.para('O evangelizador escolhe, confere e adapta. Use o laboratório para aprofundar a prática em casa, no seu ritmo, sem incluir os exercícios nos 180 minutos presenciais. Escolha uma trilha e uma tarefa que ajude seu próximo encontro.')
 d.items(c.TRILHAS)
 referencias(d);reports.append(d.save('oficina-completa.pdf'))
 d=PDF('Guia prático ilustrado','Consulta autônoma: tutoriais, exemplos editoriais, orientações de acesso e prompts por finalidade.')
 quadro(d)
 for m in c.MODULOS:module(d,m,extras=False)
 d.heading('Biblioteca e galeria de exemplos')
 for r in c.RECURSOS:r_block(d,r)
 d.heading('Papel de carta: exemplo de composição',3);d.para('Modelo para montar no editor em A4: título Uma palavra de cuidado; saudação; 18 linhas com 8 mm de espaçamento; margem de 15 mm; bordas decorativas discretas e logo original sem redesenho. A prévia abaixo está reduzida; o documento de uso deve ser montado e conferido em A4 real.');d.paper_preview()
 referencias(d);reports.append(d.save('guia-pratico-ilustrado.pdf'))
 if '--oficina-e-guia' not in sys.argv:reports.append(montar_caderno())
 registrar(reports)
if __name__=='__main__':montar()
