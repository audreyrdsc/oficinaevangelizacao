"""Gera HTML estático a partir da fonte editorial. Execute: py -3.13 scripts/gerar_site.py."""
from pathlib import Path
import sys, json, html, base64, re
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'conteudos'))
import programa as c
import referencias as refs
import ilustracao as il
from acessos_trilhas import ACESSOS_TRILHAS
E=lambda x:html.escape(str(x),quote=True)
def p(s):return '<p>'+E(s)+'</p>'
def lista(xs,ordenada=False):
    t='ol' if ordenada else 'ul'
    return '<'+t+'>'+''.join('<li>'+E(x)+'</li>' for x in xs)+'</'+t+'>'
PLATAFORMAS={f['url'].rstrip('/'):f for f in json.loads((ROOT/'conteudos/plataformas.json').read_text(encoding='utf-8'))}
DOCUMENTOS={f['id']:f for f in json.loads((ROOT/'conteudos/documentos.json').read_text(encoding='utf-8'))}
def externo(nome,url,compacto=False):
    f=PLATAFORMAS.get(url.rstrip('/'))
    if f:
        dica=f['nome']+' — '+f['descricao']
        if f.get('identificacao'):dica+=' '+f['identificacao']
        classe='plataforma-link catalogo-link' if f.get('categoria')=='catalogo' else 'plataforma-link'
        if compacto:classe+=' plataforma-compacta'
        tamanho=24 if compacto else 36
        return f'<a class="{classe}" href="{E(url)}" target="_blank" rel="noopener noreferrer" title="{E(dica)}" data-dica="{E(dica)}" aria-label="{E(f["nome"])} (abre em nova aba)"><img src="assets/imagens/plataformas/{E(f["icone"])}" width="{tamanho}" height="{tamanho}" alt=""><span class="plataforma-nome" aria-hidden="true">{E(f["nome"])}</span></a>'
    return f'<a href="{E(url)}" target="_blank" rel="noopener noreferrer">{E(nome)} <span class="sr-only">(abre em nova aba)</span><span aria-hidden="true"> ↗</span></a>'
LINKS={f['nome']:f['url'] for f in c.FERRAMENTAS}
LINKS.update({f['nome']:f['url'] for f in c.MULTIMIDIA})
def ferramentas(nomes):return '<div class="ferramentas">'+ ''.join(externo(n,LINKS[n]) if n in LINKS else '<span>'+E(n)+'</span>' for n in nomes)+'</div>'
def catalogos(id):
    links=''.join(externo(f['nome'],f['url']) for f in PLATAFORMAS.values() if f.get('categoria')=='catalogo')
    return f'<section class="catalogos" aria-labelledby="{id}"><h3 id="{id}">Catálogos de Ferramentas de IA</h3>'+p('Diretórios para conhecer outras ferramentas por finalidade e categoria.')+'<div class="ferramentas catalogos-links">'+links+'</div></section>'

def referencia_estudo(titulo,local,descricao,url):
    livro='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 5c-3-2-6-2-10-1v15c4-1 7-1 10 1 3-2 6-2 10-1V4c-4-1-7-1-10 1Z"/><path d="M12 5v15"/></svg>'
    dica=local+' — '+titulo+'. Consulte o texto no Kardecpedia.'
    return '<li><a class="referencia-link" href="'+E(url)+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'"><span class="referencia-icone" aria-hidden="true">'+livro+'</span><span class="referencia-texto"><strong>'+E(titulo)+'</strong><span class="referencia-local">'+E(local)+'</span><span class="referencia-descricao">'+E(descricao)+'</span></span><span class="referencia-seta" aria-hidden="true">↗</span><span class="sr-only">(abre em nova aba)</span></a></li>'
def referencias_estudo(base):
    fontes=[('O Livro dos Espíritos','Questão 886','Confira a referência e leia seu contexto no Kardecpedia.',c.LE886),('O Evangelho segundo o Espiritismo','Capítulo XIII','Compare o capítulo com a referência pesquisada no Kardecpedia.',c.ESE13)]
    links=''.join(referencia_estudo(*fonte) for fonte in fontes)
    return '<section class="referencias-estudo" aria-labelledby="'+base+'-fontes"><h3 id="'+base+'-fontes">Consulte as fontes originais</h3><ul class="referencias-estudo-lista">'+links+'</ul></section>'
def ferramentas_exercicio(e):
    nomes=list(f['nome'] for f in c.FERRAMENTAS) if e['ferramenta'].startswith('As seis') else [n for n in LINKS if n.casefold() in e['ferramenta'].casefold()]
    return ferramentas(nomes) if nomes else '<p><a href="guia-pratico.html#ferramentas">Consultar ferramentas e alternativas oficiais</a></p>'
def atalho_pdf(chave='questao886',copiar=False):
    d=DOCUMENTOS[chave];dica='Abrir o PDF da questão 886 em nova aba.'
    if copiar:
        dica='Tentar copiar o PDF; sem suporte, baixar para anexar ao NotebookLM.'
        return '<a class="btn" href="'+E(d['caminho'])+'" download="'+E(d['nome'])+'" data-copy-pdf="'+E(chave)+'" title="'+E(dica)+'" data-dica="'+E(dica)+'">Copiar PDF (se compatível)</a>'
    icone='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M14 2H5a1 1 0 0 0-1 1v18a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V8Z"/><path d="M14 2v6h6"/><text x="6" y="17" fill="currentColor" stroke="none" font-family="Arial,sans-serif" font-size="6.5" font-weight="700">PDF</text></svg>'
    return '<a class="acao-pdf" href="'+E(d['caminho'])+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="Abrir PDF — questão 886 (abre em nova aba)">'+icone+'</a>'

def prompt(id,texto,titulo='Prompt completo',ferramenta=None,arquivo=None):
    acoes=f'<button type="button" data-copy="{E(id)}" aria-label="Copiar {E(titulo)}">Copiar prompt</button>'
    if ferramenta or arquivo:acoes='<div class="acoes-prompt">'+acoes+(externo(ferramenta,LINKS[ferramenta],compacto=True) if ferramenta else '')+(atalho_pdf(arquivo) if arquivo else '')+'</div>'
    if arquivo:acoes+='<p class="ajuda-pdf"><a href="'+E(DOCUMENTOS[arquivo]['pagina'])+'">Ver o PDF de apoio e como anexá-lo no NotebookLM</a></p>'
    return f'<div class="comando"><h4>{E(titulo)}</h4><pre class="prompt" id="{E(id)}">{E(texto)}</pre>'+acoes+'</div>'
def detalhe(titulo,corpo,classe=''):
    return f'<details class="{classe}"><summary>{E(titulo)}</summary>{corpo}</details>'

def historico_ia(base):
    h=c.HISTORICO_IA;d=h['diagrama']
    linha='<ol class="linha-tempo-ia">'+''.join('<li><span class="periodo-ia">'+E(t['periodo'])+'</span><div><h4>'+E(t['titulo'])+'</h4>'+p(t['texto'])+'</div></li>' for t in h['linha_tempo'])+'</ol>'
    rows=''.join('<tr><th scope="row">'+E(t['nome'])+'</th><td>'+E(t['definicao'])+'</td><td>'+E(t['aplicacoes'])+'</td></tr>' for t in h['tecnologias'])
    tabela='<div class="tabela-rolagem" tabindex="0" role="region" aria-label="Tecnologias e tipos de IA; role horizontalmente se necessário"><table class="tabela-historico"><caption>Conceitos para reconhecer as diferenças e relações</caption><thead><tr><th scope="col">Tecnologia</th><th scope="col">O que é</th><th scope="col">Exemplos de aplicação</th></tr></thead><tbody>'+rows+'</tbody></table></div>'
    ramos='<div class="diagrama-ramos">'+''.join('<div class="diagrama-ramo"><strong>'+E(r['titulo'])+'</strong>'+''.join(p(t) for t in r['itens'])+'</div>' for r in d['ramos'])+'</div>'
    esquema=ramos
    for i,t in reversed(list(enumerate(d['niveis']))):esquema=f'<div class="diagrama-camada camada-{i}"><strong class="diagrama-titulo">{E(t)}</strong>'+esquema+'</div>'
    diagrama='<figure class="diagrama-ia" aria-labelledby="'+base+'-diagrama-legenda">'+esquema+'<figcaption id="'+base+'-diagrama-legenda">'+E(d['legenda'])+'</figcaption></figure>'+p(d['nota'])
    fontes=detalhe('Fontes e notas de consulta',p('Fontes consultadas em '+h['consulta']+'. Os períodos são uma síntese didática e não datas de invenção de todas as técnicas. O diagrama foi reconstruído com texto acessível a partir da referência visual fornecida.')+'<ul>'+''.join('<li>'+externo(f['titulo'],f['url'])+'</li>' for f in h['fontes'])+'</ul>')
    corpo='<div class="historico-conteudo">'+p(h['introducao'])+p('Aprofundamento opcional: consulte depois da apresentação; o cronograma presencial permanece em 180 minutos.')+'<h3>1. Breve histórico da Inteligência Artificial</h3>'+linha+'<h3>2. Principais tecnologias e tipos de IA</h3>'+tabela+'<h3>3. Como essas tecnologias se relacionam</h3>'+diagrama+'<p class="aprofundar-ia"><strong>Para aprofundar seus conhecimentos:</strong> '+externo(h['aprofundamento']['titulo'],h['aprofundamento']['url'])+'</p>'+fontes+'</div>'
    return detalhe('Breve histórico da IA',corpo,'historico-ia')
def shell(nome,titulo,corpo,descricao):
    nav=[('index.html','Início'),('oficina.html','Oficina'),('guia-pratico.html','Guia prático'),('exercicios-praticos.html','Laboratório'),('referencias.html','Referências e fontes')]
    menu=''.join(f'<a href="{u}"'+(' aria-current="page"' if u==nome else '')+'>'+t+'</a>' for u,t in nav)
    header='<a class="pular-conteudo" href="#conteudo-principal">Ir para o conteúdo</a><header><div class="identidade-cabecalho"><img src="assets/imagens/logo.png" alt="Federação Espírita do Amapá — FEAP" width="145" height="90"><div><strong>3ª Jornada Pedagógica • AIJ/AP</strong><br>Oficina de Inteligência Artificial para Evangelizadores</div></div><nav class="site-links" aria-label="Navegação principal">'+menu+'<a href="index.html#materiais">Materiais</a><a href="guia-pratico.html#ferramentas">Ferramentas</a></nav></header>'
    footer='<footer>FEAP • Oficina de IA aplicada à Evangelização Espírita 2027<p>'+E(refs.CREDITO)+'</p><p>'+E(refs.CESSAO)+'</p><a href="referencias.html">Referências e fontes</a> · <a href="README.md">Informações do projeto</a></footer><div id="status" role="status" aria-live="polite" aria-atomic="true"></div><div id="dica-plataforma" role="tooltip" hidden></div>'
    imagens=''
    if 'data-copy-image=' in corpo:
        dados={n:base64.b64encode((ROOT/'assets/imagens'/f'{n}.png').read_bytes()).decode('ascii') for n in ['inicio','fim']}
        imagens='<script type="application/json" id="imagens-copiaveis">'+json.dumps(dados)+'</script>'
    if 'data-copy-pdf=' in corpo:
        pdfs={k:{'nome':d['nome'],'tipo':d['tipo'],'base64':base64.b64encode((ROOT/d['caminho']).read_bytes()).decode('ascii')} for k,d in DOCUMENTOS.items() if f'data-copy-pdf="{k}"' in corpo}
        imagens+='<script type="application/json" id="pdfs-copiaveis">'+json.dumps(pdfs)+'</script>'
    return '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="'+E(descricao)+'"><title>'+E(titulo)+' • FEAP</title><link rel="stylesheet" href="assets/css/estilos.css"><script defer src="assets/js/interatividade.js"></script></head><body data-pagina="'+nome+'">'+header+'<main id="conteudo-principal" tabindex="-1"><noscript><p class="atencao">O conteúdo continua disponível sem JavaScript. Para copiar, selecione o texto manualmente; para imagens, use Salvar PNG. Filtros, formulários dinâmicos e progresso precisam de JavaScript; use os prompts prontos e a impressão do navegador.</p></noscript>'+corpo+'</main>'+footer+imagens+'</body></html>\n'
def fontes():
    # Mantém os endereços antigos com #referencias sem repetir a bibliografia.
    return '<p class="consulta-fontes" id="referencias"><a href="referencias.html">Consultar referências e fontes</a></p>'

def pagina_referencias():
    def bibliografia(itens):
        return '<ul class="lista-fontes">'+''.join('<li><strong>'+E(f['titulo'])+'</strong><p>'+E(f['local'])+' '+E(f['nota'])+'</p>'+('<a href="'+E(f['url'])+'" target="_blank" rel="noopener noreferrer">Consultar modelo pedagógico <span class="sr-only">(abre em nova aba)</span>↗</a>' if f['url'].endswith('.pdf') else externo('Consultar a fonte',f['url']))+'</li>' for f in itens)+'</ul>'
    historico='<ul class="lista-fontes">'+''.join('<li>'+externo(f['titulo'],f['url'])+'</li>' for f in refs.HISTORICO)+'</ul>'
    ferramentas_lista='<ul class="lista-fontes">'+''.join('<li><strong>'+E(f['nome'])+'</strong> — '+externo('Acesso oficial',f['url'])+' · '+externo('Documentação e condições atuais',f['fonte'])+'</li>' for f in refs.FERRAMENTAS)+'</ul>'
    body='<h1>Referências e fontes</h1><p class="lede">Consulte as obras e os documentos que fundamentam as atividades da oficina.</p><nav class="indice" aria-label="Seções das referências"><a href="#doutrinarias">Obras doutrinárias</a><a href="#pedagogicas">Referência pedagógica</a><a href="#inteligencia-artificial">IA e ferramentas</a><a href="#uso-responsavel">Uso responsável</a></nav>'
    body+='<section class="panel" id="doutrinarias"><h2>Obras doutrinárias</h2>'+bibliografia(refs.DOUTRINARIAS)+p('A paginação pode variar entre edições. Confira tradução, capítulo e questão na obra que estiver utilizando.')+'<p><a href="materiais/referencias/questao-886.html">PDF de apoio para o estudo da questão 886</a></p></section>'
    body+='<section class="panel" id="pedagogicas"><h2>Referência pedagógica</h2>'+bibliografia(refs.PEDAGOGICAS)+p('O planejamento sobre caridade apresentado no guia é uma sugestão autoral de aplicação dessa estrutura, não uma transcrição do modelo.')+'</section>'
    body+='<section class="panel" id="inteligencia-artificial"><h2>Inteligência Artificial e ferramentas</h2>'+p('Fontes consultadas em '+c.DATA_REVISAO+'. As condições dos serviços podem mudar; confira a documentação antes da atividade.')+detalhe('Histórico e conceitos de IA',historico)+detalhe('Acessos oficiais e documentação das ferramentas',ferramentas_lista)+'</section>'
    body+='<section class="panel" id="uso-responsavel"><h2>Uso responsável das fontes</h2>'+p(refs.ORIENTACAO)+p(refs.TERCEIROS)+'</section><div class="toolbar"><button type="button" data-print>Imprimir referências</button></div>'
    return shell('referencias.html','Referências e fontes',body,'Obras doutrinárias, modelo pedagógico e fontes de IA para conferência e estudo na oficina FEAP.')

def quadro():
    rows=''.join('<tr><th scope="row">'+externo(f['nome'],f['url'])+'</th><td>'+E(f['uso'])+'<br><strong>Exemplo:</strong> '+E(f['exemplo'])+'</td><td>'+E(f['limite'])+'</td><td>'+E(f['alternativa'])+'<br>'+externo('Fonte oficial',f['fonte'])+'</td></tr>' for f in c.FERRAMENTAS)
    return '<section id="ferramentas" class="panel"><h2>Conheça e compare as seis ferramentas</h2>'+p('Consulta das fontes oficiais: '+c.DATA_REVISAO+'. A disponibilidade muda por data, conta e região. O quadro é um ponto de partida; não garante acesso gratuito a todo recurso. Clique no logotipo para abrir a ferramenta. Passe o mouse ou use a tecla Tab para uma descrição breve.')+'<div class="tabela-rolagem" tabindex="0" role="region" aria-label="Comparativo de ferramentas; role horizontalmente se necessário"><table><caption>Ferramentas, aplicações, limites e alternativas</caption><thead><tr><th scope="col">Ferramenta</th><th scope="col">Características e aplicação</th><th scope="col">Conta gratuita e cuidados</th><th scope="col">Alternativa e fonte</th></tr></thead><tbody>'+rows+'</tbody></table></div>'+detalhe('Primeiro acesso e dificuldades frequentes',lista(['Abra o endereço oficial; use sua própria conta ou, se desejar, cadastre-se antecipadamente na opção gratuita. Não é preciso criar seis contas durante a oficina.','No celular, use navegador ou aplicativo oficial. Nova conversa inicia outro contexto; o campo de mensagem recebe o prompt; o anexo pode estar no botão + ou clipe, quando disponível.','Não informe cartão para esta oficina. Se a tela oferecer assinatura, procure a opção gratuita ou outra ferramenta já acessível.','Limite atingido: guarde o prompt e faça revisão manual, use alternativa ou acompanhe em dupla sem compartilhar credenciais.','Referência ausente: a IA deve pedir o arquivo ou trecho, não inventar o que ele contém.','A ferramenta não entrega arquivo: peça conteúdo ou roteiro e monte no editor. Texto que descreve um PDF não é PDF exportado.']))+'</section>'
def checklist(id='etica'):
    return '<fieldset class="checklist" data-checklist><legend>Checklist de revisão humana</legend>'+''.join(f'<label><input type="checkbox" id="{id}-{i}"> {E(t)}</label>' for i,t in enumerate(c.CHECKLIST))+'<p data-check-status role="status">0 de 8 itens conferidos. Marque somente o que verificou.</p></fieldset>'
def formulario():
    labels={'tema':'Tema','subtema':'Subtema','publico':'Público / faixa etária','numero':'Quantidade de participantes','contexto':'Características do grupo e conhecimentos prévios','tempo':'Duração do encontro (minutos)','objetivo':'Objetivo de aprendizagem','fonte':'Fundamentação doutrinária a conferir','recursos':'Recursos e alternativas de participação'}
    fields=''
    for k,label in labels.items():
        if k=='publico':
            options=''.join('<option value="'+E(f)+'"'+(' selected' if f==il.FAIXAS['Infância'][4] else '')+'>'+E(f)+'</option>' for f in il.FAIXAS['Infância'])
            fields+='<label for="f-publico">Público<select id="f-publico" name="publico"><option>Infância</option><option>Juventude</option><option>Pais</option></select></label><label for="f-faixa">Faixa etária<select id="f-faixa" name="faixa">'+options+'</select></label>'
            continue
        extra=' type="number" min="1" max="'+('240' if k=='tempo' else '200')+'"' if k in ['tempo','numero'] else ' type="text" maxlength="700"'
        fields+=f'<label for="f-{k}">{label}<input id="f-{k}" name="{k}" value="{E(c.PADRAO_PLANO[k])}" required{extra}></label>'
    return '<section class="formulario" aria-labelledby="planejar-titulo"><h3 id="planejar-titulo">Personalize seu planejamento</h3>'+p('Os campos montam um prompt no seu navegador. Nada é enviado a uma IA por este formulário. Informe apenas dados gerais, sem identificação de participantes.')+'<form id="planejamento"><div class="form-grid">'+fields+'</div><button type="submit">Atualizar prompt</button><p id="form-aviso" role="status"></p></form>'+prompt('personalizado',c.PLANO_PROMPT.format(**{**c.PADRAO_PLANO,'publico':'Infância — '+il.FAIXAS['Infância'][4]}),'Prompt personalizado de planejamento')+'<script type="application/json" id="plano-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False)+'</script><script type="application/json" id="plano-template">'+json.dumps(c.PLANO_PROMPT,ensure_ascii=False).replace('<','\\u003c')+'</script></section>'
def construtor_projeto():
    grupos=''
    for i,g in enumerate(c.PROJETO_CONFIG['grupos']):
        fields=''
        for f in g['campos']:
            nome=f['nome'];id='projeto-'+nome
            attrs=f' id="{id}" name="{nome}"'+(' required' if f.get('obrigatorio') else '')
            if f['tipo']=='select':
                opcoes=''.join(f'<option value="{E(v)}"'+(' selected' if v==f['valor'] else '')+'>'+E(f.get('rotulos',f['opcoes'])[j])+'</option>' for j,v in enumerate(f['opcoes']))
                controle=f'<select{attrs}>{opcoes}</select>'
            elif f['tipo']=='textarea':controle=f'<textarea{attrs} rows="3" maxlength="1800">{E(f["valor"])}</textarea>'
            else:
                limites=f' min="{f["min"]}" max="{f["max"]}" step="1"' if f['tipo']=='number' else ' maxlength="400"'
                controle=f'<input{attrs} type="{f["tipo"]}" value="{E(f["valor"])}"{limites}>'
            fields+=f'<div class="campo-projeto'+(' campo-amplo' if f['tipo']=='textarea' else '')+f'"><label for="{id}">{E(f["rotulo"])}'+(' <span class="obrigatorio">(obrigatório)</span>' if f.get('obrigatorio') else '')+'</label>'+controle+'</div>'
        if i==2:
            fields+='<fieldset class="extras-projeto campo-amplo"><legend>Complementos opcionais</legend>'+''.join(f'<label><input type="checkbox" data-projeto-extra="{E(e["id"])}" value="{E(e["texto"])}"> {E(e["rotulo"])}</label>' for e in c.PROJETO_CONFIG['extras'])+'</fieldset>'
        grupos+='<details class="grupo-projeto"'+(' open' if i==0 else '')+'><summary>'+E(g['titulo'])+'</summary><div class="campos-projeto">'+fields+'</div></details>'
    config=dict(c.PROJETO_CONFIG,template=c.PROJETO_TEMPLATE)
    comando=prompt('projeto-prompt',c.PROJETO['prompt'],'Prompt de planejamento por mediação dialógica').replace('<pre class="prompt"','<pre class="prompt" tabindex="0" aria-label="Prévia completa do prompt personalizado"')
    intro='<section class="personalizar-projeto" aria-labelledby="personalizar-projeto-titulo"><h3 id="personalizar-projeto-titulo">Monte seu encontro com suas escolhas</h3>'+p('Altere os dados e selecione os recursos. O prompt é reescrito automaticamente; os valores iniciais são um exemplo editável. Use somente informações gerais, sem nomes ou relatos identificáveis. As escolhas ficam apenas nesta página e não são guardadas nem enviadas a servidores.')
    intro+='<p><a href="#projeto-prompt">Ir à prévia do prompt</a> · <a href="materiais/referencias/modelo.pdf">Consultar o modelo pedagógico original (PDF)</a></p>'
    formulario='<form id="projeto-formulario" aria-label="Escolhas do projeto integrador">'+grupos+'<p class="ajuda-projeto">Marque nos checklists abaixo apenas o que realmente conferiu. Essas marcações também atualizam o registro de revisão no prompt.</p></form>'
    previa='<div class="previa-projeto"><h3>Seu prompt personalizado</h3><p id="projeto-aviso" role="status">Exemplo pronto para personalizar.</p><p id="projeto-resumo"></p>'+comando+'</div>'
    uso=detalhe('Como levar o planejamento à IA e obter o PDF',lista(['Revise suas escolhas e copie o prompt atualizado.','Abra uma ferramenta de IA com sua conta. Se escolheu anexar o modelo, envie o PDF original à conversa antes do comando; o link deste guia não anexa o arquivo automaticamente.','Cole o prompt. Confira os seis momentos, os tempos, as referências e os recursos apresentados; peça os ajustes necessários.','Solicite a versão final em PDF depois da revisão. Se a ferramenta não gerar arquivo, peça o HTML completo, salve como arquivo .html, abra no navegador e use Imprimir → Salvar como PDF, em A4. Confira todas as páginas.'],True)+ferramentas(['ChatGPT','Gemini','Claude']))
    dados='<script type="application/json" id="projeto-config">'+json.dumps(config,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    return intro+'<div class="construtor-projeto">'+formulario+previa+'</div>'+uso+dados+'</section>'
def construtor():
    parts=[('Papel','Atue como assistente pedagógico da Evangelização Espírita.'),('Contexto e público','Grupo de 12 crianças de 7 a 9 anos, com experiências variadas.'),('Objetivo','Reconhecer atitudes de auxílio respeitoso no cotidiano.'),('Fundamentação','Considere O Livro dos Espíritos, questão 886, somente após conferência no original.'),('Tarefa','Proponha uma atividade dialógica sobre caridade.'),('Condições','Duração: 15 minutos; materiais: papel e lápis; alternativa oral.'),('Formato','Entregue objetivo, materiais, passos, perguntas abertas e critério de revisão.'),('Restrições','Use português do Brasil. Não invente citações nem solicite relatos pessoais.')]
    return '<section aria-labelledby="construir-titulo"><h3 id="construir-titulo">Construa seu prompt</h3>'+p('Marque os componentes para comparar o que cada informação acrescenta. Antes de executar, revise o comando montado.')+'<fieldset><legend>Componentes do comando</legend>'+''.join(f'<label class="check"><input type="checkbox" class="parte" data-texto="{E(t)}" checked> {E(n)}</label>' for n,t in parts)+'</fieldset>'+prompt('composto','\n'.join(t for n,t in parts),'Prompt construído')+'</section>'
def visual():
    quadros=[('inicio','Antes: livros no chão.','Quadro esquemático inicial: duas crianças fictícias no pátio e três livros no chão.'),('fim','Depois: livros recolhidos.','Quadro esquemático final: os mesmos personagens no pátio; Lucas segura os três livros.')]
    copiar='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/></svg>'
    salvar='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-4"/></svg>'
    corpo=''
    for nome,legenda,alt in quadros:
        corpo+=f'<div class="quadro-comparacao"><img src="assets/imagens/{nome}.svg" width="800" height="450" alt="{E(alt)}"><p>{E(legenda)}</p><div class="acoes-imagem"><button class="acao-imagem copiar-imagem" type="button" data-copy-image="{nome}" aria-label="Copiar imagem — {E(legenda)}" title="Copiar imagem para a área de transferência." data-dica="Copiar imagem para a área de transferência.">{copiar}<span class="sr-only">Copiar imagem</span></button><a class="acao-imagem salvar-imagem" href="assets/imagens/{nome}.png" download="{nome}.png" aria-label="Salvar PNG — {E(legenda)}" title="Baixar a imagem em formato PNG." data-dica="Baixar a imagem em formato PNG.">{salvar}<span class="sr-only">Salvar PNG</span></a></div><p class="imagem-status" data-image-status role="status" aria-live="polite" aria-atomic="true"></p></div>'
    return '<figure class="comparacao">'+corpo+'<figcaption>Exemplos vetoriais existentes: comparação esquemática de estado, sem atribuição a uma geração ou edição de IA. A cópia usa a versão PNG da imagem; se o navegador bloquear, use o ícone de download (Salvar PNG) e anexe o arquivo.</figcaption></figure>'
def midia():
    rows=''.join('<tr><th scope="row">'+externo(f['nome'],f['url'])+'</th><td>'+E(f['uso'])+'</td><td>'+E(f['limite'])+'</td><td>'+p(f['alternativa'])+externo('Condições oficiais',f['fonte'])+'</td></tr>' for f in c.MULTIMIDIA)
    quadro='<p class="consulta-multimidia">Condições registradas na revisão de '+E(c.DATA_REVISAO)+'. Confira o acesso na sua conta; recursos e limites podem mudar.</p><p class="ajuda-tabela-multimidia">No celular, deslize o quadro lateralmente para consultar todas as colunas.</p><div class="tabela-rolagem" tabindex="0" role="region" aria-label="Comparativo de ferramentas multimídia; role horizontalmente se necessário"><table class="tabela-multimidia"><caption>Ferramentas multimídia: aplicações, limites e alternativas</caption><thead><tr><th scope="col">Ferramenta</th><th scope="col">Características e aplicação</th><th scope="col">Conta gratuita e cuidados</th><th scope="col">Alternativa e fonte</th></tr></thead><tbody>'+rows+'</tbody></table></div>'
    return '<section><h3>Seção A — Produção multimídia</h3>'+p('Roteiros, narrações, histórias narradas, músicas, cenas, vídeos e animações começam por texto e storyboard revisados. Usar imagem como referência não garante continuidade perfeita. Não prometa geração gratuita de vídeo em ChatGPT, Gemini, Grok ou Flow.')+quadro+visual()+'<video controls preload="metadata" playsinline aria-label="Demonstração esquemática sem áudio" poster="assets/imagens/inicio.png"><source src="assets/video/demonstracao.mp4" type="video/mp4"><a href="assets/video/demonstracao.mp4">Baixar vídeo esquemático</a></video>'+p('Vídeo local: demonstração esquemática, sem áudio. Descrição textual equivalente: livros estão no chão; Ana oferece ajuda e os livros passam a ser segurados por Lucas. Não é demonstração de geração audiovisual completa.')+'</section><section><h3>Seção B — Materiais pedagógicos para impressão</h3>'+lista(['A4 mede 210 x 297 mm. Comece com margens de 15 mm; confira a área imprimível da impressora.','Imagens raster devem ter resolução suficiente no tamanho final; 300 ppp é uma referência comum para impressão de perto. Para contornos e linhas, prefira vetores.','Cartazes, fichas, folhas de atividades, cards, papéis de carta, histórias ilustradas, associação e colorir devem ter texto editável, contraste e espaço real de resposta.','Use fonte legível para o público e teste no tamanho real. Não coloque enunciados ou logotipo nas bordas de corte.','Revise textos fora da imagem gerada. Use apenas imagens e fontes com autorização e confira a licença dos elementos do editor.','Exporte PDF ou use Imprimir → Salvar como PDF, selecione A4 e revise todas as páginas. Faça prova a 100%, inclusive em escala de cinza. Não confunda roteiro de impressão com arquivo exportado.'])+'</section>'
def ilustracao_personalizada():
    def escolha(nome, titulo, opcoes):
        options=''.join('<option value="'+E(v)+'">'+E(v)+'</option>' for v in opcoes)
        return '<label for="ilustracao-'+nome+'">'+E(titulo)+'<select id="ilustracao-'+nome+'" name="'+nome+'">'+options+'<option value="outra">Outra</option></select></label><label id="ilustracao-'+nome+'-outra-campo" for="ilustracao-'+nome+'-outra" hidden>Escreva '+E(titulo.lower())+'<input id="ilustracao-'+nome+'-outra" name="'+nome+'_outra" type="text" maxlength="200"></label>'
    def campo(nome,titulo,valor=''):
        return '<label for="ilustracao-'+nome+'">'+E(titulo)+'<input id="ilustracao-'+nome+'" name="'+nome+'" type="text" value="'+E(valor)+'" maxlength="200"></label>'
    campos=escolha('estilo','Estilo visual',il.ESTILOS)+escolha('tema','Tema',il.TEMAS)+campo('subtema','Subtema (opcional)')+escolha('situacao','Situação',il.SITUACOES)
    faixas=''.join('<option value="'+E(f)+'">'+E(f)+'</option>' for f in il.FAIXAS['Infância'])
    campos+='<label for="ilustracao-publico">Público<select id="ilustracao-publico" name="publico"><option>Infância</option><option>Juventude</option><option>Pais</option></select></label><label for="ilustracao-faixa">Faixa etária<select id="ilustracao-faixa" name="faixa">'+faixas+'</select></label>'
    campos+='<script type="application/json" id="ilustracao-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False).replace('<','\u003c')+'</script>'
    campos+=campo('cenario','Cenário (opcional)')+campo('personagens','Personagens ou elementos (opcional)')+campo('finalidade','Finalidade pedagógica (opcional)')
    campos+='<label for="ilustracao-formato">Formato da imagem<select id="ilustracao-formato" name="formato"><option>Horizontal 16:9</option><option>Quadrado 1:1</option><option>Vertical 4:5</option><option>Vertical A4</option></select></label>'
    acoes='<div class="acoes-prompt"><button type="button" data-copy="m6-ilustracao" aria-label="Copiar prompt personalizado de ilustração">Copiar prompt</button>'+''.join(externo(n,LINKS[n],compacto=True) for n in ['Gemini','ChatGPT','Grok'])+'</div>'
    return '<p class="tag">Imagens</p><h3>Gerar uma ilustração</h3>'+p('Finalidade: criar uma ilustração que apoie o diálogo e a compreensão do tema, de acordo com o público e o objetivo do encontro.')+p('Ferramenta principal: Gemini. Alternativas: ChatGPT ou Grok, quando a geração de imagens estiver disponível, ou uma ilustração feita manualmente.')+lista(['Escolha o público, a faixa etária, o tema, a situação e o estilo. Acrescente os detalhes que ajudem a representar sua proposta.','Revise o prompt atualizado, copie-o e cole-o na ferramenta de sua escolha para gerar a imagem.','Observe a imagem e peça ajustes específicos, preservando os elementos que já estiverem adequados.'],True)+'<section class="formulario" aria-labelledby="ilustracao-titulo"><h4 id="ilustracao-titulo">Personalize sua ilustração</h4>'+p('As escolhas atualizam o prompt neste navegador. Nada é enviado à IA pelo formulário; não informe dados pessoais.')+'<noscript><p>Para personalizar automaticamente, ative o JavaScript. Você pode copiar e editar o prompt inicial abaixo.</p></noscript><form id="ilustracao-form"><div class="form-grid">'+campos+'</div></form><div class="comando"><h4>Prompt personalizado — Gerar uma ilustração</h4><pre class="prompt" id="m6-ilustracao">'+E(il.PROMPT_INICIAL)+'</pre>'+acoes+'</div></section><aside class="exemplo"><strong>Exemplo editorial / resultado de referência</strong>'+p('Sugestão de cena: em um jardim, uma criança pergunta a outra se deseja ajuda para recolher materiais. A imagem pode iniciar uma conversa sobre respeito e cuidado.')+'</aside>'+p('Revisão: A imagem está de acordo com as escolhas e ajuda a desenvolver o tema? Confira se personagens, expressões e detalhes são respeitosos e adequados ao público. Se necessário, peça correções.')

def recurso_html(r,prefix='r'):
    if prefix=='m5':
        from atividades_modulo5 import ATIVIDADES
        if r['id'] in ATIVIDADES:return ATIVIDADES[r['id']]
    if r['id']=='carta' and prefix=='m5':
        from papel_carta import HTML
        return HTML
    if r['id']=='imagem' and prefix=='m6':return ilustracao_personalizada()
    ferramenta_atalho={'editar':'Gemini','pesquisa':'Perplexity','estudo':'NotebookLM'}.get(r['id'])
    orientacoes=p('Personalize: '+r['campos']+'.')+p('Revisão: '+r['revisao'])
    if r['id'] in ('editar','pesquisa','estudo'):
        orientacoes=''.join('<p class="orientacao-recurso '+classe+'"><strong>'+rotulo+':</strong> '+E(texto)+'</p>' for rotulo,texto,classe in [('Personalize',r['campos']+'.','personalize-recurso'),('Revisão',r['revisao'],'revisao-recurso')])
    body='<p class="tag">'+E(r['categoria'])+'</p><h3>'+E(r['titulo'])+'</h3>'+p('Finalidade: '+r['exemplo'])+p('Ferramenta principal: '+r['ferramenta']+'. Alternativas: '+r['alternativas']+'.')+lista(r['passos'],True)+prompt(prefix+'-'+r['id'],r['prompt'],r['titulo'],ferramenta=ferramenta_atalho,arquivo='questao886' if r['id']=='estudo' else None)+'<aside class="exemplo"><strong>Exemplo editorial / resultado de referência</strong>'+p(r['exemplo'])+'</aside>'+orientacoes
    return body
def modulo(m,guia=False):
    n=m['n']; base=('g' if guia else 'm')+str(n)
    body=f'<p class="tag">Módulo {n:02} • {m["tempo"]} min presenciais</p><h2 tabindex="-1">{E(m["titulo"])}</h2><p class="objetivo"><strong>Objetivo:</strong> {E(m["objetivo"])}</p>'
    if n==1:body+=historico_ia(base)
    body+=f'<div class="conceito"><h3>Conhecimentos essenciais</h3>{p(m["conceito"])}</div><h3>Ferramentas recomendadas</h3>'+ferramentas(m['ferramentas'])
    if n==1 and not guia:body+='<p class="comparar-ferramentas"><a class="btn" href="guia-pratico.html#ferramentas">Comparar as seis ferramentas</a></p>'
    if n==1:body+=catalogos(base+'-catalogos')
    body+=detalhe('Demonstração do facilitador',p(m['demo']),'demonstracao')
    body+='<section class="pratica"><h3>Atividade prática presencial</h3>'+lista(m['pratica'],True)+'</section>'
    body+=prompt(base+'-principal',m['prompt'],'Prompt principal — '+m['titulo'],ferramenta='Gemini' if n==6 and not guia else None)
    if n==1 and guia:body+=quadro()
    if n==2:
        body+=construtor()+detalhe('Quatro exemplos para comparar',prompt(base+'-generico','Crie uma atividade sobre caridade. Use português do Brasil.','Genérico')+prompt(base+'-contexto','Proponha atividade sobre caridade para 12 crianças de 7 a 9 anos em 15 minutos, com papel e lápis. Use português do Brasil.','Contextualizado')+prompt(base+'-estruturado',m['prompt'],'Estruturado')+prompt(base+'-refinado','Vou colar uma atividade sobre caridade de 15 minutos para 7 a 9 anos. Se ela não estiver presente, peça o texto. Preserve o objetivo e a duração e substitua a atividade escrita por expressão oral ou desenho. Explique a mudança e não acrescente citações. Use português do Brasil.','Refinado e autossuficiente'))
    if n==3:body+=referencias_estudo(base)
    if n==4:
        body+='<p><a class="btn acao-modelo" href="materiais/referencias/modelo.pdf">Abrir o modelo pedagógico original (PDF)</a></p>'+formulario()+detalhe('Exemplo completo: encontro de 60 minutos sobre caridade',p('Sugestão autoral do guia, distinta do modelo de Afetividade na Família. Público: 12 crianças de 7 a 9 anos. Objetivo: reconhecer uma atitude de caridade e explicar como praticá-la. Fonte: questão 886, conferida no original. Recursos: cartões, papel, lápis e cartolina.')+''.join('<h4>'+E(t)+'</h4>'+p(s) for t,s in c.EXEMPLO_PLANO))+detalhe('Revisão pedagógica, avaliação e replanejamento',lista(['As perguntas acolhem diferentes experiências e respeitam o direito de não relatar situações pessoais?','Há diálogo antes da confecção? A sistematização organiza contribuições e relaciona a fonte?','A síntese expressa e aplica o que foi construído? Os seis momentos cabem no tempo?','Observe se participantes identificam uma ação e explicam sua escolha; ofereça oralidade, apontamento ou desenho.','Registre dados agregados ou fictícios para replanejar. Não diagnostique nem classifique evolução espiritual.'])+checklist(base+'-doutrina'))
    if n==6 and guia:body+=visual()
    if n==7:body+=midia()
    if n==8:body+=detalhe('Estudo de caso fictício e comentário',p('Um evangelizador envia fotos e relatos identificáveis de crianças, pede imitação da voz de uma pessoa real, aceita uma citação sem localizar a obra e publica uma imagem com estereótipos. Quais riscos aparecem? O que precisa corrigir?')+p(m['exemplo']))+checklist(base+'-etica')
    exemplo=p(m['exemplo'])
    if n==2:
        for termo in ['Genérico','Contextualizado','Estruturado','Refinado']:
            exemplo=exemplo.replace(termo+':','<strong class="tipo-prompt">'+termo+'</strong>:',1)
    revisao=p(m['revisao'])
    if n in (2,3):revisao='<p class="orientacao-recurso revisao-recurso"><strong>'+E(m['revisao'])+'</strong></p>'
    exemplo_revisao=detalhe('Exemplo e critérios de revisão','<aside class="exemplo">'+exemplo+'</aside>'+revisao)
    complementares=''
    if m['recursos'] and (guia or n!=2):
        recursos=[r for r in c.RECURSOS if r['id'] in m['recursos'] and (guia or n!=6 or r['id']!='editar') and (guia or n!=5 or r['id']!='carta-juvenil')]
        tutoriais=''.join(detalhe('Papel de carta A4' if base=='m5' and r['id']=='carta' else r['titulo'],recurso_html(r,base)) for r in recursos)
        if n==2:tutoriais=visual()+tutoriais
        complementares=detalhe('Tutoriais e prompts complementares por finalidade',tutoriais)
    if n==6 and not guia:
        editar=next(r for r in c.RECURSOS if r['id']=='editar')
        atividade=detalhe('Tutoriais e prompts complementares por finalidade',visual()+detalhe(editar['titulo'],recurso_html(editar,base))+tutoriais)
        body+=atividade
    else:
        body+=exemplo_revisao+complementares
    body+='<aside class="atencao"><strong>Se houver limitação técnica</strong>'+p(m['alternativa'])+'</aside><p class="orientacao-recurso sintese-aprendizado"><strong>Síntese:</strong> '+E(m['sintese'])+'</p>'+detalhe('Orientação exclusiva ao facilitador — distribuição do tempo',p(m['facilitador']),'facilitador')
    return f'<div class="modulo-grupo'+(' etapa' if not guia else '')+f'" id="{"guia" if guia else "modulo"}-{n}"'+(' data-etapa' if not guia else '')+'><section class="panel'+(' tutorial' if guia else '')+'">'+body+'</section>'+continuar_trilha(n,base)+'</div>'
def cronograma():
    rows='';elapsed=0
    for m in c.MODULOS:
        if m['n']==5:
            rows+=f'<tr><th scope="row">Intervalo</th><td>{elapsed}–{elapsed+15} min</td><td>15 min</td></tr>';elapsed+=15
        rows+=f'<tr><th scope="row"><a href="#modulo-{m["n"]}">{m["n"]:02} — {E(m["titulo"])}</a></th><td>{elapsed}–{elapsed+m["tempo"]} min</td><td>{m["tempo"]} min</td></tr>';elapsed+=m['tempo']
    return detalhe('Cronograma presencial — 180 minutos','<div class="tabela-rolagem"><table><caption>165 minutos de módulos e 15 de intervalo; laboratório extraclasse</caption><thead><tr><th scope="col">Etapa</th><th scope="col">Tempo decorrido</th><th scope="col">Duração</th></tr></thead><tbody>'+rows+'</tbody></table></div>')
def navegacao_laboratorio(destino,identificacao,titulo,descricao,icone,ritmo_id,variante=''):
    seta='<svg class="laboratorio-acesso__seta" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 12h16M14 6l6 6-6 6"/></svg>'
    relogio='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
    return '<a class="laboratorio-acesso'+(' laboratorio-acesso--'+E(variante) if variante else '')+'" href="'+E(destino)+'" aria-describedby="'+E(ritmo_id)+'"><span class="laboratorio-acesso__icone">'+icone+'</span><span class="laboratorio-acesso__texto"><span class="laboratorio-acesso__identificacao">'+E(identificacao)+'</span><strong class="laboratorio-acesso__titulo">'+E(titulo)+'</strong><span class="laboratorio-acesso__descricao">'+E(descricao)+'</span></span>'+seta+'</a><p class="laboratorio-ritmo" id="'+E(ritmo_id)+'">'+relogio+'<span>Atividades para realizar no seu próprio ritmo</span></p>'

def continuar_trilha(n,base):
    dados=ACESSOS_TRILHAS[n-1]
    icone='<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+dados['icone']+'</svg>'
    titulo=f'Trilha {n:02} — '+c.TRILHAS[n-1]
    return '<section class="panel continuidade continuidade-trilha" aria-labelledby="'+base+'-continuar"><h2 id="'+base+'-continuar">Continue em casa</h2>'+p('Reforce o aprendizado deste módulo com atividades práticas que poderão ser realizadas após a oficina.')+navegacao_laboratorio(f'exercicios-praticos.html#trilha-{n}','LABORATÓRIO DE PRÁTICAS · EXTRACLASSE',titulo,dados['descricao'],icone,base+'-trilha-ritmo','trilha')+'</section>'

def continuar_aprendendo():
    livro='<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 5c-3-2-6-2-10-1v15c4-1 7-1 10 1 3-2 6-2 10-1V4c-4-1-7-1-10 1Z"/><path d="M12 5v15M5 8h3M5 12h3M16 8h3M16 12h3"/></svg>'
    return '<section class="panel continuidade"><h2>Continue aprendendo</h2>'+p('Coloque em prática os conhecimentos adquiridos durante a oficina e explore novas possibilidades da Inteligência Artificial na evangelização.')+navegacao_laboratorio('exercicios-praticos.html','MÓDULO 09 · EXTRACLASSE','Laboratório de Práticas','Experimente, pratique e desenvolva novas habilidades.',livro,'laboratorio-ritmo')+'</section>'

def oficina():
    nav='';sections=''
    for m in c.MODULOS:
        if m['n']==5:
            nav+='<a href="#intervalo">Intervalo • 15 min</a>'
            sections+='<section class="panel etapa" id="intervalo" data-etapa><p class="tag">Pausa • 15 min</p><h2 tabindex="-1">Intervalo</h2>'+p('Descanse por 15 minutos. Salve seu planejamento no local escolhido e organize o retorno. Ao voltar, o roteiro revisado orientará a criação de um recurso pedagógico.')+'</section>'
        nav+=f'<a href="#modulo-{m["n"]}">{m["n"]:02}. {E(m["titulo"])} • {m["tempo"]} min</a>'
        sections+=modulo(m)
    body='<h1>Oficina interativa</h1><p class="lede">Três horas para conhecer, pesquisar, planejar e criar com responsabilidade.</p>'+cronograma()+'<div class="toolbar"><button type="button" data-fullscreen>Modo de apresentação</button><button type="button" id="orientacoes" aria-pressed="false">Mostrar orientações do facilitador</button><button type="button" data-print>Imprimir conteúdo</button></div><nav class="etapas-nav" aria-label="Etapas da oficina">'+nav+'</nav><div class="progresso-oficina"><label for="prog">Percurso presencial <span id="pos">1 / 9</span></label><progress id="prog" max="9" value="1"></progress></div>'+sections+'<nav class="toolbar" aria-label="Anterior e próxima etapa"><a class="btn" id="anterior" href="#modulo-1">Anterior</a><a class="btn" id="proxima" href="#modulo-2">Próxima</a></nav>'+continuar_aprendendo()+fontes()
    return shell('oficina.html','Oficina interativa',body,'Roteiro presencial de 180 minutos com oito módulos e intervalo de 15 minutos.')
def galeria():
    card='<div class="card-exemplo"><strong>Antes de ajudar</strong><p>Pergunte como a pessoa gostaria de receber ajuda.</p><p>O que você pode ouvir antes de agir?</p><small>Mensagem autoral • exemplo educativo</small></div>'
    carta='<div class="carta-exemplo"><h3>Uma palavra de cuidado</h3><p>Olá,</p><div class="pauta" aria-label="Área pautada para escrita"></div><p>Com carinho,</p><img src="assets/imagens/logo.png" alt="Logo FEAP original preservado" width="80"></div>'
    quadrinhos='<div class="quadrinhos">'+''.join('<figure><img src="assets/imagens/'+img+'" alt="'+alt+'"><figcaption>'+E(cap)+'</figcaption></figure>' for img,alt,cap in [('inicio.svg','Livros no chão','1. Lucas percebe os livros caídos.'),('inicio.svg','Ana ao lado de Lucas','2. Ana pergunta: quer ajuda?'),('fim.svg','Lucas com os livros','3. Recolhem os livros juntos.'),('fim.svg','Personagens lado a lado','4. Lucas agradece; o grupo conversa sobre outras escolhas.')])+'</div>'
    return '<section id="galeria" class="panel"><h2>Galeria de exemplos</h2>'+p('Os textos abaixo são exemplos editoriais autorais. Os quadros e o vídeo locais são esquemáticos. Não há capturas simuladas de ferramentas nem afirmação de que um roteiro seja um arquivo de mídia pronto.')+detalhe('Card e papel de carta — modelos visuais de montagem',card+carta+p('O papel é uma prévia responsiva: configure o documento final em A4 no editor, confira margens, pauta e espaço de escrita; teste a impressão a 100%.'))+detalhe('Quadrinhos e infográfico — demonstração esquemática',quadrinhos+'<div class="steps"><div>1. Perguntar com contexto</div><div>2. Conferir na fonte</div><div>3. Adaptar ao grupo</div><div>4. Revisar antes de usar</div></div>')+''.join(detalhe(r['titulo']+' — exemplo e procedimento',recurso_html(r,'gal')) for r in c.RECURSOS)+'<p><a href="oficina.html#modulo-4">Exemplo completo de planejamento e formulário</a></p></section>'
def guia():
    indice='<nav class="indice" aria-label="Índice do guia">'+''.join(f'<a href="#guia-{m["n"]}">{m["n"]:02}. {E(m["titulo"])}</a>' for m in c.MODULOS)+'<a href="#biblioteca">Biblioteca de prompts</a><a href="#galeria">Galeria</a><a href="referencias.html">Referências e fontes</a></nav>'
    library='<section class="panel" id="biblioteca"><h2>Biblioteca de prompts</h2><label for="busca-prompts">Buscar por finalidade ou palavra<input type="search" id="busca-prompts" placeholder="Ex.: cards, carta, pesquisa"></label><p id="prompts-contagem" role="status"></p><div id="prompts-lista">'+''.join('<details class="prompt-item"><summary>'+E(r['categoria']+' — '+r['titulo'])+'</summary>'+recurso_html(r,'bib')+'</details>' for r in c.RECURSOS)+'</div></section>'
    # O comparativo só é inserido uma vez, no módulo 01.
    body='<h1>Guia prático ilustrado</h1><p class="lede">Consulta permanente: escolha uma necessidade, siga o tutorial, copie o prompt e revise a resposta.</p><div class="toolbar"><button type="button" data-print>Imprimir guia</button><a class="btn" href="exercicios-praticos.html">Praticar em casa</a><a class="btn acao-guia" href="exercicios-praticos.html#projeto-integrador">Montar meu encontro com escolhas</a></div>'+indice+''.join(modulo(m,True) for m in c.MODULOS)+library+galeria()+fontes()
    return shell('guia-pratico.html','Guia prático ilustrado',body,'Tutoriais, prompts, exemplos e fontes para evangelizadores utilizarem IA com responsabilidade.')
def laboratorio():
    menu='<nav class="indice" aria-label="Trilhas do laboratório">'+''.join(f'<a href="#trilha-{i}">{i}. {E(t)}</a>' for i,t in enumerate(c.TRILHAS,1))+'<a href="#projeto-integrador">Projeto integrador</a></nav>'
    filtros='<section class="filtros" aria-label="Filtros de exercícios"><label for="busca-exercicios">Buscar exercício<input type="search" id="busca-exercicios" placeholder="Título, tema ou ferramenta"></label><label for="nivel">Nível<select id="nivel"><option value="">Todos os níveis</option>'+''.join('<option>'+n+'</option>' for n in ['Iniciante','Intermediário','Avançado'])+'</select></label><label for="tipo">Tipo de recurso<select id="tipo"><option value="">Todos os tipos</option>'+''.join('<option>'+E(n)+'</option>' for n in sorted(set(e['tipo'] for e in c.EXERCICIOS)))+'</select></label><button type="button" id="limpar-filtros">Limpar filtros</button></section><p id="filtro-status" role="status"></p>'
    trilhas=''
    for n,t in enumerate(c.TRILHAS,1):
        exs=[e for e in c.EXERCICIOS if e['trilha']==n]
        trilhas+=f'<section class="trilha" id="trilha-{n}" data-trilha="{n}"><h2>Trilha {n} — {E(t)}</h2><p><a href="guia-pratico.html#guia-{n}">Revisar o módulo correspondente no guia</a></p><label for="progresso-t{n}">Progresso desta trilha <span data-track-count="{n}">0 de {len(exs)}</span></label><progress id="progresso-t{n}" max="{len(exs)}" value="0"></progress>'
        for e in exs:
            body=f'<p class="tag">{E(e["nivel"])} • {e["tempo"]} min estimados • {E(e["tipo"])}</p><p><strong>Objetivo:</strong> {E(e["objetivo"])}</p><p><strong>Ferramenta principal:</strong> {E(e["ferramenta"])}. <strong>Alternativas:</strong> {E(e["alternativas"])}.</p>'+ferramentas_exercicio(e)+p('Conhecimentos necessários: '+e['necessarios'])+'<h4>Passo a passo</h4>'+lista(e['passos'],True)+prompt(e['id']+'-prompt',e['prompt'],e['titulo'])+p('Campos personalizáveis: '+e['campos']+'.')+'<aside class="exemplo"><strong>Resultado esperado ou exemplo editorial</strong>'+p(e['esperado'])+'</aside>'+p('Critérios de avaliação: '+e['criterios'])+p('Reflexão: '+e['reflexao'])+p('Desafio complementar: '+e['desafio'])+'<aside class="atencao"><strong>Conta gratuita ou recurso indisponível</strong>'+p(e['limite'])+'</aside>'
            trilhas+=f'<article class="exercicio" data-exercicio="{e["id"]}" data-track="{n}" data-nivel="{E(e["nivel"])}" data-tipo="{E(e["tipo"])}"><h3>{E(e["titulo"])}</h3><label class="conclusao"><input type="checkbox" data-completed="{e["id"]}"> Marcar este exercício como concluído</label><details class="instrucoes"><summary>Instruções, prompt e avaliação</summary>{body}</details></article>'
        trilhas+='</section>'
    projeto='<section id="projeto-integrador" class="panel"><p class="tag">Desafio final • Avançado • cerca de 3 horas, distribuídas em vários dias</p><h2>'+E(c.PROJETO['titulo'])+'</h2>'+p('Reúna um roteiro, referências verificadas e recursos coerentes. Não há exigência de mídia generativa ou ferramenta paga. Este desafio não integra as três horas presenciais.')+detalhe('Roteiro do desafio — dez etapas',lista(c.PROJETO['passos'],True))+construtor_projeto()+'<h3>Checklist do projeto</h3>'+p('Marcar uma etapa registra sua declaração de conclusão no prompt; não gera nem valida o material automaticamente.')+''.join(f'<label class="check"><input type="checkbox" data-projeto-etapa="{i}"> {E(t)}</label>' for i,t in enumerate(c.PROJETO['passos']))+'<h3>Autoavaliação</h3>'+p(c.PROJETO['avaliacao'])+checklist('projeto-etica')+'</section>'
    body='<p class="tag">Módulo 09 • Extraclasse</p><h1>Laboratório de Práticas</h1><p class="lede">Continue aprendendo em casa, uma tarefa por vez.</p>'+p('54 exercícios em oito trilhas. Os tempos são estimativas de prática autônoma e não entram nas três horas presenciais. Marque concluído quando executar e revisar a tarefa; não há certificação automática.')+'<aside class="atencao">Somente a conclusão dos exercícios é guardada neste navegador. Não coletamos dados pessoais nem transmitimos o progresso. Ele pode ser perdido se os dados do navegador forem apagados. <span id="armazenamento-status" role="status">A disponibilidade do armazenamento será verificada ao carregar a página.</span></aside>'+menu+'<section class="panel" aria-label="Progresso e comandos"><label for="progresso-geral">Progresso geral <span id="contagem-geral">0 de 54 exercícios</span></label><progress id="progresso-geral" max="54" value="0"></progress><div class="toolbar"><button type="button" id="expandir">Expandir instruções visíveis</button><button type="button" id="recolher">Recolher instruções visíveis</button><button type="button" data-print>Imprimir exercícios</button><button type="button" id="reiniciar">Reiniciar progresso</button></div></section>'+filtros+trilhas+projeto+fontes()
    return shell('exercicios-praticos.html','Laboratório de Práticas',body,'54 exercícios completos em oito trilhas, com progresso exclusivamente local e projeto integrador.')
def inicio():
    cards=[('Oficina interativa','Condução passo a passo: oito módulos e intervalo de 15 minutos.','oficina.html','acao-oficina'),('Guia prático ilustrado','Tutoriais, biblioteca de prompts e exemplos para consultar depois.','guia-pratico.html','acao-guia'),('Laboratório de Práticas','54 exercícios em oito trilhas e um projeto integrador, para fazer em casa.','exercicios-praticos.html','acao-guia'),('Materiais para download','PDFs da oficina, do guia e do caderno de exercícios.','#materiais','acao-pdf'),('Modelo de planejamento','Documento original que orienta a mediação dialógica.','materiais/referencias/modelo.pdf','acao-modelo'),('Ferramentas de IA','Compare seis serviços, aplicações e limitações das contas gratuitas.','guia-pratico.html#ferramentas','acao-oficina')]
    body='<section class="hero"><div class="hero-kicker">3ª JORNADA PEDAGÓGICA / FEAP</div><h1>Inteligência Artificial a serviço da Evangelização</h1><p>Conhecer • Contextualizar • Pesquisar • Planejar • Criar • Revisar</p><p>3 horas presenciais • Iniciantes • Contas próprias • Práticas extraclasse</p></section><div class="grid">'+''.join(f'<article><span class="card-number" aria-hidden="true">{i:02}</span><h2>{t}</h2><p>{d}</p><a class="btn {cl}" href="{u}">Acessar {t.lower()}</a></article>' for i,(t,d,u,cl) in enumerate(cards,1))+'</div><section class="percurso"><h2>Como aproveitar a oficina</h2>'+lista(['Antes: acesse uma ferramenta com sua conta gratuita e confira se consegue enviar uma mensagem.','Durante: escolha uma atividade principal por módulo, revise com um colega e guarde suas decisões.','Depois: use o laboratório no seu ritmo. Não é necessário contratar planos nem utilizar todas as ferramentas.'],True)+'</section><section class="panel" id="materiais"><h2>Materiais para download</h2><ul><li><a href="materiais/pdf/oficina-completa.pdf">Oficina completa — PDF</a></li><li><a href="materiais/pdf/guia-pratico-ilustrado.pdf">Guia prático ilustrado — PDF</a></li><li><a href="materiais/pdf/caderno-exercicios.pdf">Caderno de exercícios — PDF</a></li><li><a href="materiais/referencias/questao-886.html">PDF de apoio — O Livro dos Espíritos, questão 886</a></li></ul>'+'</section>'
    return shell('index.html','Materiais da oficina',body,'Oficina FEAP de IA aplicada à Evangelização Espírita, com guia interativo e práticas em casa.')
def pagina_questao886():
    d=DOCUMENTOS['questao886']
    body='<h1>PDF de apoio — questão 886</h1>'+p(d['descricao'])+'<section class="panel"><h2>Consultar e levar ao NotebookLM</h2>'+p('O ícone PDF abre o documento em nova aba. Para salvar ou tentar copiar o arquivo, use os botões abaixo. A cópia depende do navegador, e a colagem como arquivo depende da ferramenta de destino.')+'<div class="acoes-prompt">'+externo('NotebookLM',LINKS['NotebookLM'],compacto=True)+atalho_pdf()+'</div><div class="toolbar"><a class="btn" href="'+d['caminho']+'" target="_blank" rel="noopener noreferrer">Abrir PDF <span class="sr-only">(nova aba)</span></a><a class="btn" href="'+d['caminho']+'" download="'+d['nome']+'">Baixar PDF</a>'+atalho_pdf(copiar=True)+'</div>'+lista(['Baixe o PDF para o seu aparelho. Se seu navegador oferecer cópia de PDF, você também pode experimentá-la; ela não garante colagem como arquivo no NotebookLM.','Abra seu caderno no NotebookLM e procure Adicionar fontes ou a opção equivalente. Os nomes dos controles podem mudar.','Escolha enviar um arquivo PDF e selecione o documento baixado. Confira se a fonte terminou de carregar.','Volte a Síntese com evidências, copie o prompt e use-o na conversa do caderno. Abra as citações e compare com o documento.'],True)+'<a href="oficina.html#modulo-3">Voltar ao módulo 03 da oficina</a> · <a href="guia-pratico.html#guia-3">Consultar o guia prático</a></section><section class="panel"><h2>Documento e identificação</h2>'+p('Arquivo de uma página, com numeração impressa 393. Contém a questão 886 e seu contexto, incluindo a questão 885 e o início da 887. Não é a obra completa.')+p('Para conferir o trecho, consulte a referência online abaixo e compare com a edição utilizada.')+'<ul class="referencias-estudo-lista">'+referencia_estudo('O Livro dos Espíritos','Questão 886','Confira a referência e leia seu contexto no Kardecpedia.',c.LE886)+'</ul><object class="pdf-consulta" data="'+d['caminho']+'" type="application/pdf" aria-label="PDF de apoio: questão 886"><p>Prévia indisponível neste navegador. <a href="'+d['caminho']+'">Abrir ou baixar o PDF</a>.</p></object></section>'
    pagina=shell(d['pagina'],d['titulo'],body,d['descricao'])
    def relativo(m):
        url=m[2]
        return m[0] if re.match(r'^(?:[a-zA-Z][\w+.-]*:|#|/)',url) else m[1]+'="../../'+url+'"'
    return re.sub(r'(href|src|poster|data)="([^"]+)"',relativo,pagina)

def gerar():
    for name,fn in [('index.html',inicio),('oficina.html',oficina),('guia-pratico.html',guia),('exercicios-praticos.html',laboratorio),('referencias.html',pagina_referencias)]:
        (ROOT/name).write_text(fn(),encoding='utf-8')
    (ROOT/DOCUMENTOS['questao886']['pagina']).write_text(pagina_questao886(),encoding='utf-8')
    (ROOT/'conteudos/programa.json').write_text(json.dumps({k:getattr(c,k) for k in ['DATA_REVISAO','FERRAMENTAS','MULTIMIDIA','CHECKLIST','MODULOS','RECURSOS','EXERCICIOS','TRILHAS','EXEMPLO_PLANO','PROJETO','PROJETO_CONFIG','HISTORICO_IA']},ensure_ascii=False,indent=2),encoding='utf-8')
    print('HTMLs gerados. Exercícios:',len(c.EXERCICIOS),'| prompts de recursos:',len(c.RECURSOS))
if __name__=='__main__':gerar()
