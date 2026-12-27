"""Gera HTML estático a partir da fonte editorial. Execute: py -3.13 scripts/gerar_site.py."""
from pathlib import Path
import sys, json, html, base64, re
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'conteudos'))
import programa as c
import referencias as refs
import ilustracao as il
import infografico as info
import apresentacao as apres
import plataformas_allinone as allinone
import modulo8_oficina as m8
import guia_orientacao as go
import laboratorio as lab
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
def fonte_oficial(url):
    return '<a class="fonte-oficial" href="'+E(url)+'" target="_blank" rel="noopener noreferrer">Condições oficiais <span class="sr-only">(abre em nova aba)</span><span aria-hidden="true"> ↗</span></a>'
LINKS={f['nome']:f['url'] for f in c.FERRAMENTAS}
LINKS.update({f['nome']:f['url'] for f in c.MULTIMIDIA})
LINKS['Google Flow Music']='https://www.flowmusic.app/'
def ferramentas(nomes):return '<div class="ferramentas">'+ ''.join(externo(n,LINKS[n]) if n in LINKS else '<span>'+E(n)+'</span>' for n in nomes)+'</div>'
def ferramentas_video_storyboard(identificador):
    nomes=('Google Vids','Flow','Every Pixel','VidoGrid')
    titulo_id='ferramentas-video-storyboard-'+identificador
    botoes=''.join(externo(nome,LINKS[nome]) for nome in nomes)
    botoes+=atalho_storyboard('https://www.youtube.com/watch?v=PavSi1gPxU0&t=391s','Assistir ao vídeo de referência sobre storyboard')
    botoes+=botao_copiar_video_exemplo(identificador+'-texto-video',c.ANIMACAO_STORYBOARD_VIDEO_TEXTO)
    modal_botao,modal_markup=dicas_video_storyboard(identificador+'-dicas-video')
    return '<section class="recurso-ferramentas-video" aria-labelledby="'+E(titulo_id)+'"><h4 id="'+E(titulo_id)+'">Ferramentas para criação de vídeo</h4><div class="ferramentas">'+botoes+modal_botao+'</div>'+modal_markup+'</section>'
def plataformas_allinone(id):
    botoes=''
    for plataforma in allinone.PLATAFORMAS:
        nome=plataforma['nome']; url=plataforma['url']
        dica=nome+' — Plataforma de IA com vários recursos; consulte as condições de acesso.'
        icone='https://www.google.com/s2/favicons?domain='+plataforma['dominio']+'&sz=128'
        botoes+='<a class="plataforma-link allinone-link" href="'+E(url)+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(nome)+' (abre em nova aba)"><img src="'+E(icone)+'" width="36" height="36" alt="" loading="lazy" referrerpolicy="no-referrer"><span class="plataforma-nome" aria-hidden="true">'+E(nome)+'</span></a>'
    return '<section class="plataformas-allinone" aria-labelledby="'+E(id)+'"><h3 id="'+E(id)+'">Plataformas all-in-one de IA</h3>'+p('Plataformas que reúnem diferentes recursos de IA. Consulte as condições de acesso de cada uma.')+'<div class="ferramentas allinone-links">'+botoes+'</div></section>'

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
    nomes=list(f['nome'] for f in c.FERRAMENTAS) if e['ferramenta'].startswith('As sete') else [n for n in LINKS if n.casefold() in e['ferramenta'].casefold()]
    return ferramentas(nomes) if nomes else '<p><a href="guia-pratico.html#ferramentas">Consultar ferramentas e alternativas oficiais</a></p>'
def atalho_pdf(chave='questao886',copiar=False):
    d=DOCUMENTOS[chave];dica='Abrir o PDF da questão 886 em nova aba.'
    if copiar:
        dica='Tentar copiar o PDF; sem suporte, baixar para anexar ao NotebookLM.'
        return '<a class="btn" href="'+E(d['caminho'])+'" download="'+E(d['nome'])+'" data-copy-pdf="'+E(chave)+'" title="'+E(dica)+'" data-dica="'+E(dica)+'">Copiar PDF (se compatível)</a>'
    icone='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M14 2H5a1 1 0 0 0-1 1v18a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V8Z"/><path d="M14 2v6h6"/><text x="6" y="17" fill="currentColor" stroke="none" font-family="Arial,sans-serif" font-size="6.5" font-weight="700">PDF</text></svg>'
    return '<a class="acao-pdf" href="'+E(d['caminho'])+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="Abrir PDF — questão 886 (abre em nova aba)">'+icone+'</a>'

def atalho_trecho_886(id):
    dica='Copiar o texto da questão 886 para a área de transferência.'
    icone='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M8 5V3a1 1 0 0 1 1-1h7l5 5v13a1 1 0 0 1-1 1h-2"/><path d="M15 2v5h6"/><path d="M4 6h8l5 5v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1Z"/><path d="M12 6v5h5M6 14h8M6 17h8M6 20h6"/></svg>'
    return '<button type="button" class="acao-trecho" data-copy="'+E(id)+'" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(dica)+'">'+icone+'</button>'
def texto_copia_886(id):
    return '<pre id="'+E(id)+'" class="sr-only" data-copia-questao>'+E(DOCUMENTOS['questao886']['texto_copia'])+'</pre><noscript><p>Selecione e copie o texto da questão:</p><pre>'+E(DOCUMENTOS['questao886']['texto_copia'])+'</pre></noscript>'

def atalho_modelo(caminho='materiais/referencias/modelo.pdf',dica='Abrir o modelo pedagógico original em PDF (abre em nova aba)'):
    icone='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M14 2H5a1 1 0 0 0-1 1v18a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V8Z"/><path d="M14 2v6h6"/><text x="6" y="17" fill="currentColor" stroke="none" font-family="Arial,sans-serif" font-size="6.5" font-weight="700">PDF</text></svg>'
    return '<a class="acao-pdf" href="'+E(caminho)+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(dica)+'">'+icone+'</a>'
def icone_ideia():
    return '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M9 18h6M10 22h4M8.5 14.5a6 6 0 1 1 7 0c-.8.6-1.5 1.5-1.5 2.5h-4c0-1-.7-1.9-1.5-2.5Z"/><path d="M12 2v1M4.9 4.9l.7.7M19.1 4.9l-.7.7M3 12h1M20 12h1"/></svg>'
def atalho_ideia(url,dica):
    icone=icone_ideia()
    return '<a class="acao-ideia" href="'+E(url)+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(dica)+' (abre em nova aba)">'+icone+'<span class="sr-only">'+E(dica)+'</span></a>'
def icone_storyboard():
    return '<svg viewBox="0 0 32 32" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="13" cy="13" r="9"/><path d="m20 20 9 9"/><path d="M13 9v8M9 13h8"/></svg>'
def atalho_storyboard(url,dica):
    return '<a class="acao-storyboard" href="'+E(url)+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(dica)+' (abre em nova aba)">'+icone_storyboard()+'<span class="sr-only">'+E(dica)+'</span></a>'
def botao_copiar_video_exemplo(id,texto):
    icone='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="8" y="8" width="12" height="12" rx="1"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>'
    dica='Copiar texto para gerar o vídeo educativo'
    return '<button type="button" class="acao-trecho acao-video-exemplo" data-copy="'+E(id)+'" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(dica)+'">'+icone+'</button><pre id="'+E(id)+'" class="sr-only">'+E(texto)+'</pre>'
def icone_referencia_storyboard():
    return '<img src="assets/imagens/storyboard-referencia.svg" width="24" height="24" alt="" aria-hidden="true">'
def atalho_referencia_storyboard(url,dica):
    return '<a class="acao-referencia-storyboard" href="'+E(url)+'" target="_blank" rel="noopener noreferrer" title="'+E(dica)+'" data-dica="'+E(dica)+'" aria-label="'+E(dica)+' (abre em nova aba)">'+icone_referencia_storyboard()+'<span class="sr-only">'+E(dica)+'</span></a>'

def prompt(id,texto,titulo='Prompt completo',ferramenta=None,arquivo=None,ferramentas_extras=(),modelos=0,copiar_questao=False,botao_texto=None,botao_antes_de=None,link_extra=None,modal_extra=None,link_extra_2=None,mostrar_prompt=True,mostrar_copiar=True):
    acoes=f'<button type="button" data-copy="{E(id)}" aria-label="Copiar {E(titulo)}">Copiar prompt</button>' if mostrar_copiar else ''
    modal_botao,modal_markup=modal_extra or ('','')
    if ferramenta or arquivo or ferramentas_extras or modelos or copiar_questao or botao_texto or link_extra or modal_extra or link_extra_2:
        botao_extra=''
        texto_extra=''
        if botao_texto:
            bid,btexto,*bicon=botao_texto
            botao_extra='<button type="button" class="acao-trecho" data-copy="'+E(bid)+'" title="Copiar texto sugerido" data-dica="Copiar texto sugerido" aria-label="Copiar texto sugerido"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="8" y="8" width="12" height="12" rx="1"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg></button>'
            if bicon and bicon[0]=='clave':
                botao_extra='<button type="button" class="acao-trecho acao-musica" data-copy="'+E(bid)+'" title="Copiar descrição musical para usar no Suno e Udio" data-dica="Copiar descrição musical para usar no Suno e Udio" aria-label="Copiar descrição musical para usar no Suno e Udio"><img src="assets/imagens/icone-musica-suno-udio.png" alt="" aria-hidden="true"></button>'
            texto_extra='<pre id="'+E(bid)+'" class="sr-only">'+E(btexto)+'</pre>'
        acoes='<div class="acoes-prompt">'+acoes+(externo(ferramenta,LINKS[ferramenta],compacto=True) if ferramenta else '')+''.join(externo(x,LINKS[x],compacto=True) for x in ferramentas_extras)+(atalho_pdf(arquivo) if arquivo else '')+atalho_modelo()*modelos+(atalho_trecho_886(id+'-questao') if copiar_questao else '')+botao_extra+(atalho_storyboard(*link_extra) if link_extra else '')+(atalho_storyboard(*link_extra_2) if link_extra_2 else '')+modal_botao+'</div>'+(texto_copia_886(id+'-questao') if copiar_questao else '')+texto_extra
        if botao_antes_de and botao_extra:
            acoes=acoes.replace(botao_extra,'',1).replace(externo(botao_antes_de,LINKS[botao_antes_de],compacto=True),botao_extra+externo(botao_antes_de,LINKS[botao_antes_de],compacto=True),1)
    if arquivo:acoes+='<p class="ajuda-pdf"><a href="'+E(DOCUMENTOS[arquivo]['pagina'])+'" target="_blank" rel="noopener noreferrer">Ver o PDF de apoio e como anexá-lo no NotebookLM<span class="sr-only"> (abre em nova aba)</span></a></p>'
    conteudo_prompt=f'<h4>{E(titulo)}</h4><pre class="prompt" id="{E(id)}">{E(texto)}</pre>' if mostrar_prompt else ''
    return f'<div class="comando">'+conteudo_prompt+acoes+modal_markup+'</div>'
def dicas_audio_modal(id,titulo,introducao,etapas_dados,rotulo):
    titulo_id=id+'-titulo'
    etapas=''
    for etapa in etapas_dados:
        botoes=''.join(externo(nome,LINKS[nome],compacto=True) for nome in etapa['ferramentas'])
        etapas+='<section class="dicas-audio-etapa"><h3>'+E(etapa['titulo'])+'</h3><p>'+E(etapa['texto'])+'</p><div class="dicas-audio-ferramentas" aria-label="Ferramentas sugeridas">'+botoes+'</div></section>'
    botao='<button type="button" class="acao-dicas-audio" data-open-modal="'+E(id)+'" title="'+E(rotulo)+'" data-dica="'+E(rotulo)+'" aria-label="Abrir '+E(rotulo)+'">'+icone_ideia()+'<span class="sr-only">'+E(rotulo)+'</span></button>'
    dialog='<dialog id="'+E(id)+'" class="modal-dicas-audio" aria-labelledby="'+E(titulo_id)+'"><div class="modal-dicas-audio-conteudo"><div class="modal-dicas-audio-cabecalho"><div><h2 id="'+E(titulo_id)+'">'+E(titulo)+'</h2><p>'+E(introducao)+'</p></div><button type="button" class="modal-fechar" data-close-modal aria-label="Fechar dicas">×</button></div><div class="dicas-audio-etapas">'+etapas+'</div></div></dialog>'
    fallback='<noscript><details class="dicas-audio-fallback"><summary>'+E(titulo)+'</summary><div class="dicas-audio-etapas">'+etapas+'</div></details></noscript>'
    return botao,dialog+fallback
def dicas_historia_narrada(id):
    return dicas_audio_modal(id,'Como produzir a história narrada','Siga as etapas e escolha a ferramenta mais adequada para cada tarefa.',c.DICAS_HISTORIA_NARRADA,'Dicas para produzir a história narrada')
def dicas_cancao_educativa(id):
    return dicas_audio_modal(id,'Como produzir a canção educativa','Siga as etapas e mantenha a letra aprovada, a duração e a licença sob controle.',c.DICAS_CANCAO_EDUCATIVA,'Dicas para produzir a canção educativa')
def dicas_storyboard(id):
    return dicas_audio_modal(id,'Como produzir o storyboard','Siga estas etapas, use as ferramentas sugeridas e revise cada decisão antes de produzir o vídeo.',c.DICAS_STORYBOARD,'Etapas, ferramentas e orientações para produzir o storyboard')
def dicas_video_storyboard(id):
    return dicas_audio_modal(id,'Como produzir o vídeo a partir do storyboard','Siga as etapas, escolha a ferramenta adequada e confira o resultado antes de compartilhar.',c.DICAS_ANIMACAO_STORYBOARD,'Etapas, orientações e ferramentas para produzir o vídeo')
def dicas_video_referencia(id):
    return dicas_audio_modal(id,'Como produzir um vídeo com imagem de referência','Siga as etapas para anexar imagens autorizadas, preservar os elementos e revisar o resultado.',c.DICAS_VIDEO_REFERENCIA,'Etapas, orientações e ferramentas para produzir o vídeo')
def imagens_video_referencia(prefix):
    legenda_id=prefix+'-imagens-referencia-legenda'
    copiar='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/></svg>'
    salvar='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-4"/></svg>'
    def quadro(nome,alt,legenda):
        return '<div class="quadro-comparacao"><img src="assets/imagens/'+E(nome)+'.png" width="1344" height="768" alt="'+E(alt)+'"><p class="legenda-comparacao">'+E(legenda)+'</p><div class="acoes-imagem"><button class="acao-imagem copiar-imagem" type="button" data-copy-image="'+E(nome)+'" aria-label="Copiar imagem — '+E(legenda)+'" title="Copiar imagem para a área de transferência." data-dica="Copiar imagem para a área de transferência.">'+copiar+'<span class="sr-only">Copiar imagem</span></button><a class="acao-imagem salvar-imagem" href="assets/imagens/'+E(nome)+'.png" download="'+E(nome)+'.png" aria-label="Baixar imagem — '+E(legenda)+'" title="Baixar a imagem no dispositivo." data-dica="Baixar a imagem no dispositivo.">'+salvar+'<span class="sr-only">Baixar imagem</span></a></div><p class="imagem-status" data-image-status role="status" aria-live="polite" aria-atomic="true"></p></div>'
    return '<figure class="comparacao referencia-video" aria-labelledby="'+E(legenda_id)+'">'+quadro('livros-no-chao','Ana e Lucas no pátio; três livros estão no chão diante deles.','Antes: livros no chão.')+quadro('livros-com-pedro','Ana conversa com Lucas, que segura os três livros recolhidos no pátio.','Depois: livros recolhidos por Lucas.')+'<figcaption id="'+E(legenda_id)+'"><strong>Imagens de referência:</strong> as duas cenas mantêm o mesmo cenário e os mesmos personagens para orientar a continuidade visual.</figcaption></figure>'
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
    fontes=detalhe('Fontes e notas de consulta',p('Os períodos são uma síntese didática e não datas de invenção de todas as técnicas. O diagrama foi reconstruído com texto acessível a partir da referência visual fornecida.')+'<ul>'+''.join('<li>'+externo(f['titulo'],f['url'])+'</li>' for f in h['fontes'])+'</ul>')
    corpo='<div class="historico-conteudo">'+p(h['introducao'])+p('Aprofundamento opcional: consulte depois da apresentação; o cronograma presencial permanece em 180 minutos.')+'<h3>1. Breve histórico da Inteligência Artificial</h3>'+linha+'<h3>2. Principais tecnologias e tipos de IA</h3>'+tabela+'<h3>3. Como essas tecnologias se relacionam</h3>'+diagrama+'<p class="aprofundar-ia"><strong>Para aprofundar seus conhecimentos:</strong> '+externo(h['aprofundamento']['titulo'],h['aprofundamento']['url'])+'</p>'+fontes+'</div>'
    return detalhe('Breve histórico da IA',corpo,'historico-ia')
def shell(nome,titulo,corpo,descricao):
    nav=[('index.html','Início'),('oficina.html','Oficina'),('guia-pratico.html','Guia prático'),('exercicios-praticos.html','Laboratório'),('referencias.html','Referências e fontes')]
    if nome=='guia-pratico.html':
        nav[2]=('guia-pratico.html','Guia de Orientação')
    menu=''.join(f'<a href="{u}"'+(' aria-current="page"' if u==nome else '')+'>'+t+'</a>' for u,t in nav)
    header='<a class="pular-conteudo" href="#conteudo-principal">Ir para o conteúdo</a><header><div class="identidade-cabecalho"><img src="assets/imagens/logo.png" alt="Federação Espírita do Amapá — FEAP" width="145" height="90"><div><strong>3ª Jornada Pedagógica • AIJ/AP</strong><br>Oficina de Inteligência Artificial para Evangelizadores</div></div><nav class="site-links" aria-label="Navegação principal">'+menu+'<a href="index.html#materiais">Materiais</a><a href="guia-pratico.html#ferramentas">Ferramentas</a></nav></header>'
    footer='<footer class="site-footer"><div class="site-footer-inner"><p class="site-footer-title">FEAP • Oficina de IA aplicada à Evangelização Espírita 2027</p><p class="site-footer-rights">'+E(refs.CESSAO)+'</p><nav class="site-footer-links" aria-label="Links do rodapé"><a href="referencias.html">Referências e fontes</a><a href="README.md">Informações do projeto</a><a href="mailto:audreyrdsc@gmail.com" aria-label="Enviar sugestões de melhoria por e-mail">Sugestões de melhoria</a></nav></div></footer><div id="status" role="status" aria-live="polite" aria-atomic="true"></div><div id="dica-plataforma" role="tooltip" hidden></div>'
    imagens=''
    if 'data-copy-image=' in corpo:
        dados={n:base64.b64encode((ROOT/'assets/imagens'/f'{n}.png').read_bytes()).decode('ascii') for n in ['inicio','fim','livros-no-chao','livros-com-pedro']}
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
    body+='<section class="panel" id="inteligencia-artificial"><h2>Inteligência Artificial e ferramentas</h2>'+p('As condições dos serviços podem mudar; confira a documentação antes da atividade.')+detalhe('Histórico e conceitos de IA',historico)+detalhe('Acessos oficiais e documentação das ferramentas',ferramentas_lista)+'</section>'
    body+='<section class="panel" id="uso-responsavel"><h2>Uso responsável das fontes</h2>'+p(refs.ORIENTACAO)+p(refs.TERCEIROS)+'</section><div class="toolbar"><button type="button" data-print>Imprimir referências</button></div>'
    return shell('referencias.html','Referências e fontes',body,'Obras doutrinárias, modelo pedagógico e fontes de IA para conferência e estudo na oficina FEAP.')

def quadro():
    rows=''.join('<tr><th scope="row">'+externo(f['nome'],f['url'])+'</th><td>'+E(f['uso'])+('<br><strong>Exemplo:</strong> '+E(f['exemplo']) if f.get('exemplo') else '')+'</td><td>'+E(f['limite'])+'</td><td>'+E(f['alternativa'])+'<br>'+fonte_oficial(f['fonte'])+'</td></tr>' for f in c.FERRAMENTAS)
    return '<section id="ferramentas" class="panel"><h2>Conheça e compare as ferramentas</h2>'+p('Consulte as fontes oficiais. A disponibilidade muda por data, conta e região. O quadro é um ponto de partida; não garante acesso gratuito a todo recurso. Clique no logotipo para abrir a ferramenta. Passe o mouse ou use a tecla Tab para uma descrição breve.')+'<div class="tabela-rolagem" tabindex="0" role="region" aria-label="Comparativo de ferramentas; role horizontalmente se necessário"><table><caption>Ferramentas, aplicações, limites e alternativas</caption><thead><tr><th scope="col">Ferramenta</th><th scope="col">Características e aplicação</th><th scope="col">Conta gratuita e cuidados</th><th scope="col">Alternativa e fonte</th></tr></thead><tbody>'+rows+'</tbody></table></div>'+detalhe('Primeiro acesso e dificuldades frequentes',lista(['Abra o endereço oficial; use sua própria conta ou, se desejar, cadastre-se antecipadamente na opção gratuita. Não é preciso criar uma conta para cada ferramenta durante a oficina.','No celular, use navegador ou aplicativo oficial. Nova conversa inicia outro contexto; o campo de mensagem recebe o prompt; o anexo pode estar no botão + ou clipe, quando disponível.','Não informe cartão para esta oficina. Se a tela oferecer assinatura, procure a opção gratuita ou outra ferramenta já acessível.','Limite atingido: guarde o prompt e faça revisão manual, use alternativa ou acompanhe em dupla sem compartilhar credenciais.','Referência ausente: a IA deve pedir o arquivo ou trecho, não inventar o que ele contém.','A ferramenta não entrega arquivo: peça conteúdo ou roteiro e monte no editor. Texto que descreve um PDF não é PDF exportado.']))+'</section>'
def checklist(id='etica',itens=None):
    itens = c.CHECKLIST if itens is None else itens
    return '<fieldset class="checklist" data-checklist><legend>Checklist de revisão humana</legend>'+''.join(f'<label><input type="checkbox" id="{id}-{i}"> {E(t)}</label>' for i,t in enumerate(itens))+f'<p data-check-status role="status">0 de {len(itens)} itens conferidos. Marque somente o que verificou.</p></fieldset>'

def formulario(guia=False):
    from planejamento_modulo4 import TEMPLATE
    labels={'tema':'Tema','subtema':'Subtema','publico':'Público / faixa etária','numero':'Quantidade de participantes','contexto':'Características do grupo e conhecimentos prévios','tempo':'Duração do encontro (minutos)','objetivo':'Objetivo de aprendizagem','fonte':'Fundamentação doutrinária a conferir','recursos':'Recursos e alternativas de participação'}
    options=''.join('<option value="'+E(f)+'"'+(' selected' if f==il.FAIXAS['Infância'][4] else '')+'>'+E(f)+'</option>' for f in il.FAIXAS['Infância'])
    publico_fields='<label for="f-publico">Público<select id="f-publico" name="publico"><option>Infância</option><option>Juventude</option><option>Pais</option></select></label><label for="f-faixa">Faixa etária<select id="f-faixa" name="faixa">'+options+'</select></label>'
    fields='' if guia else publico_fields
    for k,label in labels.items():
        if k=='publico':
            if guia:fields+=publico_fields
            else:fields+='<label for="f-data">Data<input id="f-data" name="data" type="date"></label><label for="f-facilitadores">Facilitadores<input id="f-facilitadores" name="facilitadores" type="text" maxlength="700" placeholder="Nome dos facilitadores"></label>'
            continue
        extra=' type="number" min="1" max="'+('240' if k=='tempo' else '200')+'"' if k in ['tempo','numero'] else ' type="text" maxlength="700"'
        fields+=f'<label for="f-{k}">{label}<input id="f-{k}" name="{k}" value="{E(c.PADRAO_PLANO[k])}" required{extra}></label>'
    if not guia:
        fields+='<fieldset class="plano-referencia"><legend>Deseja anexar arquivo de referência</legend><label><input type="radio" id="plano-ref-sim" name="referencia" value="sim"> Sim</label><label><input type="radio" id="plano-ref-nao" name="referencia" value="nao" checked> Não</label></fieldset>'
    plano = c.PLANO_PROMPT if guia else TEMPLATE
    valores = {**c.PADRAO_PLANO, 'publico':'Infância — '+il.FAIXAS['Infância'][4], 'modalidade':'INFANTIL', 'data':'A definir', 'facilitadores':'A definir'}
    return '<details class="planejamento-personalizado"><summary id="planejar-titulo">Planejamento personalizado</summary><section class="formulario" aria-labelledby="planejar-titulo">'+p('Os campos montam um prompt no seu navegador. Nada é enviado a uma IA por este formulário. Informe apenas dados gerais, sem identificação de participantes.')+'<form id="planejamento"><div class="form-grid">'+fields+'</div>'+('<button type="submit">Atualizar prompt</button>' if guia else '')+'<p id="form-aviso" role="status"></p></form>'+prompt('personalizado',plano.format(**valores)+('' if guia else '\n\nNão há arquivo de referência anexado; use apenas os dados informados e não afirme ter consultado um arquivo.'),'Prompt personalizado de planejamento',ferramentas_extras=() if guia else ('ChatGPT','Gemini','Claude'))+'<script type="application/json" id="plano-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False)+'</script><script type="application/json" id="plano-template">'+json.dumps(plano,ensure_ascii=False).replace('<','\\u003c')+'</script></section></details>'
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
def construtor(atalhos=False):
    parts=[('Papel','Atue como assistente pedagógico da Evangelização Espírita.'),('Contexto e público','Grupo de 12 crianças de 7 a 9 anos, com experiências variadas.'),('Objetivo','Reconhecer atitudes de auxílio respeitoso no cotidiano.'),('Fundamentação','Considere O Livro dos Espíritos, questão 886, somente após conferência no original.'),('Tarefa','Proponha uma atividade dialógica sobre caridade.'),('Condições','Duração: 15 minutos; materiais: papel e lápis; alternativa oral.'),('Formato','Entregue objetivo, materiais, passos, perguntas abertas e critério de revisão.'),('Restrições','Use português do Brasil. Não invente citações nem solicite relatos pessoais.')]
    return '<section aria-labelledby="construir-titulo"><h3 id="construir-titulo">Entenda a construção</h3>'+p('Marque os componentes para comparar o que cada informação acrescenta. Antes de executar, revise o comando montado.')+'<fieldset><legend>Componentes do comando</legend>'+''.join(f'<label class="check"><input type="checkbox" class="parte" data-texto="{E(t)}"> {E(n)}</label>' for n,t in parts)+'</fieldset>'+prompt('composto','Selecione ao menos um componente.','Prompt construído',ferramentas_extras=('ChatGPT','Claude') if atalhos else ()).replace('data-copy="composto"','data-copy="composto" disabled',1)+'</section>'
def visual():
    quadros=[('inicio','Antes: livros no chão.','Quadro esquemático inicial: duas crianças fictícias no pátio e três livros no chão.'),('fim','Depois: livros recolhidos.','Quadro esquemático final: os mesmos personagens no pátio; Lucas segura os três livros.')]
    copiar='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/></svg>'
    salvar='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-4"/></svg>'
    corpo=''
    for nome,legenda,alt in quadros:
        corpo+=f'<div class="quadro-comparacao"><img src="assets/imagens/{nome}.svg" width="800" height="450" alt="{E(alt)}"><p class="legenda-comparacao">{E(legenda)}</p><div class="acoes-imagem"><button class="acao-imagem copiar-imagem" type="button" data-copy-image="{nome}" aria-label="Copiar imagem — {E(legenda)}" title="Copiar imagem para a área de transferência." data-dica="Copiar imagem para a área de transferência.">{copiar}<span class="sr-only">Copiar imagem</span></button><a class="acao-imagem salvar-imagem" href="assets/imagens/{nome}.png" download="{nome}.png" aria-label="Salvar PNG — {E(legenda)}" title="Baixar a imagem em formato PNG." data-dica="Baixar a imagem em formato PNG.">{salvar}<span class="sr-only">Salvar PNG</span></a></div><p class="imagem-status" data-image-status role="status" aria-live="polite" aria-atomic="true"></p></div>'
    return '<figure class="comparacao">'+corpo+'<figcaption>Exemplos vetoriais existentes: comparação esquemática de estado, sem atribuição a uma geração ou edição de IA. A cópia usa a versão PNG da imagem; se o navegador bloquear, use o ícone de download (Salvar PNG) e anexe o arquivo.</figcaption></figure>'
def fluxograma(nome,alt,legenda):
    return '<figure class="fluxograma-multimidia"><img src="materiais/imagens/'+E(nome)+'" width="1536" height="1024" loading="lazy" decoding="async" alt="'+E(alt)+'"><figcaption>'+E(legenda)+'</figcaption></figure>'
def midia(tutoriais_audio='',tutoriais_visuais=''):
    ferramentas=list(c.MULTIMIDIA)
    canva=next(i for i,f in enumerate(ferramentas) if f['nome']=='Canva')
    flow=next(i for i,f in enumerate(ferramentas) if f['nome']=='Flow')
    ferramentas[canva],ferramentas[flow]=ferramentas[flow],ferramentas[canva]
    rows=''.join('<tr><th scope="row">'+externo(f['nome'],f['url'])+'</th><td>'+E(f['uso'])+'</td><td>'+E(f['limite'])+'</td><td>'+p(f['alternativa'])+fonte_oficial(f['fonte'])+'</td></tr>' for f in ferramentas)
    quadro='<p class="consulta-multimidia">Confira o acesso na sua conta; recursos e limites podem mudar.</p><p class="ajuda-tabela-multimidia">No celular, deslize o quadro lateralmente para consultar todas as colunas.</p><div class="tabela-rolagem" tabindex="0" role="region" aria-label="Comparativo de ferramentas multimídia; role horizontalmente se necessário"><table class="tabela-multimidia"><caption>Ferramentas multimídia: aplicações, limites e alternativas</caption><thead><tr><th scope="col">Ferramenta</th><th scope="col">Características e aplicação</th><th scope="col">Conta gratuita e cuidados</th><th scope="col">Alternativa e fonte</th></tr></thead><tbody>'+rows+'</tbody></table></div>'
    video='<video controls preload="metadata" playsinline aria-label="Vídeo ilustrado de Lucas e Pedro: livros no chão e depois recolhidos" poster="assets/imagens/inicio.png"><source src="assets/video/lucas_pedro_ajuda.mp4" type="video/mp4"><a href="assets/video/lucas_pedro_ajuda.mp4">Baixar vídeo de Lucas e Pedro</a></video>'+'<p class="orientacao-recurso descricao-video"><strong>Vídeo — Lucas e Pedro:</strong> sequência ilustrada de aproximadamente 25 segundos. No início, três livros estão no chão e o personagem à esquerda está com expressão triste. Depois, os livros aparecem junto ao seu peito e ele passa a sorrir; o personagem à direita permanece ao seu lado.</p>'
    secao_a='<div class="secao-multimidia-conteudo">'+p('Escolha a ferramenta conforme a etapa da produção: elaboração do roteiro, narração, composição musical, criação de cenas ou montagem do vídeo. O quadro abaixo apresenta aplicações, condições de acesso e alternativas. Confira os recursos disponíveis na sua conta e as permissões de uso antes de produzir ou compartilhar. Revise o roteiro antes da geração e o arquivo final antes de utilizá-lo; uma mesma produção pode combinar ferramentas diferentes.')+quadro+'</div>'
    fluxo_audio=fluxograma('fluxo-producao-audio-ia.png','Fluxograma visual da produção de áudio com IA, com etapas de planejamento, roteiro, revisão, geração e conferência.','Fluxo de produção de áudio com IA: do objetivo e do roteiro aprovado à revisão e ao áudio final.')
    fluxo_video=fluxograma('fluxo-producao-video-ia.png','Fluxograma visual da produção de vídeo com IA, com etapas de planejamento, storyboard, geração, edição e revisão.','Fluxo de produção de vídeo com IA: do objetivo e do storyboard à edição, revisão e exportação.')
    secao_b='<div class="secao-multimidia-conteudo">'+lista(['Defina público, tema e objetivo; apresente o roteiro ou a letra para aprovação antes de gerar o áudio.', 'Limite a produção a 1 minuto, incluindo pausas e música. Confira a duração real e a clareza da voz.', 'Use vozes e sons autorizados, sem imitar pessoas reais. Confira licenças e créditos.', 'Ofereça transcrição ou letra e uma alternativa que não dependa da audição.', 'Revise o áudio completo. Sem geração disponível, use leitura ao vivo ou gravação própria do roteiro aprovado.'])+fluxo_audio+tutoriais_audio+'</div>'
    secao_c='<div class="secao-multimidia-conteudo">'+video+lista(['Defina público, objetivo e formato. Descreva a cena; para vídeos, organize a sequência em um storyboard.', 'Aprove roteiro e falas antes de gerar. Anexe as referências diretamente à ferramenta.', 'Mantenha estilo, personagens e cenários consistentes. Na edição, altere apenas o solicitado e confira duplicações e distorções.', 'Garanta contraste, textos legíveis e descrição das imagens; inclua legendas e transcrição quando houver fala. Evite flashes.', 'Confira autorizações, créditos e o resultado completo. Sem geração disponível, use desenho ou montagem manual; roteiro e storyboard não equivalem ao arquivo final.'])+fluxo_video+tutoriais_visuais+'</div>'
    return detalhe('Ferramentas para a produção de áudio e vídeo',secao_a,'secao-multimidia')+detalhe('Produção de áudios, músicas e narrativas',secao_b,'secao-multimidia')+detalhe('Produção de imagens e vídeos',secao_c,'secao-multimidia')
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
    return '<p class="tag">Imagens</p><h3>Gerar uma ilustração</h3>'+p('Finalidade: criar uma ilustração que apoie o diálogo e a compreensão do tema, de acordo com o público e o objetivo do encontro.')+p('Ferramenta principal: Gemini. Alternativas: ChatGPT ou Grok, quando a geração de imagens estiver disponível, ou uma ilustração feita manualmente.')+lista(['Escolha o público, a faixa etária, o tema, a situação e o estilo. Acrescente os detalhes que ajudem a representar sua proposta.','Revise o prompt atualizado, copie-o e cole-o na ferramenta de sua escolha para gerar a imagem.','Observe a imagem e peça ajustes específicos, preservando os elementos que já estiverem adequados.'],True)+'<section class="formulario" aria-labelledby="ilustracao-titulo"><h4 id="ilustracao-titulo">Personalize sua ilustração</h4>'+p('As escolhas atualizam o prompt neste navegador. Nada é enviado à IA pelo formulário; não informe dados pessoais.')+'<noscript><p>Para personalizar automaticamente, ative o JavaScript. Você pode copiar e editar o prompt inicial abaixo.</p></noscript><form id="ilustracao-form"><div class="form-grid">'+campos+'</div></form><div class="comando"><h4>Prompt personalizado — Gerar uma ilustração</h4><pre class="prompt" id="m6-ilustracao">'+E(il.PROMPT_INICIAL)+'</pre>'+acoes+'</div></section><aside class="exemplo"><strong>Exemplo editorial / resultado de referência</strong>'+p('Sugestão de cena: em um jardim, uma criança pergunta a outra se deseja ajuda para recolher materiais. A imagem pode iniciar uma conversa sobre respeito e cuidado.')+'</aside>'+'<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> A imagem está de acordo com as escolhas e ajuda a desenvolver o tema? Confira se personagens, expressões e detalhes são respeitosos e adequados ao público. Se necessário, peça correções.</p>'

def personagem_personalizado():
    from personagem import OPCOES
    campos=[('nome','Nome','Ana'),('idade','Idade','7 anos'),('aparencia','Aparência','Menina negra, cabelo cacheado preso'),('roupas','Roupas e calçados','Camiseta amarela, jardineira verde e tênis branco'),('cores','Paleta de cores','Amarelo, verde e branco'),('estilo','Estilo visual','Desenho infantil'),('poses','Poses ou ações','Observar, oferecer ajuda e conversar'),('detalhes','Outros detalhes (opcional)','')]
    fields=''
    for nome,rotulo,valor in campos:
        if nome in OPCOES:
            controle='<select id="personagem-'+nome+'" name="'+nome+'">'+''.join('<option value="'+E(opcao)+'"'+(' selected' if opcao==valor else '')+'>'+E(opcao)+'</option>' for opcao in OPCOES[nome])+'</select>'
        else:controle='<input id="personagem-'+nome+'" name="'+nome+'" type="text" maxlength="100" value="'+E(valor)+'">'
        fields+='<label for="personagem-'+nome+'">'+E(rotulo)+controle+'</label>'
    dados=''.join('<div'+(' class="personagem-nome"' if nome=='nome' else '')+'><dt>'+E(rotulo.replace(' (opcional)',''))+'</dt><dd id="personagem-resumo-'+nome+'">'+E(valor or 'Não informado')+'</dd></div>' for nome,rotulo,valor in campos)
    avatar='<div class="personagem-avatar" aria-hidden="true"><svg viewBox="0 0 160 200" width="160" height="200" fill="currentColor" aria-hidden="true" focusable="false"><circle cx="80" cy="65" r="34"/><path d="M58 104a48 48 0 0 0 44 0c28 12 40 35 40 62v13a10 10 0 0 1-10 10H28a10 10 0 0 1-10-10v-13c0-27 12-50 40-62Z"/></svg></div>'
    inicial='Crie uma ficha de consistência visual para uma personagem fictícia. Nome: Ana; idade: 7 anos; aparência: menina negra, cabelo cacheado preso; roupas e calçados: camiseta amarela, jardineira verde e tênis branco; paleta de cores: amarelo, verde e branco; estilo visual: desenho infantil; poses ou ações: observar, oferecer ajuda e conversar. Apresente também em texto na conversa a ficha de consistência da personagem e a descrição de cada pose ou ação, incluindo aparência, roupas, cores, postura e expressão quando informadas ou necessárias. Diferencie a criação autoral de eventual conteúdo doutrinário e indique o que requer conferência humana. Crie cards visuais diagramados com a mesma personagem nas poses, preservando suas características. Use fundo neutro, sem texto na imagem, sem imitar pessoas reais e sem associar aparência a valor moral. Ao final, gere um PDF e uma imagem PNG em alta resolução e apresente links separados: “Baixar cards em PDF” e “Baixar cards em PNG”. Os links devem apontar para arquivos realmente criados. Se não conseguir gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com os cards diagramados, pronto para salvar, abrir no navegador e imprimir. Escreva em português do Brasil.'
    botoes='<div class="acoes-prompt"><button type="button" data-copy="m6-personagem" aria-label="Copiar prompt da ficha de personagem">Copiar prompt</button>'+''.join(externo(n,LINKS[n],compacto=True) for n in ['Gemini','ChatGPT','Grok'])+'</div>'
    return '<p class="tag">Imagens</p><h3>Ficha de personagem</h3>'+p('Finalidade: definir as características de uma personagem fictícia para reconhecê-la em diferentes cenas, poses e expressões.')+p('Ferramenta principal: Gemini. Alternativas: ChatGPT ou Grok, quando a geração de imagens estiver disponível, ou desenho manual.')+lista(['Preencha os dados da personagem com características respeitosas e sem associar aparência a valor moral.','Revise e copie o prompt para criar as imagens na ferramenta escolhida.','Consulte o cartão Características do personagem e compare os dados nas diferentes poses.'],True)+'<section class="formulario" aria-labelledby="personagem-form-titulo"><h4 id="personagem-form-titulo">Personalize a personagem</h4>'+p('As escolhas atualizam o prompt e o cartão neste navegador. Use dados fictícios; nada é enviado à IA por este formulário.')+'<noscript><p>Ative o JavaScript para atualizar o prompt e o cartão; o prompt inicial pode ser copiado e editado manualmente.</p></noscript><form id="personagem-form"><div class="form-grid">'+fields+'</div></form><div class="comando"><h4>Prompt personalizado — Ficha de personagem</h4><pre class="prompt" id="m6-personagem">'+E(inicial)+'</pre>'+botoes+'</div><section class="personagem-cartao" aria-labelledby="personagem-cartao-titulo"><h4 id="personagem-cartao-titulo">Características do personagem</h4><div class="personagem-cartao-corpo">'+avatar+'<dl>'+dados+'</dl></div></section></section><aside class="exemplo"><strong>Exemplo editorial</strong>'+p('Com as escolhas iniciais, Ana usa camiseta amarela, jardineira verde e tênis branco. Ao observar, oferecer ajuda ou conversar, mantém a mesma aparência, as roupas e o estilo visual; variam apenas a pose e a expressão conforme a ação. Adapte este exemplo às opções escolhidas.')+'</aside>'+'<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> A personagem corresponde às escolhas do formulário? Confira se fisionomia, cabelo, roupas, cores e estilo permanecem consistentes entre poses e cenas. A representação deve ser respeitosa e adequada à proposta pedagógica.</p>'

def cenario_personalizado():
    def campo(nome,rotulo,valor):
        return '<label for="cenario-'+nome+'">'+E(rotulo)+'<input id="cenario-'+nome+'" name="'+nome+'" type="text" maxlength="200" value="'+E(valor)+'"></label>'
    def escolha(nome,rotulo,opcoes):
        return '<label for="cenario-'+nome+'">'+E(rotulo)+'<select id="cenario-'+nome+'" name="'+nome+'">'+''.join('<option value="'+E(o)+'">'+E(o)+'</option>' for o in opcoes)+'</select></label>'
    fields=campo('local','Local','Pátio escolar acolhedor')+campo('tema','Tema da história','Solidariedade')
    fields+=escolha('publico','Público',['Infância','Juventude','Pais'])+escolha('faixa','Faixa etária',il.FAIXAS['Infância'])
    fields+=escolha('estilo','Estilo visual',il.ESTILOS)+escolha('formato','Formato ou proporção',['Horizontal 16:9','Horizontal 4:3','Quadrado 1:1','Vertical 4:5','Vertical A4'])
    fields+=escolha('luz','Iluminação',['Luz diurna','Luz suave da manhã','Luz do fim de tarde','Luz noturna','Luz interna suave','Luz difusa'])
    fields+=escolha('composicao','Enquadramento e espaço para personagens',['Espaço livre no primeiro plano para dois personagens','Espaço livre no centro','Espaço livre à esquerda','Espaço livre à direita','Plano aberto com espaço para um grupo','Plano médio com espaço para dois personagens'])
    fields+=campo('detalhes','Outros detalhes (opcional)','')
    elementos=['Banco','Árvore','Caminho acessível','Flores','Grama','Arbustos','Jardim','Lago','Rio','Montanhas','Sol','Nuvens','Arco-íris','Pássaros','Borboletas','Mesa','Livros','Brinquedos','Casas','Escola']
    marcados={'Banco','Árvore','Caminho acessível'}
    opcoes_elementos='<fieldset class="cenario-elementos"><legend>Elementos do cenário</legend>'+''.join('<label><input type="checkbox" name="elementos" value="'+E(e)+'"'+(' checked' if e in marcados else '')+'> '+E(e)+'</label>' for e in elementos)+'</fieldset>'
    fields+='<script type="application/json" id="cenario-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    inicial='Crie um cenário para uma história de evangelização. Local: Pátio escolar acolhedor; tema da história: Solidariedade; público: Infância; faixa etária: 0 a 2 anos — Bebê; estilo visual: Aquarela; formato ou proporção: Horizontal 16:9; iluminação: Luz diurna; elementos do cenário: Banco, árvore e caminho acessível; enquadramento e espaço para personagens: Espaço livre no primeiro plano para dois personagens. Apresente também na conversa uma descrição textual do cenário, seus elementos, composição e iluminação. Gere a imagem sem pessoas, textos, marcas ou logotipos; mantenha uma composição acessível, coerente e adequada ao público. Ao final, pergunte se desejo gerar um PDF pronto para impressão, imagens PNG em alta resolução ou ambos e aguarde minha resposta. Apresente as opções: 1. PDF pronto para impressão; 2. Imagens PNG em alta resolução; 3. Ambos — PDF e PNG. Se a interface permitir, utilize opções de seleção única e um botão “Aprovar e gerar materiais”. Caso contrário, apresente as opções numeradas e peça que eu responda 1, 2 ou 3. Não simule controles clicáveis que não funcionem. Somente depois, gere os formatos escolhidos. Inclua todas as páginas necessárias; para PNG, entregue uma imagem por página e identifique a sequência. Use texto legível e bom contraste. Apresente links separados e identificados apenas para arquivos realmente criados. Se não puder gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com o material diagramado, pronto para salvar, abrir no navegador e imprimir. Não afirme que uma descrição ou um roteiro é um arquivo de mídia pronto. Escreva em português do Brasil.'
    botoes='<div class="acoes-prompt"><button type="button" data-copy="m6-cenario" aria-label="Copiar prompt personalizado de cenário">Copiar prompt</button>'+''.join(externo(n,LINKS[n],compacto=True) for n in ['Gemini','ChatGPT','Grok'])+'</div>'
    return '<p class="tag">Imagens</p><h3>Cenário para uma história</h3>'+p('Finalidade: criar um ambiente que apoie a história e deixe espaço adequado para a ação e os personagens.')+p('Ferramenta principal: Gemini. Alternativas: ChatGPT ou Grok, quando a geração de imagens estiver disponível, ou composição manual.')+lista(['Descreva o local, o público e os elementos necessários à história.','Revise o prompt atualizado e envie-o à ferramenta escolhida.','Confira a descrição e a imagem; peça ajustes para preservar espaço, legibilidade e coerência.'],True)+'<section class="formulario" aria-labelledby="cenario-form-titulo"><h4 id="cenario-form-titulo">Personalize o cenário</h4>'+p('As escolhas atualizam o prompt neste navegador. Use dados gerais; nada é enviado à IA pelo formulário.')+'<noscript><p>Ative o JavaScript para atualizar o prompt automaticamente; o texto inicial pode ser copiado e editado manualmente.</p></noscript><form id="cenario-form"><div class="form-grid">'+fields+'</div>'+opcoes_elementos+'</form><div class="comando"><h4>Prompt personalizado — Cenário para uma história</h4><pre class="prompt" id="m6-cenario">'+E(inicial)+'</pre>'+botoes+'</div></section><aside class="exemplo"><strong>Exemplo editorial</strong>'+p('Um pátio com árvore à esquerda, banco ao fundo e caminho amplo; o primeiro plano livre recebe os personagens da história.')+'</aside>'+'<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> O cenário corresponde às escolhas e é adequado ao público e ao tema? Confira se há espaço para as personagens e a ação, boa visibilidade e detalhes que apoiem a história sem excesso de estímulos.</p>'

def quadrinhos_personalizado():
    def campo(nome,rotulo,valor):
        return '<label for="quadrinhos-'+nome+'">'+E(rotulo)+'<input id="quadrinhos-'+nome+'" name="'+nome+'" type="text" maxlength="200" value="'+E(valor)+'"></label>'
    def escolha(nome,rotulo,opcoes,padrao=None):
        return '<label for="quadrinhos-'+nome+'">'+E(rotulo)+'<select id="quadrinhos-'+nome+'" name="'+nome+'">'+''.join('<option value="'+E(o)+'"'+(' selected' if o==padrao else '')+'>'+E(o)+'</option>' for o in opcoes)+'</select></label>'
    fields=campo('tema','Tema da história','Solidariedade')+campo('situacao','Situação ou conflito','Oferecer ajuda com respeito')
    fields+=escolha('publico','Público',['Infância','Juventude','Pais'])+escolha('faixa','Faixa etária',il.FAIXAS['Infância'],il.FAIXAS['Infância'][2])
    fields+=escolha('quantidade','Quantidade de quadrinhos',[str(n) for n in range(1,11)],'4')+escolha('por-pagina','Quadrinhos por página ou imagem',[str(n) for n in range(1,11)],'4')+escolha('estilo','Estilo visual',il.ESTILOS)
    fields+=campo('personagens','Personagens','Ana e Lucas, personagens fictícios')
    fields+=escolha('cenario','Cenário',['Pátio escolar acolhedor','Sala de aula','Biblioteca','Jardim florido','Parque arborizado','Praça','Casa','Centro espírita','Rua do bairro','Campo e colinas','Floresta','Praia','Montanhas','Fundo do mar','Paisagem espacial'])
    fields+=escolha('iluminacao','Iluminação',['Luz diurna','Luz suave da manhã','Luz do fim de tarde','Luz noturna','Luz interna suave','Luz difusa'])+campo('detalhes','Outros detalhes (opcional)','')
    elementos=['Árvore','Banco','Caminho acessível','Flores','Grama','Arbustos','Jardim','Lago','Rio','Montanhas','Sol','Nuvens','Arco-íris','Pássaros','Borboletas','Mesa','Livros','Brinquedos','Casas','Escola']
    marcados={'Árvore','Banco','Caminho acessível'}
    opcoes_elementos='<fieldset class="quadrinhos-elementos"><legend>Elementos do cenário</legend>'+''.join('<label><input type="checkbox" name="elementos-quadrinhos" value="'+E(e)+'"'+(' checked' if e in marcados else '')+'> '+E(e)+'</label>' for e in elementos)+'</fieldset>'
    faixas='<script type="application/json" id="quadrinhos-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    instrucoes='Crie uma história em quadrinhos com a quantidade total de quadros informada. Organize até a quantidade indicada de quadrinhos por página ou imagem, mantendo a ordem de leitura; a última pode conter menos quadros. Primeiro, apresente uma prévia textual de todos os balões de fala da história, na ordem dos quadros, informando para cada um o número do quadro e do balão, a ação, o personagem e a fala curta sugerida. Identifique essa visão geral como rascunho ainda não aprovado. Depois da prévia completa, inicie a aprovação individual pelo primeiro balão: reapresente apenas esse balão, pergunte se o usuário aprova a fala ou deseja alterá-la e aguarde sua resposta. Continue com um balão por vez, na ordem apresentada, sempre aguardando a aprovação individual antes de avançar. A apresentação da prévia não equivale à aprovação das falas. Se solicitar uma alteração, modifique somente esse balão, reapresente a fala alterada e aguarde sua aprovação individual antes de passar ao próximo. Preserve as falas já aprovadas, exceto se o usuário pedir para revisitá-las. Depois que cada balão tiver sido aprovado individualmente, apresente o roteiro completo com número, ação, enquadramento, personagens e falas aprovadas para cada quadro; peça uma confirmação final explícita, por exemplo, “Aprovo todas as falas”. Não gere o texto final, imagens ou arquivos antes dessa confirmação. Após a confirmação, apresente o texto final e produza a história visual usando exatamente as falas aprovadas e preservando as características dos personagens fictícios; use falas legíveis e, caso o texto na imagem saia incorreto, forneça os textos aprovados separadamente para inserção no editor. Não imponha uma moral pronta, não imite pessoas reais e não invente citações ou referências.\n\nApresente também na conversa uma descrição textual do cenário, seus elementos, composição e iluminação. Gere separadamente a imagem do cenário sem pessoas, textos, marcas ou logotipos; mantenha uma composição acessível, coerente e adequada ao público. Ao concluir a apresentação do conteúdo, solicite minha aprovação e apresente uma seção “Escolha o formato dos materiais”, informando a quantidade real de páginas prevista. Apresente três opções de seleção única: 1. PDF pronto para impressão — documento completo com todas as páginas identificadas; 2. PNG em alta resolução — uma imagem por página, numerada e identificada; 3. Ambos — PDF e PNG — conjunto completo nos dois formatos. Se a interface permitir controles funcionais, utilize opções de seleção única e um botão “Aprovar e gerar materiais”. Caso contrário, apresente as opções numeradas e peça que eu responda 1, 2 ou 3. Não simule controles clicáveis que não funcionem. Encerre essa etapa com: “Aguardarei sua aprovação e escolha antes de gerar os arquivos definitivos.” Aguarde minha resposta; somente após minha aprovação e escolha, prossiga com a geração. Somente depois, gere os formatos escolhidos. Inclua todas as páginas necessárias; para PNG, entregue uma imagem por página e identifique a sequência. Use texto legível e bom contraste. Apresente links separados e identificados apenas para arquivos realmente criados. Se não puder gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com o material diagramado, pronto para salvar, abrir no navegador e imprimir. Não afirme que uma descrição ou um roteiro é um arquivo de mídia pronto. Escreva em português do Brasil.'
    inicial='Dados para a história: tema: Solidariedade; situação ou conflito: Oferecer ajuda com respeito; público: Infância; faixa etária: 3 e 4 anos — Maternal; quantidade de quadrinhos: 4; quadrinhos por página ou imagem: 4; estilo visual: Aquarela; personagens: Ana e Lucas, personagens fictícios; cenário: Pátio escolar acolhedor; elementos do cenário: Árvore, banco e caminho acessível; iluminação: Luz diurna.\n\n'+instrucoes
    botoes='<div class="acoes-prompt"><button type="button" data-copy="m6-quadrinhos" aria-label="Copiar prompt personalizado de história em quadrinhos">Copiar prompt</button>'+''.join(externo(n,LINKS[n],compacto=True) for n in ['ChatGPT','Gemini','Grok'])+'</div>'
    return '<p class="tag">Quadrinhos</p><h3>História em quadrinhos</h3>'+p('Finalidade: criar uma narrativa visual que estimule o diálogo e a reflexão, com personagens e situações adequados ao público.')+p('Ferramenta principal: ChatGPT. Alternativas: Gemini ou Grok com geração de imagem disponível, ou desenho e montagem manuais.')+lista(['Escolha o público, o tema e a quantidade de quadros; descreva os personagens e o cenário.','Revise e copie o prompt para a ferramenta de sua escolha.','Confira a sequência, os personagens, as falas e o cenário; faça os ajustes necessários antes de usar.'],True)+'<section class="formulario" aria-labelledby="quadrinhos-titulo"><h4 id="quadrinhos-titulo">Personalize sua história em quadrinhos</h4>'+p('As escolhas atualizam o prompt neste navegador. Use personagens fictícios e dados gerais; nada é enviado à IA pelo formulário.')+'<noscript><p>Ative o JavaScript para atualizar o prompt automaticamente; o texto inicial pode ser copiado e editado manualmente.</p></noscript><form id="quadrinhos-form"><div class="form-grid">'+fields+'</div>'+opcoes_elementos+'</form>'+faixas+'<div class="comando"><h4>Prompt personalizado — História em quadrinhos</h4><pre class="prompt" id="m6-quadrinhos">'+E(inicial)+'</pre>'+botoes+'</div></section><aside class="exemplo"><strong>Exemplo editorial</strong>'+p('Uma criança deixa cair livros; outra oferece ajuda, espera a resposta e as duas conversam sobre como recolhê-los.')+'</aside>'+'<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> A sequência é clara e adequada ao público? As personagens mantêm suas características? Confira a legibilidade e a fidelidade às falas aprovadas, além das possibilidades de diálogo e reflexão.</p>'

def infografico_personalizado():
    def campo(nome,rotulo,valor=''):
        return '<label for="info-'+nome+'">'+E(rotulo)+'<input id="info-'+nome+'" name="'+nome+'" type="text" maxlength="200" value="'+E(valor)+'"></label>'
    def escolha(nome,rotulo,opcoes,outra=False,selecionado=None):
        opcoes_html=''.join('<option value="'+E(v)+'"'+(' selected' if v==selecionado else '')+'>'+E(v)+'</option>' for v in opcoes)
        if outra:opcoes_html+='<option value="outra">Outra</option>'
        resultado='<label for="info-'+nome+'">'+E(rotulo)+'<select id="info-'+nome+'" name="'+nome+'">'+opcoes_html+'</select></label>'
        if outra:resultado+='<label id="info-'+nome+'-outra-campo" for="info-'+nome+'-outra" hidden>Outra opção — '+E(rotulo)+'<input id="info-'+nome+'-outra" type="text" maxlength="200"></label>'
        return resultado
    fields=escolha('publico','Público',['Infância','Juventude','Pais'])+escolha('faixa','Faixa etária',il.FAIXAS['Infância'],selecionado=il.FAIXAS['Infância'][4])
    fields+=escolha('tema','Tema',info.TEMAS,True)+campo('subtema','Subtema (opcional)')+campo('objetivo','Objetivo (opcional)')
    fields+=escolha('tipo','Tipo de infográfico',info.TIPOS,True)+escolha('quantidade','Quantidade de informações',[str(n) for n in range(1,11)],selecionado='4')
    fields+=escolha('formato','Formato',info.FORMATOS,True)+escolha('estilo','Estilo visual',il.ESTILOS,True)
    fields+=escolha('personagens','Personagens',info.PERSONAGENS,True)+escolha('cenario','Cenário',info.CENARIOS,True)+escolha('iluminacao','Iluminação',info.ILUMINACOES,True)
    fields+=campo('fontes','Referências a consultar (opcional)')+campo('detalhes','Outros detalhes (opcional)')
    elementos='<fieldset class="info-elementos"><legend>Elementos do cenário (opcional)</legend>'+''.join('<label><input type="checkbox" name="info-elementos" value="'+E(e)+'"> '+E(e)+'</label>' for e in info.ELEMENTOS)+'</fieldset>'
    faixas='<script type="application/json" id="info-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    instrucoes='<script type="application/json" id="info-instrucoes">'+json.dumps(info.INSTRUCOES,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    inicial='Crie um infográfico para a Evangelização Espírita. Público: Infância; faixa etária: 7 e 8 anos — 1º Ciclo da Infância; tema: Caridade e solidariedade; tipo: Fluxograma; quantidade de informações: 4; formato: A4 vertical; estilo visual: Aquarela; personagens: Nenhum; cenário: Nenhum; iluminação: Nenhuma.\n\n'+info.INSTRUCOES
    acoes='<div class="acoes-prompt"><button type="button" data-copy="m6-infografico" aria-label="Copiar prompt personalizado de infográfico">Copiar prompt</button>'+''.join(externo(n,LINKS[n],compacto=True) for n in ['ChatGPT','Gemini','Grok'])+'</div>'
    return '<p class="tag">Infográficos</p><h3>Infográfico com fontes</h3>'+p('Finalidade: organizar visualmente ideias e informações sobre um tema, apoiando a conversa e a compreensão do grupo.')+p('Ferramenta principal: ChatGPT. Alternativas: Gemini ou Grok, quando os recursos necessários estiverem disponíveis, ou montagem manual.')+lista(['Escolha o público, o tema, a mensagem e as referências pertinentes.','Revise o prompt atualizado e envie-o à ferramenta escolhida.','Confira o roteiro e as fontes; revise o infográfico antes de apresentá-lo ou imprimi-lo.'],True)+'<section class="formulario" aria-labelledby="info-titulo"><h4 id="info-titulo">Personalize o infográfico</h4>'+p('As escolhas atualizam o prompt neste navegador. Informe dados gerais; nada é enviado à IA pelo formulário.')+'<noscript><p>Ative o JavaScript para atualizar o prompt automaticamente. Você pode copiar e editar o texto inicial.</p></noscript><form id="info-form"><div class="form-grid">'+fields+'</div>'+elementos+'</form>'+faixas+instrucoes+'<div class="comando"><h4>Prompt personalizado — Infográfico com fontes</h4><pre class="prompt" id="m6-infografico">'+E(inicial)+'</pre>'+acoes+'</div></section><aside class="exemplo"><strong>Exemplo editorial</strong>'+p('Para conversar sobre ajuda respeitosa: observar a necessidade, perguntar, ouvir a resposta e combinar como ajudar. As fontes usadas devem ser verificadas antes da aplicação.')+'</aside>'+'<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> As informações e fontes foram conferidas? O infográfico é claro, legível e adequado ao público? Confira se as relações podem ser compreendidas sem depender apenas das cores.</p>'

def apresentacao_personalizada():
    def campo(nome,rotulo,valor='',tipo='text',extra=''):
        return '<label for="apres-'+nome+'">'+E(rotulo)+'<input id="apres-'+nome+'" name="'+nome+'" type="'+tipo+'" value="'+E(valor)+'" '+extra+'></label>'
    def escolha(nome,rotulo,opcoes,padrao=None):
        return '<label for="apres-'+nome+'">'+E(rotulo)+'<select id="apres-'+nome+'" name="'+nome+'">'+''.join('<option value="'+E(o)+'"'+(' selected' if o==padrao else '')+'>'+E(o)+'</option>' for o in opcoes)+'</select></label>'
    fields=escolha('publico','Público',['Infância','Juventude','Pais'])+escolha('faixa','Faixa etária',il.FAIXAS['Infância'],il.FAIXAS['Infância'][4])
    fields+=campo('tema','Tema','Caridade no cotidiano',extra='maxlength="200"')+campo('subtema','Subtema (opcional)',extra='maxlength="200"')+campo('objetivo','Objetivo de aprendizagem (opcional)',extra='maxlength="200"')
    fields+=escolha('quantidade','Quantidade máxima de slides',[str(n) for n in range(1,21)],'5')
    fundos=['Fundo claro e discreto','Jardim florido','Natureza e folhas','Céu e nuvens','Campo e colinas','Floresta','Praia tranquila','Fundo do mar','Céu estrelado','Universo','Pátio escolar','Sala de aula','Formas geométricas','Aquarela suave','Papel com textura delicada']
    fields+=escolha('estilo','Estilo visual',il.ESTILOS)+escolha('fundo','Fundo temático',fundos)+campo('fontes','Referências a consultar (opcional)',extra='maxlength="200"')+campo('detalhes','Outros detalhes (opcional)',extra='maxlength="200"')
    faixas='<script type="application/json" id="apres-faixas">'+json.dumps(il.FAIXAS,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    instrucoes='<script type="application/json" id="apres-instrucoes">'+json.dumps(apres.INSTRUCOES,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    inicial='Dados para a apresentação: público: Infância; faixa etária: 7 e 8 anos — 1º Ciclo da Infância; tema: Caridade no cotidiano; quantidade de slides: 5; estilo visual: Aquarela; fundo temático: Fundo claro e discreto.\n\n'+apres.INSTRUCOES
    acoes='<div class="acoes-prompt"><button type="button" data-copy="m6-apresentacao" aria-label="Copiar prompt personalizado de apresentação">Copiar prompt</button>'+''.join(externo(n,'https://manus.im/pt-br/playbook/slide-generator' if n=='Manus' else LINKS[n],compacto=True) for n in ['NotebookLM','Manus','ChatGPT','Gemini','Grok'])+'</div>'
    return '<p class="tag">Slides</p><h3>Apresentação em slides</h3>'+p('Finalidade: criar uma apresentação visual que favoreça o diálogo e a compreensão do tema pelo público escolhido.')+p('Ferramenta principal: ChatGPT. Alternativas: Gemini ou Grok, quando os recursos estiverem disponíveis, ou montagem manual em um editor de apresentações.')+lista(['Escolha o público, o tema, o objetivo e a quantidade de slides.','Revise e copie o prompt para a ferramenta escolhida; confira o roteiro e as fontes.','Revise a apresentação e o infográfico, inclusive a legibilidade, antes de utilizar.'],True)+'<section class="formulario" aria-labelledby="apres-titulo"><h4 id="apres-titulo">Personalize a apresentação</h4>'+p('O formulário atualiza o prompt neste navegador. Informe apenas dados gerais; nada é enviado à IA. Se desejar usar um arquivo de referência, anexe-o diretamente na conversa com a ferramenta escolhida.')+'<noscript><p>Ative o JavaScript para atualizar o prompt automaticamente. O texto inicial pode ser copiado e editado.</p></noscript><form id="apres-form"><div class="form-grid">'+fields+'</div><fieldset class="apres-referencia-grupo"><legend>Deseja anexar arquivo de referência</legend><div class="apres-referencia-opcoes"><label for="apres-referencia"><input type="radio" id="apres-referencia" name="apres-anexar-referencia" value="sim"> Sim</label><label for="apres-referencia-nao"><input type="radio" id="apres-referencia-nao" name="apres-anexar-referencia" value="nao" checked> Não</label></div></fieldset></form>'+faixas+instrucoes+'<div class="comando"><h4>Prompt personalizado — Apresentação em slides</h4><pre class="prompt" id="m6-apresentacao">'+E(inicial)+'</pre>'+acoes+'</div></section><aside class="exemplo"><strong>Exemplo editorial</strong>'+p('Uma apresentação sobre ajuda respeitosa pode começar com uma situação cotidiana, ouvir as ideias do grupo, propor uma pergunta e concluir com uma possibilidade de ação.')+'</aside>'+'<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> As informações e fontes foram conferidas? Os slides são adequados ao público e favorecem o diálogo? Confira a sequência, o contraste e a leitura à distância.</p>'

def personalize_material():
    import personalize_material as pm
    def escolha(nome,rotulo,opcoes,valor=None):
        return '<label for="pm-'+nome+'">'+E(rotulo)+'<select id="pm-'+nome+'">'+''.join('<option value="'+E(v)+'"'+(' selected' if v==valor else '')+'>'+E(t)+'</option>' for v,t in opcoes)+'</select></label>'
    def selecao(nome,rotulo,opcoes,valor=None):return escolha(nome,rotulo,[(v,v) for v in opcoes],valor)
    def campo(nome,rotulo,valor='',obrigatorio=False):
        return '<label for="pm-'+nome+'">'+E(rotulo)+'<textarea id="pm-'+nome+'" maxlength="1500"'+(' required' if obrigatorio else '')+'>'+E(valor)+'</textarea></label>'
    def marca(nome,rotulo,checked=False):return '<label class="check"><input type="checkbox" id="pm-'+nome+'"'+(' checked' if checked else '')+'> '+E(rotulo)+'</label>'
    corpo=p('Escolha um material por vez. Comece pela categoria, selecione o tipo e ajuste os detalhes; a prévia do prompt acompanha suas escolhas.')
    corpo+='<noscript>'+p('Ative o JavaScript para usar as escolhas progressivas. Sem JavaScript, copie o prompt inicial abaixo e edite-o manualmente antes de enviá-lo à IA.')+'</noscript>'
    corpo+='<form id="pm-form" class="formulario" aria-label="Personalize seu material">'
    g=selecao('publico','Público',list(pm.FAIXAS),'Infância')+selecao('faixa','Faixa etária',pm.FAIXAS['Infância'],pm.INICIAL['faixa'])
    g+=escolha('participantes','Quantidade de participantes',[(str(n),str(n)) for n in range(5,21)],'12')+selecao('tema','Tema',pm.TEMAS,pm.TEMAS[0])
    g+='<div id="pm-tema-extra-grupo" hidden>'+campo('tema-extra','Qual é o tema?',obrigatorio=True)+'</div>'
    g+=campo('objetivo','Objetivo pedagógico',pm.INICIAL['objetivo'],True)+selecao('momento','Momento de utilização',pm.MOMENTOS,pm.INICIAL['momento'])
    corpo+=detalhe('1. Público e finalidade','<div class="form-grid">'+g+'</div>','pm-grupo').replace('<details ','<details open ',1)
    g=escolha('categoria','Categoria do material',[(v['id'],v['titulo']) for v in pm.CATEGORIAS],'historia')+escolha('tipo','Tipo de material',[(v['id'],v['titulo']) for v in pm.CATEGORIAS[0]['tipos']],'linear')
    g='<div class="form-grid">'+g+'</div>'
    for categoria in pm.CATEGORIAS:
        for tipo in categoria['tipos']:
            ativo=tipo['id']=='linear'
            g+='<fieldset id="pm-detalhes-'+tipo['id']+'"'+('' if ativo else ' hidden disabled')+'><legend>Detalhes — '+E(tipo['titulo'])+'</legend><div class="form-grid">'
            for c in tipo['campos']:
                id='pm-'+tipo['id']+'-'+c['nome']
                if c['tipo']=='checkbox':g+='<label class="check"><input id="'+id+'" type="checkbox"'+(' checked' if c['valor'] else '')+('' if ativo else ' disabled')+'> '+E(c['rotulo'])+'</label>'
                else:g+='<label for="'+id+'">'+E(c['rotulo'])+'<input id="'+id+'" type="'+c['tipo']+'" value="'+E(c['valor'])+'"'+(' min="'+str(c['min'])+'" max="'+str(c['max'])+'" step="1" required' if c['tipo']=='number' else ' maxlength="1000"')+('' if ativo else ' disabled')+'></label>'
            if not tipo['campos']:g+=p('A estrutura deste material será detalhada no prompt, conforme o público e o objetivo.')
            g+='</div></fieldset>'
    corpo+=detalhe('2. Material e detalhes',''+g,'pm-grupo').replace('<details ','<details open ',1)
    g=selecao('estilo','Estilo único',pm.ESTILOS,pm.ESTILOS[0])+selecao('paleta','Paleta',pm.PALETAS,pm.PALETAS[0])+selecao('formato','Formato',pm.FORMATOS,pm.FORMATOS[0])+selecao('cenario','Cenário',pm.CENARIOS,pm.CENARIOS[0])
    g+='<div id="pm-cenario-extra-grupo" hidden>'+campo('cenario-extra','Descreva o cenário',obrigatorio=True)+'</div>'
    g+=campo('personagens','Personagens e características visuais (opcional)')+campo('elementos','Elementos desejados (opcional)')+campo('evitar','Evitar na composição (opcional)')
    corpo+=detalhe('3. Aparência e continuidade visual','<div class="form-grid">'+g+'</div><p id="pm-formato-nota"></p>'+marca('continuidade','Preservar personagens, cenários e objetos entre imagens',True),'pm-grupo')
    g=''.join(marca('acesso-'+str(i),v) for i,v in enumerate(pm.ACESSIBILIDADE))
    g+='<div id="pm-silencio-grupo" hidden>'+marca('silencio','Alternativa silenciosa para a história sonorizada')+'</div>'+campo('acesso-extra','Outras necessidades de participação (opcional; sem diagnósticos)')
    corpo+=detalhe('4. Participação e acessibilidade',g+p('Bom contraste, texto legível e participação voluntária fazem parte de todas as propostas.'),'pm-grupo')
    g=escolha('conteudo','Modo de conteúdo',[('autoral','Criação autoral'),('literal','Citações literais de obra anexada')],'autoral')+campo('referencias','Referências bibliográficas e localização (opcional)')
    g+=marca('anexo-plano','Vou anexar o planejamento')+marca('anexo-imagem','Vou anexar uma imagem de referência')+marca('anexo-logo','Vou anexar uma logo original')
    g+='<p id="pm-fonte-nota"></p><div id="pm-livro-link" hidden>'+atalho_modelo('materiais/referencias/o-evangelho-segundo-o-espiritismo.pdf','Abrir O Evangelho segundo o Espiritismo em PDF (abre em nova aba)')+'</div>'
    corpo+=detalhe('5. Referências e anexos',g+p('Anexe os arquivos diretamente na conversa com a IA. Marcar uma opção não envia nem verifica arquivos.'),'pm-grupo')
    corpo+=detalhe('6. Revisão e prévia',campo('observacoes','Observações adicionais (opcional)')+p('Revise a prévia abaixo, copie o prompt e anexe as referências na ferramenta escolhida. A geração de arquivos depende dos recursos disponíveis nela.'),'pm-grupo')
    corpo+='</form><p id="pm-aviso" role="status" aria-live="polite"></p>'
    corpo+=prompt('pm-prompt',pm.prompt_inicial(),'Prompt personalizado — Seu material',ferramenta='ChatGPT',ferramentas_extras=('Gemini','Claude','Grok','Canva'))
    corpo+=p('As escolhas ficam somente em memória neste navegador; nada é enviado ou armazenado pelo formulário.')
    corpo+='<script type="application/json" id="pm-config">'+json.dumps(pm.CONFIG,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    return detalhe('Personalize seu material',corpo,'personalize-material')

def storyboard_personalizado(r,prefix):
    import storyboard as sb
    sid=prefix+'-storyboard'
    form_id=sid+'-form'
    def campo(nome,rotulo,valor='',tipo='text',extra=''):
        return '<label for="'+E(sid+'-'+nome)+'">'+E(rotulo)+'<input id="'+E(sid+'-'+nome)+'" name="'+E(nome)+'" type="'+E(tipo)+'" value="'+E(valor)+'" '+extra+'></label>'
    def area(nome,rotulo,valor='',extra=''):
        return '<label for="'+E(sid+'-'+nome)+'">'+E(rotulo)+'<textarea id="'+E(sid+'-'+nome)+'" name="'+E(nome)+'" '+extra+'>'+E(valor)+'</textarea></label>'
    def escolha(nome,rotulo,opcoes,padrao=None):
        return '<label for="'+E(sid+'-'+nome)+'">'+E(rotulo)+'<select id="'+E(sid+'-'+nome)+'" name="'+E(nome)+'">'+''.join('<option value="'+E(o)+'"'+(' selected' if o==padrao else '')+'>'+E(o)+'</option>' for o in opcoes)+'</select></label>'
    def outro(nome,rotulo,limite='400'):
        return '<label id="'+E(sid+'-'+nome+'-personalizado-grupo')+'" for="'+E(sid+'-'+nome+'-personalizado')+'" hidden>'+E(rotulo)+' (personalizado)<textarea id="'+E(sid+'-'+nome+'-personalizado')+'" maxlength="'+E(limite)+'"></textarea></label>'
    def personagem(linha,nome='',caracteristicas='',oculto=False):
        oculto_attr=' hidden' if oculto else ''
        return '<div class="storyboard-personagem-linha" data-storyboard-personagem="'+str(linha)+'"'+oculto_attr+'><h5>Personagem '+str(linha)+'</h5><label for="'+E(sid+'-personagem-'+str(linha)+'-nome')+'">Nome<input id="'+E(sid+'-personagem-'+str(linha)+'-nome')+'" data-storyboard-personagem-nome type="text" maxlength="120" value="'+E(nome)+'"></label><label for="'+E(sid+'-personagem-'+str(linha)+'-caracteristicas')+'">Características visuais e de continuidade<textarea id="'+E(sid+'-personagem-'+str(linha)+'-caracteristicas')+'" data-storyboard-personagem-caracteristicas maxlength="300">'+E(caracteristicas)+'</textarea></label></div>'
    def cena(linha,duracao='',quadro='',acao='',personagens='',enquadramento='',fala='',som='',transicao='',oculto=False):
        oculto_attr=' hidden' if oculto else ''
        base=sid+'-cena-'+str(linha)
        return '<div class="storyboard-cena-linha" data-storyboard-cena="'+str(linha)+'"'+oculto_attr+'><h5>Cena '+str(linha)+'</h5><div class="form-grid"><label for="'+E(base+'-duracao')+'">Duração (segundos)<input id="'+E(base+'-duracao')+'" data-storyboard-cena-duracao type="number" min="0.1" max="120" step="0.1" value="'+E(duracao)+'"></label><label for="'+E(base+'-quadro')+'">Quadro<input id="'+E(base+'-quadro')+'" data-storyboard-cena-quadro type="text" maxlength="180" value="'+E(quadro)+'"></label><label for="'+E(base+'-acao')+'">Ação<textarea id="'+E(base+'-acao')+'" data-storyboard-cena-acao maxlength="300">'+E(acao)+'</textarea></label><label for="'+E(base+'-personagens')+'">Personagens na cena<input id="'+E(base+'-personagens')+'" data-storyboard-cena-personagens type="text" maxlength="180" value="'+E(personagens)+'"></label><label for="'+E(base+'-enquadramento')+'">Enquadramento<input id="'+E(base+'-enquadramento')+'" data-storyboard-cena-enquadramento type="text" maxlength="180" value="'+E(enquadramento)+'"></label><label for="'+E(base+'-fala')+'">Fala (opcional)<textarea id="'+E(base+'-fala')+'" data-storyboard-cena-fala maxlength="240">'+E(fala)+'</textarea></label><label for="'+E(base+'-som')+'">Som (opcional)<input id="'+E(base+'-som')+'" data-storyboard-cena-som type="text" maxlength="180" value="'+E(som)+'"></label><label for="'+E(base+'-transicao')+'">Transição<input id="'+E(base+'-transicao')+'" data-storyboard-cena-transicao type="text" maxlength="180" value="'+E(transicao)+'"></label></div></div>'
    campos='<fieldset class="storyboard-informacoes"><legend>Informações gerais</legend><div class="form-grid">'+escolha('publico','Público',sb.PUBLICOS,'Infância')+'<label for="'+E(sid+'-faixa')+'">Faixa etária<select id="'+E(sid+'-faixa')+'" name="faixa">'+''.join('<option value="'+E(o)+'"'+(' selected' if o==sb.FAIXAS['Infância'][4] else '')+'>'+E(o)+'</option>' for o in sb.FAIXAS['Infância'])+'</select></label>'+campo('participantes','Quantidade de participantes','12','number','min="1" max="20" step="1"')+campo('tema','Tema','Caridade no cotidiano',extra='maxlength="200"')+area('objetivo','Objetivo pedagógico','Reconhecer atitudes de auxílio sem humilhar ninguém','maxlength="300"')+area('resumo','Resumo geral da história','Ana percebe livros no chão, oferece ajuda a Lucas e os dois recolhem juntos.','maxlength="400"')+campo('quantidade-cenas','Quantidade de cenas','4','number','min="4" max="20" step="1"')+campo('tempo-total','Tempo total (segundos)','15','number','min="5" max="120" step="1"')+escolha('formato','Formato ou proporção',sb.FORMATOS,sb.FORMATOS[0])+'</div></fieldset>'
    elementos_opcoes=sb.ELEMENTOS_CENARIO+['Outro (personalizado)']
    tecnica_opcoes=sb.TECNICAS+['Outro (personalizado)']
    paleta_detalhada_opcoes=sb.PALETAS_DETALHADAS+['Outro (personalizado)']
    campos+='<fieldset class="storyboard-cenario"><legend>Cenário e continuidade</legend><div class="form-grid">'+escolha('cenario','Cenário',sb.CENARIOS,sb.CENARIOS[0])+'<label id="'+E(sid+'-cenario-personalizado-grupo')+'" for="'+E(sid+'-cenario-personalizado')+'" hidden>Cenário personalizado<textarea id="'+E(sid+'-cenario-personalizado')+'" maxlength="300"></textarea></label>'+escolha('iluminacao','Iluminação',sb.ILUMINACOES,sb.ILUMINACOES[0])+escolha('paleta','Paleta',sb.PALETAS,sb.PALETAS[0])+escolha('perspectiva','Perspectiva e enquadramento',sb.PERSPECTIVAS,sb.PERSPECTIVAS[0])+escolha('elementos-cenario','Elementos recorrentes e posições',elementos_opcoes,sb.ELEMENTOS_CENARIO[0])+outro('elementos-cenario','Elementos recorrentes e posições')+area('detalhes-cenario','Outros detalhes do cenário (opcional)','','maxlength="400"')+'</div></fieldset>'
    campos+='<fieldset class="storyboard-estilo"><legend>Estilo visual único</legend><div class="form-grid">'+escolha('estilo','Estilo',sb.ESTILOS+['Outro (personalizado)'],sb.ESTILOS[1])+'<label id="'+E(sid+'-estilo-personalizado-grupo')+'" for="'+E(sid+'-estilo-personalizado')+'" hidden>Estilo personalizado<textarea id="'+E(sid+'-estilo-personalizado')+'" maxlength="300"></textarea></label>'+escolha('tecnica','Técnica, traço, textura e acabamento',tecnica_opcoes,sb.TECNICAS[0])+outro('tecnica','Técnica, traço, textura e acabamento')+escolha('paleta-estilo','Paleta detalhada (opcional)',paleta_detalhada_opcoes,sb.PALETAS_DETALHADAS[0])+outro('paleta-estilo','Paleta detalhada', '300')+area('evitar','Evitar na composição (opcional)','','maxlength="400"')+'</div><label class="check"><input id="'+E(sid+'-continuidade')+'" type="checkbox" checked> Preservar fisionomia, roupas, proporções, cenário, objetos, cores e estilo em todas as cenas</label></fieldset>'
    campos+='<fieldset class="storyboard-acessibilidade"><legend>Acessibilidade</legend><label class="check"><input type="checkbox" data-storyboard-acesso="Transcrição completa" checked> Incluir transcrição completa</label><label class="check"><input type="checkbox" data-storyboard-acesso="Legendas legíveis" checked> Incluir legendas legíveis</label><label class="check"><input type="checkbox" data-storyboard-acesso="Alternativa sem áudio" checked> Oferecer alternativa sem áudio</label><label class="check"><input type="checkbox" data-storyboard-acesso="Descrição acessível"> Incluir descrição acessível das imagens</label></fieldset>'
    quantidade_personagens=escolha('quantidade-personagens','Quantidade de personagens',[str(i) for i in range(1,6)],'2')
    personagens='<fieldset class="storyboard-personagens"><legend>Personagens e características</legend><div class="form-grid storyboard-personagens-controle">'+quantidade_personagens+'</div>'+personagem(1,'Ana','Menina fictícia; pele negra, cabelo cacheado preso, camiseta amarela, jardineira verde e tênis branco.')+personagem(2,'Lucas','Menino fictício; pele morena, cabelo castanho curto, camiseta verde, bermuda bege e tênis branco.')+''.join(personagem(i,'','',True) for i in range(3,6))+'</fieldset>'
    duracoes=[3,4,4,4]
    dados_cenas=[('Livros no chão','Livros espalhados; Ana e Lucas percebem a situação.','Ana e Lucas','Plano aberto','','Ambiente suave','Corte suave'),('Convite para ajudar','Ana se aproxima e oferece ajuda sem impor.','Ana e Lucas','Plano médio','Quer ajuda para recolher?','Voz acolhedora','Corte suave'),('Recolha conjunta','Os dois recolhem os livros juntos, preservando o cenário.','Ana e Lucas','Plano médio aberto','','Som ambiente leve','Transição suave'),('Agradecimento','Lucas agradece e os dois permanecem lado a lado.','Ana e Lucas','Plano médio','Obrigado!','Voz clara','Encerramento suave')]
    cenas='<details class="storyboard-detalhes-cenas"><summary>Detalhes por cena (opcional)</summary><p>Os tempos iniciais são distribuídos automaticamente. Edite-os se necessário e use o botão para redistribuir.</p><button type="button" data-storyboard-distribuir>Distribuir tempos igualmente</button><div data-storyboard-cenas>'+''.join(cena(i+1,duracoes[i] if i<4 else '',*(dados_cenas[i] if i<4 else ('','','','','','','')),oculto=i>3) for i in range(20))+'</div></details>'
    scripts='<script type="application/json" id="'+E(sid+'-faixas')+'">'+json.dumps(sb.FAIXAS,ensure_ascii=False).replace('<','\\u003c')+'</script><script type="application/json" id="'+E(sid+'-instrucoes')+'">'+json.dumps(sb.INSTRUCOES,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    formulario='<section class="formulario storyboard-formulario" aria-labelledby="'+E(sid+'-form-titulo')+'"><h4 id="'+E(sid+'-form-titulo')+'">Personalize a criação do storyboard</h4>'+p('As escolhas atualizam o prompt neste navegador. Nada é enviado à IA pelo formulário; use apenas dados fictícios e informações gerais.')+'<noscript><p>Ative o JavaScript para atualizar o prompt. Sem JavaScript, copie o prompt inicial e edite os campos manualmente.</p></noscript><form id="'+E(form_id)+'" data-storyboard-form data-storyboard-prompt="'+E(sid)+'" data-storyboard-prefix="'+E(prefix)+'">'+campos+personagens+cenas+'<p id="'+E(sid+'-aviso')+'" role="status" aria-live="polite"></p></form>'+scripts+'</section>'
    modal=dicas_storyboard(sid+'-dicas-storyboard')
    comando=prompt(sid,sb.PROMPT_INICIAL,'Criação de Storyboard',ferramentas_extras=('ChatGPT','Gemini','Claude'),link_extra=('https://www.brainstorm.academy/blog/storyboard','Saiba mais sobre Storyboard'),modal_extra=modal)
    finalidade='Finalidade: planejar visualmente um vídeo curto, organizando cenas, tempos, ações, falas e continuidade antes da produção.'
    titulo_storyboard='<div class="storyboard-titulo-referencia"><h3>Criação de Storyboard</h3>'+atalho_referencia_storyboard('https://vid8o.wordpress.com/wp-content/uploads/2010/10/storyboard-full.jpg','Abrir exemplo visual de storyboard (abre em nova aba)')+'</div>'
    return '<p class="tag">Vídeos</p>'+titulo_storyboard+p(finalidade)+p('Ferramenta principal: ChatGPT. Alternativas: Gemini ou Claude, ou planejamento manual em uma tabela de cenas.')+lista(['Defina público, objetivo, duração, personagens, cenário e estilo visual.','Preencha os detalhes das cenas e revise o prompt atualizado antes de enviá-lo à ferramenta escolhida.','Aguarde a aprovação do storyboard antes de criar o prompt para produção do vídeo.'],True)+formulario+comando+'<aside class="exemplo"><strong>Exemplo editorial / resultado de referência</strong>'+p('Storyboard editorial: plano aberto dos livros; plano médio com convite; mãos recolhendo; ambos lado a lado. Fala: “Quer ajuda?” e “Obrigado!”.')+'</aside><p class="orientacao-recurso personalize-recurso"><strong>Personalize:</strong> público, faixa etária, participantes, cenas, duração, personagens, cenário, estilo visual, continuidade e acessibilidade.</p><p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> Os tempos somam a duração total? O storyboard é compreensível sem áudio? Personagens, cenário e estilo permanecem coerentes em todas as cenas?</p>'

def personalizar_publico_modulo5(html_recurso,id,participantes=False):
    from publicos_modulo5 import FAIXAS,FAIXA_INICIAL,ORIENTACOES,PRIMEIRA_INFANCIA,COMUM,NOTA,base_sem_publico,contexto_inicial
    padrao=r'(<pre class="prompt" id="'+re.escape(id)+r'">)(.*?)(</pre>)'
    encontrado=re.search(padrao,html_recurso,re.S)
    if not encontrado:raise ValueError('Prompt não encontrado: '+id)
    base=base_sem_publico(html.unescape(encontrado.group(2)))
    dados={'base':base,'faixas':FAIXAS,'orientacoes':ORIENTACOES,'primeiraInfancia':PRIMEIRA_INFANCIA,'comum':COMUM}
    opcoes=''.join('<option value="'+E(faixa)+'"'+(' selected' if faixa==FAIXA_INICIAL else '')+'>'+E(faixa)+'</option>' for faixa in FAIXAS['Infância'])
    formulario='<form class="formulario" id="'+id+'-publico-form" data-publico-atividade="'+id+'" aria-labelledby="'+id+'-publico-titulo"><h4 id="'+id+'-publico-titulo">Escolha o público da atividade</h4><div class="form-grid"><label for="'+id+'-publico">Público<select id="'+id+'-publico"><option value="Infância">Infância</option><option value="Juventude">Juventude</option><option value="Pais">Pais</option></select></label><label for="'+id+'-faixa">Faixa etária<select id="'+id+'-faixa">'+opcoes+'</select></label></div>'+p('As escolhas atualizam apenas este prompt no navegador. Nada é enviado ou armazenado.')+'</form>'
    if participantes:
        quantidades=''.join('<option value="'+str(n)+'"'+(' selected' if n==12 else '')+'>'+str(n)+'</option>' for n in range(5,21))
        campo='<label for="'+id+'-participantes">Quantidade de participantes<select id="'+id+'-participantes">'+quantidades+'</select></label>'
        formulario=formulario.replace('</div>',campo+'</div>',1)
    formulario+='<noscript>'+p('Sem JavaScript, copie o texto inicial e edite manualmente o público, a faixa etária'+(', a quantidade de participantes (de 5 a 20)' if participantes else '')+' e as orientações de adequação antes de enviá-lo à IA.')+'</noscript>'
    formulario+=p(NOTA)+'<script type="application/json" id="'+id+'-publico-dados">'+json.dumps(dados,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    return html_recurso[:encontrado.start()]+formulario+encontrado.group(1)+E(contexto_inicial(base))+encontrado.group(3)+html_recurso[encontrado.end():]

def recursos_criativos_modulo5(extra=None):
    from recursos_criativos_modulo5 import RECURSOS
    cards=''
    for recurso in RECURSOS:
        corpo=p('Finalidade: '+recurso['finalidade'])
        corpo+=p('Materiais: '+recurso['materiais'])+p('Tempo: '+recurso['tempo'])
        corpo+=p('Ferramenta principal: ChatGPT. Alternativas: Gemini ou Claude.')
        corpo+='<h4>Como preparar e aplicar</h4>'+lista(recurso['passos'],True)
        if recurso.get('locais'):
            corpo+='<div class="tabela-rolagem"><table><caption>Locais de descoberta — associações pedagógicas</caption><thead><tr><th scope="col">Coordenada</th><th scope="col">Paisagem</th><th scope="col">Virtude</th></tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+E(celula)+'</td>' for celula in linha)+'</tr>' for linha in recurso['locais'])+'</tbody></table></div>'
        comando=prompt('m5-'+recurso['id'],recurso['prompt'],recurso['titulo'],ferramenta='ChatGPT',ferramentas_extras=('Gemini','Claude'))
        if recurso.get('pdf'):
            comando=comando.replace('</div></div>',atalho_modelo(recurso['pdf'],'Abrir O Evangelho segundo o Espiritismo em PDF (abre em nova aba)')+'</div></div>',1)
        corpo+=comando
        corpo+='<aside class="exemplo"><strong>Exemplo autoral de aplicação</strong>'+p(recurso['exemplo'])+'</aside>'
        corpo+='<p class="orientacao-recurso"><strong>Adaptação:</strong> '+E(recurso['adaptacao'])+'</p>'
        corpo+='<p class="orientacao-recurso revisao-recurso"><strong>Revisão:</strong> '+E(recurso['revisao'])+'</p>'
        cards+=detalhe(recurso['titulo'],personalizar_publico_modulo5(corpo,'m5-'+recurso['id'],participantes=recurso.get('participantes',False)),'recurso-criativo')
        if extra and recurso['id']=='historia-caminhos':
            cards+=detalhe(extra['titulo'],recurso_html(extra,'m5'))
    return cards

def recurso_html(r,prefix='r'):
    if prefix=='m4':
        from planejamento_modulo4 import ATIVIDADES
        if r['id'] in ATIVIDADES:
            return ATIVIDADES[r['id']].replace('</div></div>',atalho_modelo()+'</div></div>',1)
    if prefix=='m5':
        from atividades_modulo5 import ATIVIDADES
        if r['id'] in ATIVIDADES:
            nomes=('Gemini','Canva') if r['id']=='cards' else ('Gemini','Claude')
            extras=''.join(externo(nome,LINKS[nome],compacto=True) for nome in nomes)
            corpo=ATIVIDADES[r['id']].replace('</div></div>',extras+'</div></div>',1)
            return personalizar_publico_modulo5(corpo,'m5-'+r['id'])
    if r['id']=='carta' and prefix=='m5':
        from papel_carta import HTML
        extras=''.join(externo(nome,LINKS[nome],compacto=True) for nome in ('Gemini','Claude'))
        return HTML.replace('ChatGPT</span></a></div>','ChatGPT</span></a>'+extras+'</div>',1)
    if r['id']=='storyboard' and prefix in ('m7','g7'):return storyboard_personalizado(r,prefix)
    if r['id']=='imagem' and prefix=='m6':return ilustracao_personalizada()
    if r['id']=='personagem' and prefix=='m6':return personagem_personalizado()
    if r['id']=='cenario' and prefix=='m6':return cenario_personalizado()
    if r['id']=='quadrinhos' and prefix=='m6':return quadrinhos_personalizado()
    if r['id']=='infografico' and prefix=='m6':return infografico_personalizado()
    if r['id']=='slides' and prefix=='m6':return apresentacao_personalizada()
    ferramenta_atalho={'editar':'Gemini','pesquisa':'Perplexity','estudo':'NotebookLM','texto-voz':'ChatGPT' if prefix=='m7' else None,'audio':'ElevenLabs' if prefix=='m7' else None,'animacao-storyboard':'Flow'}.get(r['id'])
    orientacoes=p('Personalize: '+r['campos']+'.')+p('Revisão: '+r['revisao'])
    if r['id'] in ('editar','pesquisa','estudo','audio','texto-voz','podcast','musica','colorir','storyboard','animacao-storyboard','video'):
        orientacoes=''.join('<p class="orientacao-recurso '+classe+'"><strong>'+rotulo+':</strong> '+E(texto)+'</p>' for rotulo,texto,classe in [('Personalize',r['campos']+'.','personalize-recurso'),('Revisão',r['revisao'],'revisao-recurso')])
    texto_sugerido='Qual o verdadeiro sentido da palavra caridade, como a entendia Jesus?\n“Benevolência para com todos, indulgência para as imperfeições\ndos outros, perdão das ofensas.”'
    descricao_musical='Canção infantil autoral em português do Brasil, alegre, acolhedora e educativa, sobre ouvir antes de ajudar e praticar a caridade com respeito. Estilo acústico leve, com violão, palmas suaves, percussão discreta e melodia fácil de cantar em grupo. Voz clara e acolhedora, sem imitar artistas ou vozes reais. Andamento moderado, aproximadamente 90–100 BPM. Duração total máxima de 60 segundos, incluindo introdução e encerramento. Não acrescentar versos, repetições ou solos instrumentais além da letra abaixo.\n\n[Verso 1]\nAntes de ajudar, vou perguntar:\n“Como você quer que eu possa colaborar?”\nCom carinho e atenção,\nRespeito a sua decisão.\n\n[Refrão]\nOuvir, cuidar, compartilhar,\nA caridade começa ao perguntar.\n\n[Verso 2]\nUm gesto pequeno pode transformar:\nUma palavra, um sorriso, um olhar.\nAjudar sem constranger,\nCaminhar junto é aprender.\n\n[Refrão final]\nOuvir, cuidar, compartilhar,\nA caridade começa ao perguntar.\n\nUse exatamente esta letra. Confira a duração real, a clareza da voz e a licença de uso antes de divulgar.'
    atalhos_colorir=('ChatGPT','Gemini','Claude') if prefix=='m5' and r['id']=='colorir' else ()
    modal_dicas=dicas_storyboard(prefix+'-dicas-storyboard') if r['id']=='storyboard' and prefix in ('m7','g7') else dicas_historia_narrada(prefix+'-dicas-audio') if r['id']=='audio' and prefix in ('m7','g7') else dicas_cancao_educativa(prefix+'-dicas-musica') if r['id']=='musica' and prefix in ('m7','g7') else dicas_video_referencia(prefix+'-dicas-video-referencia') if r['id']=='video' and prefix in ('m7','g7') else None
    comando=prompt(prefix+'-'+r['id'],r['prompt'],'Prompt para alterar um elemento da imagem' if r['id']=='editar' else r['titulo'],ferramenta=None if prefix=='m7' and r['id']=='texto-voz' else ferramenta_atalho,ferramentas_extras=('CapCut','ElevenLabs','Suno','NotebookLM') if prefix=='m7' and r['id']=='texto-voz' else ('NotebookLM','ElevenLabs','Suno') if prefix=='m7' and r['id']=='podcast' else ('Suno','NotebookLM') if prefix=='m7' and r['id']=='audio' else ('Google Flow Music','Gemini','ElevenLabs','Suno','Udio') if prefix=='m7' and r['id']=='musica' else ('ChatGPT','Gemini','Claude') if r['id']=='storyboard' else ('CapCut','Canva') if r['id']=='animacao-storyboard' else ('Google Vids','Flow','Every Pixel','VidoGrid') if r['id']=='video' else atalhos_colorir,arquivo='questao886' if r['id']=='estudo' else None,copiar_questao=r['id']=='estudo' and prefix=='m3',botao_texto=('texto-voz-sugerido',texto_sugerido) if prefix=='m7' and r['id']=='texto-voz' else ('musica-descricao',descricao_musical,'clave') if prefix=='m7' and r['id']=='musica' else None,botao_antes_de='Suno' if prefix=='m7' and r['id']=='musica' else None,link_extra=('https://www.brainstorm.academy/blog/storyboard','Saiba mais sobre Storyboard') if r['id']=='storyboard' else ('https://www.youtube.com/watch?v=PavSi1gPxU0&t=391s','Assistir ao vídeo de referência sobre storyboard') if r['id']=='video' else None,modal_extra=modal_dicas,mostrar_prompt=r['id']!='video',mostrar_copiar=r['id']!='video')
    if r['id']=='animacao-storyboard':comando=''
    if r['id']=='video':comando=comando.replace('</div>',botao_copiar_video_exemplo(prefix+'-'+r['id']+'-texto-video',c.ANIMACAO_STORYBOARD_VIDEO_TEXTO)+'</div>',1)
    if prefix=='m7' and r['id']=='texto-voz':
        comando=comando.replace('href="'+LINKS['ElevenLabs']+'"','href="https://elevenlabs.io/app/speech-synthesis/text-to-speech"',1)
    finalidades={'audio':'Finalidade: criar uma narrativa curta que favoreça a escuta e a reflexão sobre ajuda respeitosa, com áudio de até 1 minuto e transcrição.','texto-voz':'Finalidade: transformar um texto aprovado em voz clara, com transcrição e revisão de duração.','podcast':'Finalidade: criar um podcast educativo dialogado, com roteiro aprovado, falas alternadas e duração máxima de 1 minuto.','musica':'Finalidade: criar uma canção educativa autoral, com letra aprovada, melodia compreensível e duração máxima de 1 minuto.','editar':'Finalidade: editar uma imagem com mudanças específicas, preservando as demais características.','pesquisa':'Finalidade: localizar uma passagem doutrinária e conferir sua identificação e seu contexto na obra original.','estudo':'Finalidade: elaborar uma síntese fundamentada no trecho autorizado, distinguindo as ideias da obra das sugestões pedagógicas e conferindo as evidências.','colorir':'Finalidade: criar uma história ilustrada em três cenas, com contornos simples para colorir, legendas editáveis e espaço para a criança responder ou desenhar.','storyboard':'Finalidade: planejar visualmente um vídeo curto, organizando cenas, tempos, ações, falas e continuidade antes da produção.'}
    finalidade=finalidades.get(r['id'],'Finalidade: '+r['exemplo'])
    if r['id']=='animacao-storyboard':finalidade='Finalidade: enviar à IA escolhida o storyboard aprovado na atividade anterior e transformá-lo em um plano de animação coerente, acessível e pronto para produção.'
    if r['id']=='video':finalidade='Finalidade: usar o mesmo storyboard aprovado na atividade anterior e imagens autorizadas para orientar a produção de um vídeo coerente, acessível e revisado.'
    ferramentas_video=ferramentas_video_storyboard(prefix+'-'+r['id']) if r['id']=='animacao-storyboard' else ''
    titulo_ferramentas_video='<h4 class="titulo-ferramentas-video">Ferramentas para criação de vídeo</h4>' if r['id']=='video' else ''
    referencia_video=imagens_video_referencia(prefix) if r['id']=='video' else ''
    body=referencia_video+'<p class="tag">'+E(r['categoria'])+'</p><h3>'+E(r['titulo'])+'</h3>'+p(finalidade)+p('Ferramenta principal: '+r['ferramenta']+'. Alternativas: '+r['alternativas']+'.')+lista(r['passos'],True)+ferramentas_video+titulo_ferramentas_video+comando+'<aside class="exemplo"><strong>Exemplo editorial / resultado de referência</strong>'+p(r['exemplo'])+'</aside>'+orientacoes
    return body
def modulo8_orientativo():
    """Apresentação exclusiva da oficina; não altera o módulo 8 do guia."""
    icones=(
        '<path d="M12 3 4 7v5c0 5 3.3 8 8 9 4.7-1 8-4 8-9V7l-8-4Z"/><path d="m9 12 2 2 4-4"/>',
        '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
        '<circle cx="12" cy="8" r="3"/><path d="M5 21v-2a7 7 0 0 1 14 0v2M4 12l-2 2 2 2m16-4 2 2-2 2"/>',
        '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8" cy="10" r="2"/><path d="m5 17 5-5 3 3 2-2 4 4"/>',
        '<path d="M12 5c-3-2-6-2-10-1v15c4-1 7-1 10 1 3-2 6-2 10-1V4c-4-1-7-1-10 1ZM12 5v15"/>',
        '<path d="M12 3a9 9 0 1 0 9 9"/><path d="M12 7v5l3 2M16 3h5v5"/>',
        '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c-3 3-4 6-4 9s1 6 4 9m0-18c3 3 4 6 4 9s-1 6-4 9"/>',
        '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 4v3"/>',
        '<path d="M3 6h18M5 6v14h14V6M9 3h6M9 11h6m-6 4h4"/>',
        '<path d="M6 3h9l4 4v14H6zM15 3v5h4M9 12h7m-7 4h7"/>',
    )
    def icone(i):
        return '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+icones[i]+'</svg>'
    def secao(identificador,titulo,corpo,classe=''):
        return '<section class="m8-secao'+(' '+classe if classe else '')+'" id="'+identificador+'" aria-labelledby="'+identificador+'-titulo"><h3 id="'+identificador+'-titulo">'+E(titulo)+'</h3>'+corpo+'</section>'
    body='<p class="tag">Módulo 08 • 10 min presenciais</p><h2 tabindex="-1">'+E(m8.TITULO)+'</h2><p class="objetivo"><strong>Objetivo:</strong> '+E(m8.OBJETIVO)+'</p>'
    body+=secao('m8-principios','Princípios fundamentais','<div class="conceito">'+p(m8.INTRODUCAO)+'</div>')
    eixos=''.join('<article class="m8-eixo"><span class="m8-icone">'+icone(i)+'</span><h4>'+E(titulo)+'</h4>'+p(descricao)+'<p><strong>Orientação:</strong> '+E(orientacao)+'</p><p><strong>Na evangelização:</strong> '+E(cuidado)+'</p></article>' for i,(titulo,descricao,orientacao,cuidado) in enumerate(m8.EIXOS))
    body+=secao('m8-eixos','Os dez eixos do uso responsável','<div class="m8-grade">'+eixos+'</div>')
    comparativo=''.join('<div class="m8-condutas m8-condutas--'+classe+'"><h4><span aria-hidden="true">'+simbolo+'</span> '+titulo+'</h4>'+lista(itens)+'</div>' for classe,simbolo,titulo,itens in [('pratique','✓','Pratique',m8.PRATIQUE),('evite','!','Evite',m8.EVITE)])
    body+=secao('m8-boas-praticas','Boas práticas e o que deve ser evitado','<div class="m8-comparativo">'+comparativo+'</div>')
    rotulos={'lei':'Legislação vigente','orientacao':'Orientação de autoridade competente','projeto':'Projeto de lei — não vigente'}
    leis=''
    for ref in m8.REFERENCIAS_LEGAIS:
        leis+='<details class="m8-lei m8-lei--'+E(ref['tipo'])+'"><summary><span>'+E(ref['nome'])+'</span><span class="m8-status">'+E(rotulos[ref['tipo']])+'</span></summary><div class="m8-lei-conteudo"><p><strong>Finalidade:</strong> '+E(ref['finalidade'])+'</p><p><strong>Na evangelização:</strong> '+E(ref['aplicacao'])+'</p><p><strong>Orientação prática:</strong> '+E(ref['orientacao'])+'</p><p>'+externo('Consultar fonte oficial',ref['url'])+'</p></div></details>'
    leis+='<p class="m8-nota"><strong>Boas práticas recomendadas:</strong> complementam a leitura das fontes oficiais e não são apresentadas aqui como novas obrigações legais.</p>'
    leis+='<p class="m8-revisao">Última revisão legislativa: <time datetime="2026-12-27">'+E(m8.REVISAO_LEGISLATIVA)+'</time>. Confira a tramitação e os textos oficiais antes de reutilizar estas informações.</p>'
    body+=secao('m8-legislacao','Legislação brasileira',leis)
    dimensoes=''.join('<article class="m8-dimensao"><h4>'+E(titulo)+'</h4>'+lista(itens)+'</article>' for titulo,itens in m8.DIMENSOES)
    body+=secao('m8-etica-espirita','Ética na evangelização espírita','<div class="m8-grade m8-grade--duas">'+dimensoes+'</div>')
    recursos=''.join('<article class="m8-recurso"><h4>'+E(titulo)+'</h4>'+p(cuidado)+'</article>' for titulo,cuidado in m8.RECURSOS)
    body+=secao('m8-recursos','Cuidados por tipo de recurso produzido','<div class="m8-grade m8-grade--duas">'+recursos+'</div>')
    body+=secao('m8-regras','As dez regras de ouro','<div class="m8-destaque-regras">'+lista(m8.REGRAS,True)+'</div>')
    fluxo='<ol class="m8-fluxo">'+''.join('<li><span class="m8-fluxo-numero" aria-hidden="true">'+str(i)+'</span><span>'+E(passo)+'</span></li>' for i,passo in enumerate(m8.FLUXO,1))+'</ol>'
    body+=secao('m8-fluxo','Fluxo de utilização responsável',fluxo)
    fontes='<ul class="m8-fontes">'+''.join('<li>'+externo(nome,url)+'</li>' for nome,url in m8.FONTES)+'</ul>'
    body+=secao('m8-fontes','Fontes oficiais e referências',fontes)
    encerramento='<div class="m8-encerramento"><h4>A tecnologia a serviço da educação e do bem</h4><p>A Inteligência Artificial amplia nossas possibilidades de aprender, criar e compartilhar. A ética orienta nossas escolhas, o conhecimento fundamenta nossas ações e o amor dá sentido à nossa tarefa.</p><p class="m8-mensagem">A IA é uma ferramenta. O evangelizador é o mediador. O ser humano é a finalidade.</p></div>'
    body+=secao('m8-encerramento','Encerramento da oficina',encerramento)
    facilitador=lista([tempo+' — '+orientacao for tempo,orientacao in m8.FACILITADOR],True)
    body+=detalhe('Orientação exclusiva ao facilitador — distribuição do tempo',facilitador,'facilitador')
    return '<div class="modulo-grupo etapa" id="modulo-8" data-etapa><section class="panel">'+body+'</section>'+continuar_trilha(8,'m8')+'</div>'

def modulo(m,guia=False):
    n=m['n']; base=('g' if guia else 'm')+str(n)
    if n==8 and not guia:return modulo8_orientativo()
    body=f'<p class="tag">Módulo {n:02} • {m["tempo"]} min presenciais</p><h2 tabindex="-1">{E(m["titulo"])}</h2><p class="objetivo"><strong>Objetivo:</strong> {E(m["objetivo"])}</p>'
    if n==1:body+=historico_ia(base)
    body+=f'<div class="conceito"><h3>Conhecimentos essenciais</h3>{p(m["conceito"])}</div>'
    ferramentas_modulo='<h3>Ferramentas recomendadas</h3>'+ferramentas(m['ferramentas'])
    if n==1 and not guia:ferramentas_modulo+='<p class="comparar-ferramentas"><a class="btn" href="guia-pratico.html#ferramentas">Comparar as sete ferramentas</a></p>'
    if n==1:ferramentas_modulo+=plataformas_allinone(base+'-allinone')+catalogos(base+'-catalogos')
    body+=detalhe('Conheça algumas ferramentas de IA',ferramentas_modulo) if n==1 and not guia else ferramentas_modulo
    body+=detalhe('Demonstração do facilitador',p(m['demo']),'demonstracao')
    body+='<section class="pratica"><h3>Atividade prática presencial</h3>'+lista(m['pratica'],True)+'</section>'
    if n==4:body+=detalhe('Etapas da Mediação Dialógica',p(c.CONCEITO_MEDIACAO)+''.join('<h4>'+E(t)+'</h4>'+p(s) for t,s in c.ETAPAS_MEDIACAO),'etapas-mediacao')
    from planejamento_modulo4 import PRINCIPAL
    body+=prompt(base+'-principal',PRINCIPAL if n==4 and not guia else m['prompt'],'Prompt principal — '+m['titulo']+(' (Testando as opções)' if n==1 and not guia else ''),ferramenta='Gemini' if n==6 and not guia else None,ferramentas_extras=(('ChatGPT','Claude','Gemini') if n==1 else ('ChatGPT','Gemini','Claude')) if n in (1,4) and not guia else ('ChatGPT','Claude') if n==2 and not guia else ('Perplexity','NotebookLM') if n==3 and not guia else ('ChatGPT','Gemini','Claude','Grok','Canva') if n==5 and not guia else (),modelos=1 if n==4 and not guia else 0)
    if n==1 and guia:body+=quadro()
    if n==2:
        def prompt_m2(id,texto,titulo):
            explicacoes={'Genérico':'Informa apenas o que criar e o tema.','Contextualizado':'Acrescenta para quem, em quanto tempo e com quais materiais.','Estruturado':'Define também o objetivo, a organização da resposta e os cuidados necessários.','Refinamento de uma resposta':'Pede uma mudança específica em um resultado já produzido, preservando o que está adequado.'}
            return prompt(id,texto,titulo,ferramentas_extras=('ChatGPT','Claude') if not guia else (),modelos=1 if id==base+'-refinado' and not guia else 0).replace('</h4>','</h4>'+p(explicacoes[titulo]),1)
        body+=(construtor() if guia else '')+detalhe('Quatro exemplos para comparar',p('Compare os três primeiros pedidos sobre a mesma atividade. Depois, use o quarto para revisar a resposta obtida.')+prompt_m2(base+'-generico','Crie uma atividade sobre caridade. Use português do Brasil.','Genérico')+prompt_m2(base+'-contexto','Proponha atividade sobre caridade para 12 crianças de 7 a 9 anos em 15 minutos, com papel e lápis. Use português do Brasil.','Contextualizado')+prompt_m2(base+'-estruturado',m['prompt'],'Estruturado')+prompt_m2(base+'-refinado','Revise a atividade que colarei abaixo. Se o texto não estiver presente, solicite-o e aguarde. Preserve o tema, o objetivo, o público e a duração. Substitua a exigência de resposta escrita por participação oral ou desenho. Apresente a atividade revisada e explique brevemente o ajuste. Não acrescente citações. Use português do Brasil.','Refinamento de uma resposta'))
    if n==2 and not guia:body+=detalhe('Construindo seu prompt',construtor(atalhos=True))
    if n==3:body+=referencias_estudo(base)
    if n==4:
        body+=('<p><a class="btn acao-modelo" href="materiais/referencias/modelo.pdf">Abrir o modelo pedagógico original (PDF)</a></p>' if guia else '')+formulario(guia)+detalhe('Revisão pedagógica, avaliação e replanejamento',lista(c.REVISAO_PLANEJAMENTO)+checklist(base+'-doutrina',c.CHECKLIST_PLANEJAMENTO),'revisao-planejamento')
    if n==6 and guia:body+=visual()
    if n==7:
        tutoriais_audio=''
        tutoriais_visuais=''
        if not guia:
            audios=[next(r for r in c.RECURSOS if r['id']==id) for id in ('texto-voz','podcast','audio','musica')]
            tutoriais_audio=detalhe('Tutoriais e prompts para criação com áudio',''.join(detalhe(r['titulo'],recurso_html(r,base)) for r in audios))
            visuais=[next(r for r in c.RECURSOS if r['id']==id) for id in ('storyboard','animacao-storyboard','video')]
            tutoriais_visuais=detalhe('Tutoriais e prompts para criação com imagens e vídeos',''.join(detalhe(r['titulo'],recurso_html(r,base)) for r in visuais))
        if guia:body+=midia(tutoriais_audio)
    if n==8:body+=detalhe('Estudo de caso fictício e comentário',p('Um evangelizador envia fotos e relatos identificáveis de crianças, pede imitação da voz de uma pessoa real, aceita uma citação sem localizar a obra e publica uma imagem com estereótipos. Quais riscos aparecem? O que precisa corrigir?')+p(m['exemplo']))+checklist(base+'-etica')
    exemplo=p(m['exemplo'])
    if n==2:
        for termo in ['Genérico','Contextualizado','Estruturado','Refinado']:
            exemplo=exemplo.replace(termo+':','<strong class="tipo-prompt">'+termo+'</strong>:',1)
    revisao=p(m['revisao'])
    if n in (2,3):revisao='<p class="orientacao-recurso revisao-recurso"><strong>'+E(m['revisao'])+'</strong></p>'
    exemplo_revisao=detalhe('Exemplo e critérios de revisão','<aside class="exemplo">'+exemplo+'</aside>'+revisao)
    if n==7 and not guia:body+=exemplo_revisao+midia(tutoriais_audio,tutoriais_visuais)
    complementares=''
    if m['recursos'] and (guia or n!=2):
        recursos=[r for r in c.RECURSOS if r['id'] in m['recursos'] and (guia or n!=6 or r['id']!='editar') and (guia or n!=5 or r['id']!='carta-juvenil')]
        tutoriais=''
        for r in recursos:
            if base=='m5' and r['id']=='colorir':
                continue
            tutoriais+=detalhe('Análise crítica do planejamento elaborado' if base=='m4' and r['id']=='revisao' else 'Perguntas que abrem diálogo e interação do grupo' if base=='m4' and r['id']=='perguntas' else 'Papel de carta A4' if base=='m5' and r['id']=='carta' else 'História em quadrinhos' if base=='m6' and r['id']=='quadrinhos' else 'Apresentação em slides' if base=='m6' and r['id']=='slides' else r['titulo'],recurso_html(r,base))
            if base=='m5' and r['id']=='historia':
                colorir=next(recurso for recurso in c.RECURSOS if recurso['id']=='colorir')
                tutoriais+=recursos_criativos_modulo5(colorir)
        if n==2:tutoriais=visual()+tutoriais
        if n==7 and not guia:
            grupos=[]
            for titulo,ids in grupos:
                itens=[next(r for r in recursos if r['id']==id) for id in ids]
                complementares+=detalhe(titulo,''.join(detalhe(r['titulo'],recurso_html(r,base)) for r in itens))
        else:
            complementares=detalhe('Tutoriais e prompts complementares por finalidade',tutoriais)
    if n==6 and not guia:
        editar=next(r for r in c.RECURSOS if r['id']=='editar')
        conteudo_editar=recurso_html(editar,base).replace('</p><h3>','</p>'+visual()+'<h3>',1)
        atividade=detalhe('Tutoriais e prompts complementares por finalidade',detalhe(editar['titulo'],conteudo_editar)+tutoriais)
        body+=atividade
    else:
        body+=(exemplo_revisao if n!=4 and not (n==7 and not guia) else '')+complementares
        if n==5 and not guia:body+=personalize_material()
    body+='<aside class="atencao"><strong>Se houver limitação técnica</strong>'+p(m['alternativa'])+'</aside><p class="orientacao-recurso sintese-aprendizado"><strong>Síntese:</strong> '+E(m['sintese'])+'</p>'+detalhe('Orientação exclusiva ao facilitador — distribuição do tempo',p(m['facilitador']),'facilitador')
    return f'<div class="modulo-grupo'+(' etapa' if not guia else '')+f'" id="{"guia" if guia else "modulo"}-{n}"'+(' data-etapa' if not guia else '')+'><section class="panel'+(' tutorial' if guia else '')+'">'+body+'</section>'+continuar_trilha(n,base)+'</div>'
def cronograma():
    rows='';elapsed=0
    for m in c.MODULOS:
        if m['n']==5:
            rows+=f'<tr><th scope="row">Intervalo</th><td>{elapsed}–{elapsed+15} min</td><td>15 min</td></tr>';elapsed+=15
        titulo=m8.TITULO if m['n']==8 else m['titulo']
        rows+=f'<tr><th scope="row"><a href="#modulo-{m["n"]}">{m["n"]:02} — {E(titulo)}</a></th><td>{elapsed}–{elapsed+m["tempo"]} min</td><td>{m["tempo"]} min</td></tr>';elapsed+=m['tempo']
    return detalhe('Cronograma presencial — 180 minutos','<div class="tabela-rolagem"><table><caption>165 minutos de módulos e 15 de intervalo; laboratório extraclasse</caption><thead><tr><th scope="col">Etapa</th><th scope="col">Tempo decorrido</th><th scope="col">Duração</th></tr></thead><tbody>'+rows+'</tbody></table></div>')
def navegacao_laboratorio(destino,identificacao,titulo,descricao,icone,ritmo_id,variante=''):
    seta='<svg class="laboratorio-acesso__seta" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 12h16M14 6l6 6-6 6"/></svg>'
    relogio='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
    return '<a class="laboratorio-acesso'+(' laboratorio-acesso--'+E(variante) if variante else '')+'" href="'+E(destino)+'" aria-describedby="'+E(ritmo_id)+'"><span class="laboratorio-acesso__icone">'+icone+'</span><span class="laboratorio-acesso__texto"><span class="laboratorio-acesso__identificacao">'+E(identificacao)+'</span><strong class="laboratorio-acesso__titulo">'+E(titulo)+'</strong><span class="laboratorio-acesso__descricao">'+E(descricao)+'</span></span>'+seta+'</a><p class="laboratorio-ritmo" id="'+E(ritmo_id)+'">'+relogio+'<span>Atividades para realizar no seu próprio ritmo</span></p>'

def continuar_trilha(n,base):
    dados=ACESSOS_TRILHAS[n-1]
    missao=next(t for t in lab.TRILHAS if t['modulo']==n)
    icone='<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+dados['icone']+'</svg>'
    titulo=f'Trilha {n:02} — '+missao['titulo']
    descricao=missao['pergunta']
    return '<section class="panel continuidade continuidade-trilha" aria-labelledby="'+base+'-continuar"><h2 id="'+base+'-continuar">Continue em casa</h2>'+p('Aprofunde este módulo com missões práticas que você pode realizar no seu próprio ritmo.')+navegacao_laboratorio(f'exercicios-praticos.html#trilha-{n}','LABORATÓRIO DE PRÁTICAS · EXTRACLASSE',titulo,descricao,icone,base+'-trilha-ritmo','trilha')+'</section>'

def continuar_aprendendo():
    livro='<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 5c-3-2-6-2-10-1v15c4-1 7-1 10 1 3-2 6-2 10-1V4c-4-1-7-1-10 1Z"/><path d="M12 5v15M5 8h3M5 12h3M16 8h3M16 12h3"/></svg>'
    return '<section class="panel continuidade"><h2>Continue aprendendo</h2>'+p('Coloque em prática os conhecimentos adquiridos durante a oficina e explore novas possibilidades da Inteligência Artificial na evangelização.')+navegacao_laboratorio('exercicios-praticos.html','MÓDULO 09 · EXTRACLASSE','Laboratório de Práticas','Experimente, pratique e desenvolva novas habilidades.',livro,'laboratorio-ritmo')+'</section>'

def oficina():
    nav='';sections=''
    for m in c.MODULOS:
        if m['n']==5:
            nav+='<a href="#intervalo">Intervalo • 15 min</a>'
            sections+='<section class="panel etapa" id="intervalo" data-etapa><p class="tag">Pausa • 15 min</p><h2 tabindex="-1">Intervalo</h2>'+p('Antes da pausa, salve seu planejamento para retomá-lo depois. Aproveite os 15 minutos para descansar. Na volta, você usará o roteiro revisado como base para criar um recurso pedagógico para o encontro.')+f'<img class="imagem-intervalo" src="{E(c.IMAGEM_INTERVALO["caminho"])}" alt="{E(c.IMAGEM_INTERVALO["descricao"])}" width="{c.IMAGEM_INTERVALO["largura"]}" height="{c.IMAGEM_INTERVALO["altura"]}" decoding="async">'+'</section>'
        rotulo='08. Ética, segurança e uso responsável da IA' if m['n']==8 else f'{m["n"]:02}. {m["titulo"]} • {m["tempo"]} min'
        nav+=f'<a href="#modulo-{m["n"]}">{E(rotulo)}</a>'
        if m['n']==8:
            nav+='<a href="exercicios-praticos.html" aria-label="Abrir o Laboratório de Práticas">09. Laboratório</a>'
        sections+=modulo(m)
    body='<h1>Oficina interativa</h1><p class="lede">Três horas para conhecer, pesquisar, planejar e criar com responsabilidade.</p>'+cronograma()+'<div class="toolbar"><button type="button" data-fullscreen>Modo de apresentação</button><button type="button" id="orientacoes" aria-pressed="false">Mostrar orientações do facilitador</button><button type="button" data-print>Imprimir conteúdo</button></div><nav class="etapas-nav" aria-label="Etapas da oficina">'+nav+'</nav><div class="progresso-oficina"><label for="prog">Percurso presencial <span id="pos">1 / 9</span></label><progress id="prog" max="9" value="1"></progress></div>'+sections+'<nav class="toolbar" aria-label="Anterior e próxima etapa"><a class="btn" id="anterior" href="#modulo-1">Anterior</a><a class="btn" id="proxima" href="#modulo-2">Próxima</a></nav>'
    return shell('oficina.html','Oficina interativa',body,'Roteiro presencial de 180 minutos com oito módulos e intervalo de 15 minutos.')
def galeria():
    card='<div class="card-exemplo"><strong>Antes de ajudar</strong><p>Pergunte como a pessoa gostaria de receber ajuda.</p><p>O que você pode ouvir antes de agir?</p><small>Mensagem autoral • exemplo educativo</small></div>'
    carta='<div class="carta-exemplo"><h3>Uma palavra de cuidado</h3><p>Olá,</p><div class="pauta" aria-label="Área pautada para escrita"></div><p>Com carinho,</p><img src="assets/imagens/logo.png" alt="Logo FEAP original preservado" width="80"></div>'
    quadrinhos='<div class="quadrinhos">'+''.join('<figure><img src="assets/imagens/'+img+'" alt="'+alt+'"><figcaption>'+E(cap)+'</figcaption></figure>' for img,alt,cap in [('inicio.svg','Livros no chão','1. Lucas percebe os livros caídos.'),('inicio.svg','Ana ao lado de Lucas','2. Ana pergunta: quer ajuda?'),('fim.svg','Lucas com os livros','3. Recolhem os livros juntos.'),('fim.svg','Personagens lado a lado','4. Lucas agradece; o grupo conversa sobre outras escolhas.')])+'</div>'
    video='<video controls preload="metadata" playsinline aria-label="Vídeo ilustrado de Lucas e Pedro" poster="assets/imagens/inicio.png"><source src="assets/video/lucas_pedro_ajuda.mp4" type="video/mp4"><a href="assets/video/lucas_pedro_ajuda.mp4">Baixar vídeo ilustrado</a></video><p>Arquivo final local: sequência ilustrada de aproximadamente 25 segundos. Confira imagem, duração, som, descrição e direitos antes de reaproveitar.</p>'
    return '<section id="galeria" class="panel"><h2>Explore os exemplos</h2>'+p('Compare modelos visuais, imagens esquemáticas e um vídeo local. Identifique a natureza de cada peça e revise conteúdo, acessibilidade e direitos antes de adaptá-la.')+detalhe('Card e papel de carta — modelos visuais',card+carta+p('Confira margens, espaço de escrita, contraste e impressão a 100%.'))+detalhe('Quadrinhos e esquema — modelos visuais',quadrinhos+'<div class="steps"><div>1. Perguntar com contexto</div><div>2. Conferir na fonte</div><div>3. Adaptar ao grupo</div><div>4. Revisar antes de usar</div></div>')+detalhe('Comparação de imagens — exemplo esquemático',visual())+detalhe('Vídeo — arquivo final ilustrado',video)+'</section>'

def secao_guia(identificador,titulo,conteudo,alias=''):
    ancora='<span class="guia-ancora" id="'+alias+'" aria-hidden="true"></span>' if alias else ''
    return '<section class="panel" id="'+identificador+'" aria-labelledby="'+identificador+'-titulo">'+ancora+'<h2 id="'+identificador+'-titulo">'+E(titulo)+'</h2>'+conteudo+'</section>'

def biblioteca_prompts():
    grupos=[]
    for categoria,origens in go.CATEGORIAS:
        for r in c.RECURSOS:
            if r['categoria'] in origens:
                grupos.append('<details class="prompt-item" id="prompt-'+E(r['id'])+'" data-categoria="'+E(categoria)+'"><summary>'+E(r['categoria']+' — '+r['titulo'])+'</summary>'+recurso_html(r,'bib')+'</details>')
    opcoes=''.join('<option value="'+E(t)+'">'+E(t)+'</option>' for t,_ in go.CATEGORIAS)
    filtros='<div class="guia-filtros"><label for="busca-prompts">Buscar por palavra-chave<input type="search" id="busca-prompts" placeholder="Ex.: card, história, fonte"></label><label for="categoria-prompts">Filtrar por necessidade<select id="categoria-prompts"><option value="">Todas as finalidades</option>'+opcoes+'</select></label></div><p id="prompts-contagem" role="status" aria-live="polite">'+str(len(grupos))+' prompts disponíveis.</p>'
    body='<h1>Biblioteca de prompts</h1><p class="lede">Modelos de pedidos para consultar e adaptar ao seu objetivo educativo.</p><p>Busque por palavra ou finalidade. Leia o modelo, ajuste o contexto sem expor dados pessoais e confira a resposta antes de utilizá-la. Os botões de cópia dependem do navegador; você também pode selecionar o texto manualmente. Nenhum pedido é enviado automaticamente.</p><div class="toolbar"><a class="btn" href="guia-pratico.html#biblioteca">Voltar ao Guia de Orientação</a><button type="button" data-print>Imprimir biblioteca</button></div>'
    body+='<section class="panel" id="biblioteca"><h2>Encontre um modelo</h2>'+filtros+'<div id="prompts-lista">'+''.join(grupos)+'</div></section>'
    return shell('biblioteca-prompts.html','Biblioteca de prompts',body,'Modelos de pedidos por finalidade para a Evangelização Espírita, com busca, filtros e revisão humana.')

def pagina_galeria():
    body='<h1>Galeria de exemplos</h1><p class="lede">Modelos e recursos visuais para consulta e adaptação responsável.</p><p>Os textos e montagens são exemplos editoriais; as imagens comparativas e os quadrinhos são esquemáticos. O vídeo é um arquivo local, não uma captura de ferramenta.</p><div class="toolbar"><a class="btn" href="guia-pratico.html#galeria">Voltar ao Guia de Orientação</a><button type="button" data-print>Imprimir galeria</button></div>'+galeria()
    return shell('galeria-exemplos.html','Galeria de exemplos',body,'Modelos visuais, imagens esquemáticas e vídeo ilustrado da Oficina FEAP.')

def guia():
    titulos=[('apresentacao','Apresentação do Guia'),('quando-usar','Quando utilizar a IA'),('ferramentas','Qual ferramenta escolher'),('bons-pedidos','Como formular bons pedidos'),('publicos','Orientações por faixa etária'),('fidelidade-doutrinaria','Fidelidade doutrinária'),('etica-seguranca','Ética, legislação e segurança'),('erros-frequentes','Erros frequentes'),('fluxos','Fluxos de orientação'),('modelos','Modelos de referência'),('biblioteca','Biblioteca de prompts'),('galeria','Galeria de exemplos'),('consulta-rapida','Consulta rápida'),('referencias','Referências e encerramento')]
    indice='<nav class="indice" aria-label="Navegação rápida por assuntos"><strong>Ir direto ao assunto</strong>'+''.join('<a href="#'+id+'">'+E(titulo)+'</a>' for id,titulo in titulos)+'</nav>'
    body='<div id="guia-orientacao"><section class="hero guia-hero" id="apresentacao" aria-labelledby="guia-titulo"><p class="hero-kicker">REFERÊNCIA PERMANENTE • FEAP</p><h1 id="guia-titulo">'+E(go.TITULO)+'</h1><p>'+E(go.SUBTITULO)+'</p></section>'+p('Consulte este guia antes, durante e depois da preparação dos encontros. Escolha uma necessidade, confira as fontes e revise todo material antes de utilizá-lo. A Oficina apresenta o percurso presencial; o Laboratório reúne as práticas opcionais.')+'<div class="toolbar"><button type="button" data-print>Imprimir guia</button><a class="btn" href="oficina.html">Abrir Oficina</a><a class="btn acao-guia" href="exercicios-praticos.html">Abrir Laboratório</a></div>'+indice
    usos=''.join('<article><h3>'+E(t)+'</h3>'+p(d)+'</article>' for t,d in go.USOS)
    body+=secao_guia('quando-usar','Quando utilizar a Inteligência Artificial','<div class="grid guia-grade">'+usos+'</div><aside class="atencao"><strong>Limite essencial</strong>'+p('A IA pode apoiar o planejamento e a criação, mas não substitui estudo doutrinário, vínculo humano, escuta e decisão pedagógica. Não delegue a ela julgamentos sobre pessoas.')+'</aside>')
    body+=quadro().replace('<h2>', '<span class="guia-ancora" id="guia-1" aria-hidden="true"></span><h2>', 1)
    componentes=''.join('<article><h3>'+E(t)+'</h3>'+p(d)+'</article>' for t,d in go.PEDIDOS)
    generico='Crie uma atividade sobre caridade.'
    contextualizado='Proponha uma conversa de 15 minutos sobre ajuda respeitosa para o 1º Ciclo da Infância, com papel e lápis. Sugira duas perguntas abertas e uma alternativa oral. Não solicite relatos pessoais nem invente citações. Indique o que devo conferir antes de usar.'
    body+=secao_guia('bons-pedidos','Como formular bons pedidos','<div class="grid guia-grade">'+componentes+'</div>'+detalhe('Exemplo comentado: pedido genérico e contextualizado','<h3>Genérico</h3><pre class="prompt">'+E(generico)+'</pre>'+p('Falta público, objetivo, duração e critério de revisão.')+'<h3>Contextualizado</h3><pre class="prompt">'+E(contextualizado)+'</pre>'+p('Define público, tempo, recurso, participação e limites. O evangelizador ainda precisa conferir o resultado.'))+'<p>Consulte a <a href="biblioteca-prompts.html">Biblioteca de prompts</a> para encontrar outros modelos por finalidade.</p>','guia-2')
    publicos=''.join('<article><h3>'+E(nome)+'</h3><span class="tag">'+E(etapa)+'</span><p><strong>Linguagem:</strong> '+E(lingua)+'</p><p><strong>Recursos:</strong> '+E(recursos)+'</p><p><strong>Cuidado pedagógico:</strong> '+E(cuidado)+'</p><p><strong>Acessibilidade:</strong> '+E(acesso)+'</p><p><strong>Evangelizador:</strong> '+E(papel)+'</p></article>' for nome,etapa,lingua,recursos,cuidado,acesso,papel in go.PUBLICOS)
    body+=secao_guia('publicos','Orientações por faixa etária',p('Os nomes das etapas seguem as faixas existentes nos materiais do projeto. Bebês e pré-adolescência são recortes da Infância; Adultos, neste guia, refere-se a Pais e responsáveis.')+'<div class="grid guia-grade">'+publicos+'</div>','guia-5')
    doutrina=lista(['Leia a passagem na obra original e confira autor, capítulo, questão, edição e contexto.','Identifique explicitamente citação literal, paráfrase, síntese e criação editorial.','Descarte citações ou referências que não puder localizar; respostas fluentes podem conter erros.','Não atribua conteúdo gerado a Allan Kardec ou a autores espirituais; não apresente síntese como comunicação mediúnica.','A interpretação e a aplicação pedagógica pertencem ao evangelizador.'])
    body+=secao_guia('fidelidade-doutrinaria','Fidelidade doutrinária',doutrina,'guia-3')
    body+=secao_guia('etica-seguranca','Ética, legislação e segurança',p('Proteja nomes, fotografias, vozes, relatos familiares e dados sensíveis. Use situações fictícias ou efetivamente anonimizadas; confira idade mínima e condições das plataformas. Revise direitos autorais, de imagem e de voz, acessibilidade, segurança dos links e transparência sobre o uso da IA quando relevante.')+'<p><strong>Boas práticas:</strong> compartilhe somente os dados necessários, use fontes confiáveis e faça revisão humana antes de distribuir materiais.</p><p>Para consultar as normas, a orientação da ANPD e a situação de projetos de lei, acesse <a href="oficina.html#modulo-8">Ética, segurança e uso responsável da IA — Módulo 8</a>. Referências legais revisadas em <time datetime="2026-12-27">'+E(m8.REVISAO_LEGISLATIVA)+'</time>.</p>','guia-8')
    erros=''.join('<tr><th scope="row">'+E(problema)+'</th><td>'+E(identificar)+'</td><td>'+E(corrigir)+'</td></tr>' for problema,identificar,corrigir in go.ERROS)
    body+=secao_guia('erros-frequentes','Erros frequentes e como corrigi-los','<div class="tabela-rolagem" tabindex="0" role="region" aria-label="Erros frequentes; role horizontalmente se necessário"><table><caption>Identificação e correção de problemas comuns</caption><thead><tr><th scope="col">Problema encontrado</th><th scope="col">Como identificar</th><th scope="col">Como corrigir</th></tr></thead><tbody>'+erros+'</tbody></table></div>')
    fluxos=''.join('<section class="guia-fluxo"><h3>'+E(titulo)+'</h3><ol style="--guia-passos:'+str(len(passos))+'">'+''.join('<li><span class="guia-fluxo-numero" aria-hidden="true">'+str(i)+'</span>'+E(passo)+'</li>' for i,passo in enumerate(passos,1))+'</ol></section>' for titulo,passos in go.FLUXOS)
    body+=secao_guia('fluxos','Fluxos de orientação',fluxos,'guia-4')
    modelos=''.join('<article id="modelo-'+E(id)+'"><h3>'+E(titulo)+'</h3>'+p(finalidade)+'<p><a href="biblioteca-prompts.html#prompt-'+E(id)+'">Consultar modelo na biblioteca</a></p></article>' for titulo,id,finalidade in go.MODELOS)
    body+=secao_guia('modelos','Modelos de referência',p('Os modelos orientam a preparação; não são atividades obrigatórias. Identifique a fonte, personalize e revise antes de utilizar.')+'<div class="grid guia-grade">'+modelos+'</div>'+detalhe('Planejamento personalizado — modelo opcional',formulario(True))+'<p><a href="materiais/referencias/modelo.pdf">Modelo pedagógico original: Afetividade na Família (PDF), facilitadoras Larissa e Rayra</a></p>'+referencias_estudo('guia-modelos'),'guia-6')
    body+=secao_guia('biblioteca','Biblioteca de prompts',p('Encontre modelos de pedidos para pesquisa, planejamento e produção de materiais. Na biblioteca, busque por palavra ou finalidade, adapte o texto ao seu grupo e revise o resultado antes de usar.')+'<p><a class="btn acao-guia" href="biblioteca-prompts.html">Abrir Biblioteca de Prompts</a></p>','guia-7')
    body+=secao_guia('galeria','Galeria de exemplos',p('Explore modelos visuais, imagens esquemáticas e um vídeo ilustrado. Cada exemplo informa o que representa e o que revisar antes de adaptá-lo.')+'<p><a class="btn acao-guia" href="galeria-exemplos.html">Abrir Galeria de Exemplos</a></p>')
    atalhos=''.join('<li><a href="#'+E(destino)+'">'+E(rotulo)+'</a></li>' for rotulo,destino in go.NECESSIDADES)
    body+=secao_guia('consulta-rapida','Consulta rápida por necessidade','<ul class="guia-necessidades">'+atalhos+'</ul>')
    oficiais='<ul class="m8-fontes">'+''.join('<li>'+externo(nome,url)+'</li>' for nome,url in m8.FONTES)+'</ul>'
    final='<div class="m8-encerramento"><h3>A tecnologia a serviço da educação e do bem</h3><p>A Inteligência Artificial amplia nossas possibilidades de aprender, criar e compartilhar. A ética orienta nossas escolhas, o conhecimento fundamenta nossas ações e o amor dá sentido à nossa tarefa.</p><p class="m8-mensagem">A IA é uma ferramenta. O evangelizador é o mediador. O ser humano é a finalidade.</p><small>Formulação editorial da oficina.</small></div>'
    body+=secao_guia('referencias','Referências e encerramento','<p>Consulte a <a href="referencias.html">bibliografia e as fontes do projeto</a>, incluindo obras doutrinárias e o modelo pedagógico com seus créditos. Para a questão 886, consulte o <a href="materiais/referencias/questao-886.html">PDF de apoio e suas orientações de uso</a>.</p>'+oficiais+final)
    return shell('guia-pratico.html',go.TITULO,body+'</div>','Referência permanente para planejamento, estudo doutrinário, produção, revisão e uso responsável de IA na Evangelização Espírita.')
def laboratorio():
    def render_missao(m,n):
        oficinas=' · '.join(f'<a href="oficina.html#modulo-{x}">Módulo {x:02} — revisar na Oficina</a>' for x in m['modulos'])
        passos=lista(m['passos'],True)
        prompt_html=prompt(m['id']+'-prompt',m['prompt'],'Prompt de apoio — '+m['titulo'])
        competencias=''.join('<li>'+E(c)+'</li>' for c in m['competencias'])
        apoio='<dl class="missao-dados"><div><dt>Conhecimentos necessários</dt><dd>'+E(m['dependencias'])+'</dd></div><div><dt>Ferramentas possíveis</dt><dd>'+E(m['ferramentas'])+'</dd></div><div><dt>Alternativa sem assinatura</dt><dd>'+E(m['alternativa'])+'</dd></div><div><dt>Materiais</dt><dd>'+E(m['materiais'])+'</dd></div></dl>'
        criterios=''.join(f'<label class="criterio-revisao"><span>{E(c)}</span><select data-criterio="{E(c)}" data-missao="{E(m["id"])}"><option value="Ainda não conferido">Ainda não conferido</option><option value="Precisa revisar">Precisa revisar</option><option value="Conferido">Conferido</option><option value="Não se aplica">Não se aplica</option></select></label>' for c in m['criterios_revisao'])
        etapa0='<section class="missao-etapa" data-etapa-painel="0" aria-labelledby="etapa-'+m['id']+'-0"><h3 id="etapa-'+m['id']+'-0" tabindex="-1">Entenda o desafio</h3><div class="missao-abertura"><p><strong>Situação</strong>'+E(m['situacao'])+'</p><p><strong>Objetivo</strong>'+E(m['objetivo'])+'</p></div><ul class="missao-competencias" aria-label="Competências desenvolvidas">'+competencias+'</ul><p class="missao-na-oficina"><strong>Na Oficina:</strong> '+oficinas+'</p></section>'
        etapa1='<section class="missao-etapa" data-etapa-painel="1" aria-labelledby="etapa-'+m['id']+'-1" hidden><h3 id="etapa-'+m['id']+'-1" tabindex="-1">Experimente</h3><p>Faça esta missão no seu ritmo. Use uma ferramenta disponível ou a alternativa manual.</p><details class="missao-bloco missao-passos"><summary>Ver instruções</summary>'+passos+'</details><details class="missao-bloco missao-apoio"><summary>Ferramentas e materiais</summary>'+apoio+'</details><details class="missao-bloco missao-prompt"><summary>Prompt opcional</summary>'+prompt_html+'</details></section>'
        etapa2='<section class="missao-etapa" data-etapa-painel="2" aria-labelledby="etapa-'+m['id']+'-2" hidden><h3 id="etapa-'+m['id']+'-2" tabindex="-1">Revise e conclua</h3><section class="missao-entrega"><h4>O que você produzirá</h4>'+p(m['produto'])+'<p><strong>Confira:</strong> '+E(m['criterios'])+'</p></section><details class="missao-bloco missao-revisao-detalhada"><summary>Revisão detalhada (opcional)</summary><fieldset class="missao-revisao"><legend>Autoavaliação pessoal</legend><p>Use os critérios que fizerem sentido. Isso não é certificação.</p>'+criterios+'<label for="na-'+m['id']+'">Justificativa de “não se aplica”, se houver<textarea id="na-'+m['id']+'" data-na-justificativa="'+m['id']+'" maxlength="600"></textarea></label><label for="nota-revisao-'+m['id']+'">O que foi revisado<textarea id="nota-revisao-'+m['id']+'" data-nota-revisao="'+m['id']+'" maxlength="1000"></textarea></label><button type="button" data-review-register="'+m['id']+'">Registrar revisão</button></fieldset></details><details class="missao-bloco missao-exemplo"><summary>Exemplo editorial</summary>'+p(m['exemplo'])+'</details><details class="missao-bloco missao-reflexao"><summary>Reflexão e desafio opcional</summary>'+lista(m['perguntas'])+'<p><strong>Se quiser aprofundar:</strong> '+E(m['desafio'])+'</p></details><div class="missao-acoes"><label class="missao-conclusao"><input type="checkbox" data-completed="'+m['id']+'"> Registrar missão concluída</label><button type="button" data-portfolio-missao="'+m['id']+'">Guardar no portfólio</button></div></section>'
        navegacao='<nav class="missao-etapas-nav" aria-label="Etapas da missão">'+''.join(f'<button type="button" data-etapa-ir="{i}" aria-controls="etapa-{m["id"]}-{i}"'+(' aria-current="step"' if i==0 else '')+'>'+label+'</button>' for i,label in enumerate(['1. Entenda','2. Experimente','3. Revise']))+'</nav><p class="missao-etapa-contador" data-etapa-contador aria-live="polite">Etapa 1 de 3</p>'
        continuidade='<div class="missao-continuidade" hidden><strong>Missão registrada.</strong><p>Você pode seguir para a próxima missão principal, aprofundar ou guardar o resultado.</p><a data-proxima-missao>Próxima missão</a><a href="#meu-portfolio">Meu Portfólio</a></div><p class="missao-feedback" id="feedback-'+m['id']+'" role="status"></p>'
        return f'<article class="missao" id="{E(m["id"])}" data-missao="{E(m["id"])}" data-papel="{m["papel"]}" data-trilha="{n}" data-nivel="{E(m["nivel"])}" data-tipo="{E(m["tipo"])}" data-tempo="{m["tempo"]}" data-offline="true"><details class="missao-detalhes"><summary><span class="missao-titulo">{E(m["titulo"])}</span><span class="missao-meta"><span>{m["tempo"]} min</span><span>{m["xp"]} XP</span><span>{E(m["nivel"])}</span></span></summary><div class="missao-conteudo">{navegacao}{etapa0}{etapa1}{etapa2}{continuidade}</div></details></article>'
    trilhas=''
    for n,t in enumerate(lab.TRILHAS,1):
        missoes=[m for m in lab.MISSOES if m['trilha']==n]
        principais=[m for m in missoes if m['papel']=='principal']
        opcionais=[m for m in missoes if m['papel']=='opcional']
        links_modulos=sorted({x for m in principais for x in m['modulos']})
        relacionados=' · '.join(f'<a href="oficina.html#modulo-{x}">Módulo {x:02}</a>' for x in links_modulos)
        cards_principais=''.join(render_missao(m,n) for m in principais)
        cards_opcionais=''.join(render_missao(m,n) for m in opcionais)
        trilhas+=f'<section class="trilha-jornada panel" id="trilha-{n}" data-trilha="{n}"><header class="trilha-cabecalho"><p class="tag">TRILHA {n:02}</p><h2>{E(t["titulo"])}</h2><p class="pergunta-trilha">{E(t["pergunta"])}</p><p><strong>Na Oficina:</strong> {relacionados}</p><label for="progresso-{n}">Missões principais <span data-track-count="{n}">0 de 2</span></label><progress id="progresso-{n}" max="2" value="0"></progress></header><h3>Missões principais</h3><div class="missoes-grade">{cards_principais}</div><details class="missoes-opcionais" id="opcionais-trilha-{n}"><summary>Aprofundar com outras missões <span>2 opções</span></summary><p>São extras; você pode escolhê-las a qualquer momento.</p><div class="missoes-grade">{cards_opcionais}</div></details></section>'
    menu='<nav class="indice percurso-links" aria-label="Escolha uma trilha">'+''.join(f'<a href="#trilha-{i}">{i:02}. {E(t["titulo"])}</a>' for i,t in enumerate(lab.TRILHAS,1))+'<a href="#projeto-integrador">Projeto Integrador</a></nav>'
    filtros='<section class="filtros filtros-jornada" aria-label="Buscar missões"><label for="busca-exercicios">Buscar<input type="search" id="busca-exercicios" placeholder="Tema, ferramenta ou título"></label><label for="trilha-filtro">Trilha<select id="trilha-filtro"><option value="">Todas</option>'+''.join(f'<option value="{i}">{i:02}. {E(t["titulo"])}</option>' for i,t in enumerate(lab.TRILHAS,1))+'</select></label><label for="papel-filtro">Tipo<select id="papel-filtro"><option value="">Principais e opcionais</option><option value="principal">Principais</option><option value="opcional">Opcionais</option></select></label><label for="nivel">Nível<select id="nivel"><option value="">Todos</option>'+''.join('<option>'+n['id']+'</option>' for n in lab.NIVEIS)+'</select></label><label for="duracao">Tempo<select id="duracao"><option value="">Qualquer</option><option value="20">Até 20 min</option><option value="30">Até 30 min</option><option value="45">Até 45 min</option></select></label><button type="button" id="limpar-filtros">Limpar filtros</button></section><p id="filtro-status" role="status" aria-live="polite"></p>'
    percurso='<details class="panel percurso-resumo" id="percursos"><summary>Percursos possíveis (opcional)</summary><p>Escolha uma sugestão ou siga livremente por qualquer trilha.</p><div class="grid">'+''.join('<article><h3>'+E(q['titulo'])+'</h3><ol>'+''.join('<li><a href="#'+E(mid)+'">'+E(next(m['titulo'] for m in lab.MISSOES if m['id']==mid))+'</a></li>' for mid in q['missoes'])+'</ol></article>' for q in lab.PERCURSOS)+'</div></details>'
    niveis='<details class="panel niveis-jornada"><summary>Conheça os níveis de aprendizagem</summary><div class="grid">'+''.join('<article><h3>'+E(n['id'])+'</h3><p>'+E(n['descricao'])+'</p></article>' for n in lab.NIVEIS)+'</div></details>'
    sel_trilha=''.join('<option value="'+m['id']+'">'+E(m['titulo'])+'</option>' for m in lab.MISSOES)
    portfolio='<section class="panel" id="meu-portfolio"><h2>Meu Portfólio</h2><p>Guarde produtos e decisões. Caminhos informados são anotações; o site não abre nem copia arquivos locais.</p><form id="portfolio-form"><input type="hidden" id="portfolio-id"><label for="portfolio-nome">Nome do material<input id="portfolio-nome" maxlength="160" required></label><label for="portfolio-missao">Missão relacionada<select id="portfolio-missao"><option value="">Escolha uma missão</option>'+sel_trilha+'</select></label><label for="portfolio-tipo">Tipo de produto<input id="portfolio-tipo" maxlength="100"></label><label for="portfolio-descricao">Descrição<textarea id="portfolio-descricao" maxlength="2000"></textarea></label><label for="portfolio-local">Localização opcional do arquivo<input id="portfolio-local" maxlength="500" placeholder="Anotação livre; o arquivo não será aberto nem enviado"></label><label for="portfolio-aprendi">O que aprendi<textarea id="portfolio-aprendi" maxlength="1200"></textarea></label><label for="portfolio-corrigi">O que precisei corrigir<textarea id="portfolio-corrigi" maxlength="1200"></textarea></label><label for="portfolio-fontes">Referências consultadas<textarea id="portfolio-fontes" maxlength="1200"></textarea></label><label for="portfolio-revisao">Situação da revisão<select id="portfolio-revisao"><option>Ainda não conferido</option><option>Precisa revisar</option><option>Conferido por mim</option></select></label><label for="portfolio-pendencias">Pendências<textarea id="portfolio-pendencias" maxlength="1200"></textarea></label><button type="submit">Salvar registro</button><button type="button" id="portfolio-cancelar">Cancelar edição</button></form><p id="portfolio-status" role="status" aria-live="polite"></p><div class="toolbar"><button type="button" id="portfolio-exportar">Exportar JSON e histórico legado</button><label class="btn" for="portfolio-importar">Importar JSON<input id="portfolio-importar" type="file" accept="application/json,.json"></label><button type="button" data-print>Imprimir portfólio</button></div><textarea id="portfolio-export-fallback" class="exportacao-fallback" aria-label="JSON exportado para seleção manual" hidden></textarea><div id="portfolio-registros"></div></section>'
    projeto='<section class="panel" id="projeto-integrador" data-integrador><p class="tag">Projeto Integrador • '+E(lab.PROJETO['tempo'])+'</p><h2>'+E(lab.PROJETO['titulo'])+'</h2>'+p(lab.PROJETO['objetivo'])+'<fieldset><legend>Escolha uma modalidade</legend>'+''.join('<label><input type="radio" name="modalidade-integrador" value="'+m['id']+'"> '+E(m['titulo'])+'</label><ul>'+''.join('<li>'+E(x)+'</li>' for x in m['entregas'])+'</ul>' for m in lab.PROJETO['modalidades'])+'</fieldset>'+detalhe('Etapas comuns',lista(lab.PROJETO['passos'],True))+'<label class="check"><input type="checkbox" id="integrador-concluido"> Registrar Projeto Integrador concluído</label><p>Reaproveite itens do portfólio. A modalidade essencial não exige áudio ou vídeo. A conclusão é pessoal, não certificação.</p><p><a href="oficina.html#modulo-8">Revisar ética e responsabilidade na Oficina</a></p></section>'
    painel='<section class="panel jornada-painel" aria-labelledby="jornada-titulo"><h2 id="jornada-titulo">Minha Jornada</h2><p id="armazenamento-status" role="status">Carregando seus registros…</p><div class="grid jornada-indicadores"><article><strong data-stat="principais">0/16</strong><span>missões principais</span></article><article><strong data-stat="opcionais">0</strong><span>extras concluídos</span></article><article><strong data-stat="xp">0</strong><span>XP de percurso</span></article><article><strong data-stat="selos">0/9</strong><span>conquistas pessoais</span></article><article><strong data-stat="produtos">0</strong><span>itens no portfólio</span></article></div><progress id="progresso-geral" max="16" value="0"></progress><p><strong>XP:</strong> exploração 20, aplicação 40, aprofundamento 60; revisão documentada +15 uma vez por missão; Projeto Integrador +100. XP registra percurso, não certificação.</p><h3>Continuar de onde parei</h3><p id="continuar-jornada">Escolha uma trilha para começar.</p><h3>Escolha uma trilha</h3><div class="grid jornada-escolhas">'+''.join('<a class="btn" href="#trilha-'+str(i)+'">'+E(t['titulo'])+'</a>' for i,t in enumerate(lab.TRILHAS,1))+'</div></section>'
    selos='<section class="panel" id="conquistas"><h2>Conquistas pessoais</h2><p>Cada selo acompanha as duas missões principais da trilha; não representa certificação.</p><div class="grid selos-grade">'+''.join('<article class="selo" data-selo="'+E(s['id'])+'"><span aria-hidden="true">◇</span><h3>'+E(s['titulo'])+'</h3><p>'+E(s['criterio'])+'</p><strong data-selo-status>Em percurso</strong></article>' for s in lab.SELOS)+'</div></section>'
    desafios='<details class="panel" id="desafios-complementares"><summary>Desafios extras (opcional)</summary><p>Escolha uma condição adicional quando ela fizer sentido.</p><div class="grid">'+''.join('<details><summary>'+E(d['titulo'])+'</summary><p>'+E(d['situacao'])+'</p><p><strong>Resultado esperado:</strong> '+E(d['resultado'])+'</p><p><strong>Critérios:</strong> '+E(d['criterios'])+'</p></details>' for d in lab.DESAFIOS)+'</div></details>'
    historico='<details class="historico-legado"><summary>Histórico das atividades anteriores</summary><p>O histórico permanece separado; nenhuma atividade antiga vira conclusão de missão nova.</p><p id="legado-status" role="status"></p><ul id="legado-lista"></ul></details>'
    retrospectiva='<section class="panel" id="minha-evolucao"><h2>Minha Evolução</h2><p id="retrospectiva-texto">Escolha uma missão para começar.</p><ul id="retrospectiva-lista"></ul><button type="button" data-print>Imprimir retrospectiva</button></section>'
    config={'versao':lab.VERSAO,'trilhas':lab.TRILHAS,'niveis':lab.NIVEIS,'principais':lab.PRINCIPAIS,'missoes':lab.MISSOES,'principais':lab.PRINCIPAIS,'selos':lab.SELOS,'percursos':lab.PERCURSOS,'projeto':lab.PROJETO,'legado':[{'id':e['id'],'titulo':e['titulo']} for e in c.EXERCICIOS]}
    body='<p class="tag">Jornada extraclasse • no seu ritmo</p><h1>Laboratório de Práticas</h1><p class="lede">Escolha uma trilha, faça uma missão por vez e avance quando quiser. Dezesseis missões principais; outras dezesseis ficam disponíveis para aprofundar.</p><div class="toolbar"><a class="btn" href="oficina.html">Voltar à Oficina</a><a class="btn" href="guia-pratico.html">Consultar o Guia</a><button type="button" data-print>Imprimir Laboratório</button></div>'+painel+menu+filtros+niveis+percurso+trilhas+desafios+selos+portfolio+projeto+retrospectiva+historico+fontes()+'<script type="application/json" id="laboratorio-config">'+json.dumps(config,ensure_ascii=False).replace('<','\u003c')+'</script>'
    return shell('exercicios-praticos.html','Laboratório de Práticas',body,'Jornada com 16 missões principais, 16 opcionais, trilhas e Projeto Integrador.')
def inicio():
    cards=[('Oficina interativa','Condução passo a passo: oito módulos e intervalo de 15 minutos.','oficina.html','acao-oficina'),('Guia prático ilustrado','Tutoriais, biblioteca de prompts e exemplos para consultar depois.','guia-pratico.html','acao-guia'),('Laboratório de Práticas','Jornada com 16 missões principais, 16 opcionais e um Projeto Integrador.','exercicios-praticos.html','acao-guia'),('Materiais para download','PDFs da oficina, do guia e do caderno de exercícios.','#materiais','acao-pdf'),('Modelo de planejamento','Documento original que orienta a mediação dialógica.','materiais/referencias/modelo.pdf','acao-modelo'),('Ferramentas de IA','Compare ferramentas, aplicações e limitações de acesso.','guia-pratico.html#ferramentas','acao-oficina')]
    def card(i,card_data):
        t,d,u,cl=card_data
        return f'<article><span class="card-number" aria-hidden="true">{i:02}</span><h2>{E(t)}</h2><p>{E(d)}</p><a class="btn {E(cl)}" href="{E(u)}">Acessar {E(t.lower())}</a></article>'
    cards_html=''.join(card(i,item) for i,item in enumerate(cards[:5],1))
    qr_card='<article class="home-qr-card" aria-labelledby="home-qr-titulo"><h2 id="home-qr-titulo">Acesse pelo celular</h2><img src="assets/imagens/qrcodesite.png" alt="QR Code para abrir o site da oficina" width="220" height="220" decoding="async"><p>Escaneie o código para abrir a oficina no seu dispositivo.</p></article>'
    web_card='<article aria-labelledby="home-web-titulo"><h2 id="home-web-titulo">Acesse pela web</h2><p><span class="home-web-intro">Abra a oficina pelo endereço:</span><br><a href="https://oficinaevangelizacao.audreyrdsc.workers.dev/" target="_blank" rel="noopener noreferrer">https://oficinaevangelizacao.audreyrdsc.workers.dev/<span class="sr-only"> (nova aba)</span></a></p><a class="btn acao-oficina" href="https://oficinaevangelizacao.audreyrdsc.workers.dev/" target="_blank" rel="noopener noreferrer">Abrir site da oficina<span class="sr-only"> (nova aba)</span></a></article>'
    tools_row='<div class="home-tools-qr">'+card(6,cards[5])+qr_card+web_card+'</div>'
    body='<section class="hero"><div class="hero-kicker">3ª JORNADA PEDAGÓGICA / FEAP</div><h1>Inteligência Artificial a serviço da Evangelização</h1><p>Conhecer • Contextualizar • Pesquisar • Planejar • Criar • Revisar</p><p>3 horas presenciais • Iniciantes • Contas próprias • Práticas extraclasse</p></section><div class="grid home-cards">'+cards_html+tools_row+'</div><section class="percurso"><h2>Como aproveitar a oficina</h2>'+lista(['Antes: escolha uma ferramenta disponível e confira se consegue enviar uma mensagem.','Durante: escolha uma atividade principal por módulo, revise com um colega e guarde suas decisões.','Depois: use o laboratório no seu ritmo. Não é necessário contratar planos nem utilizar todas as ferramentas.'],True)+'</section><section class="panel" id="materiais"><h2>Materiais para download</h2><ul><li><a href="materiais/pdf/oficina-completa.pdf">Oficina completa — PDF</a></li><li><a href="materiais/pdf/guia-pratico-ilustrado.pdf">Guia prático ilustrado — PDF</a></li><li><a href="materiais/pdf/caderno-exercicios.pdf">Caderno de exercícios — PDF</a></li><li><a href="materiais/referencias/questao-886.html">PDF de apoio — O Livro dos Espíritos, questão 886</a></li></ul>'+'</section>'
    return shell('index.html','Materiais da oficina',body,'Oficina FEAP de IA aplicada à Evangelização Espírita, com guia interativo e práticas em casa.')
def pagina_questao886():
    d=DOCUMENTOS['questao886']
    body='<h1>PDF de apoio — questão 886</h1>'+p(d['descricao'])+'<section class="panel"><h2>Consultar e levar ao NotebookLM</h2>'+p('O ícone PDF abre o documento em nova aba. O botão com duas folhas copia a pergunta e a resposta da questão 886 em texto. Para salvar ou tentar copiar o arquivo PDF, use os botões abaixo. A cópia depende do navegador, e a colagem como arquivo depende da ferramenta de destino.')+'<div class="acoes-prompt">'+externo('NotebookLM',LINKS['NotebookLM'],compacto=True)+atalho_pdf()+atalho_trecho_886('consulta-questao-886-texto')+'</div>'+texto_copia_886('consulta-questao-886-texto')+'<div class="toolbar"><a class="btn" href="'+d['caminho']+'" target="_blank" rel="noopener noreferrer">Abrir PDF <span class="sr-only">(nova aba)</span></a><a class="btn" href="'+d['caminho']+'" download="'+d['nome']+'">Baixar PDF</a>'+atalho_pdf(copiar=True)+'</div>'+lista(['Baixe o PDF para o seu aparelho. Se seu navegador oferecer cópia de PDF, você também pode experimentá-la; ela não garante colagem como arquivo no NotebookLM.','Abra seu caderno no NotebookLM e procure Adicionar fontes ou a opção equivalente. Os nomes dos controles podem mudar.','Escolha enviar um arquivo PDF e selecione o documento baixado. Confira se a fonte terminou de carregar.','Volte a Síntese com evidências, copie o prompt e use-o na conversa do caderno. Abra as citações e compare com o documento.'],True)+'<a href="oficina.html#modulo-3">Voltar ao módulo 03 da oficina</a> · <a href="guia-pratico.html#guia-3">Consultar o guia prático</a></section><section class="panel"><h2>Documento e identificação</h2>'+p('Arquivo de uma página, com numeração impressa 393. Contém a questão 886 e seu contexto, incluindo a questão 885 e o início da 887. Não é a obra completa.')+p('Para conferir o trecho, consulte a referência online abaixo e compare com a edição utilizada.')+'<ul class="referencias-estudo-lista">'+referencia_estudo('O Livro dos Espíritos','Questão 886','Confira a referência e leia seu contexto no Kardecpedia.',c.LE886)+'</ul><object class="pdf-consulta" data="'+d['caminho']+'" type="application/pdf" aria-label="PDF de apoio: questão 886"><p>Prévia indisponível neste navegador. <a href="'+d['caminho']+'">Abrir ou baixar o PDF</a>.</p></object></section>'
    pagina=shell(d['pagina'],d['titulo'],body,d['descricao'])
    def relativo(m):
        url=m[2]
        return m[0] if re.match(r'^(?:[a-zA-Z][\w+.-]*:|#|/)',url) else m[1]+'="../../'+url+'"'
    return re.sub(r'(href|src|poster|data)="([^"]+)"',relativo,pagina)

def gerar():
    for name,fn in [('index.html',inicio),('oficina.html',oficina),('guia-pratico.html',guia),('biblioteca-prompts.html',biblioteca_prompts),('galeria-exemplos.html',pagina_galeria),('exercicios-praticos.html',laboratorio),('referencias.html',pagina_referencias)]:
        (ROOT/name).write_text(fn(),encoding='utf-8')
    (ROOT/DOCUMENTOS['questao886']['pagina']).write_text(pagina_questao886(),encoding='utf-8')
    dados={k:getattr(c,k) for k in ['FERRAMENTAS','MULTIMIDIA','CHECKLIST','MODULOS','RECURSOS','EXERCICIOS','TRILHAS','EXEMPLO_PLANO','ETAPAS_MEDIACAO','CONCEITO_MEDIACAO','REVISAO_PLANEJAMENTO','CHECKLIST_PLANEJAMENTO','IMAGEM_INTERVALO','PROJETO','PROJETO_CONFIG','HISTORICO_IA']}
    dados['LABORATORIO']={'versao':lab.VERSAO,'trilhas':lab.TRILHAS,'niveis':lab.NIVEIS,'principais':lab.PRINCIPAIS,'missoes':lab.MISSOES,'selos':lab.SELOS,'percursos':lab.PERCURSOS,'desafios':lab.DESAFIOS,'projeto_integrador':lab.PROJETO}
    (ROOT/'conteudos/programa.json').write_text(json.dumps(dados,ensure_ascii=False,indent=2),encoding='utf-8')
    print('HTMLs gerados. Exercícios:',len(c.EXERCICIOS),'| prompts de recursos:',len(c.RECURSOS))

def atualizar_cards_laboratorio():
    """Troca apenas os oito cards de continuidade na oficina já existente."""
    path=ROOT/'oficina.html';original=path.read_text(encoding='utf-8');gerado=oficina()
    for n in range(1,9):
        padrao=re.compile(r'<section class="panel continuidade continuidade-trilha" aria-labelledby="m'+str(n)+r'-continuar">.*?</section>',re.S)
        novo=padrao.findall(gerado)
        if len(novo)!=1:raise ValueError(f'Esperado um card fonte para a Trilha {n}; encontrados {len(novo)}.')
        original,quantidade=padrao.subn(novo[0],original,count=1)
        if n==8 and quantidade==0:
            # A versão orientativa do módulo 8 não tinha card de continuidade.
            # Insere o card correspondente após as orientações do facilitador.
            limite=original.find('id="modulo-8"')
            fim=re.search(r'(<details class="facilitador".*?</details></section>)(</div>)',original[limite:],re.S)
            if fim:
                inicio=limite+fim.start();termino=limite+fim.end()
                original=original[:inicio]+fim.group(1)+novo[0]+fim.group(2)+original[termino:]
                quantidade=1
        if quantidade!=1:raise ValueError(f'Esperado um card existente para a Trilha {n}; encontrados {quantidade}.')
    path.write_text(original,encoding='utf-8')
    print('Somente os oito cards de continuidade da Oficina foram atualizados.')

def gerar_laboratorio():
    (ROOT/'exercicios-praticos.html').write_text(laboratorio(),encoding='utf-8')
    atualizar_cards_laboratorio()
    inicio_path=ROOT/'index.html';inicio_html=inicio_path.read_text(encoding='utf-8')
    inicio_html=inicio_html.replace('54 exercícios em oito trilhas e um projeto integrador, para fazer em casa.','Jornada com 16 missões principais, 16 opcionais e um Projeto Integrador.').replace('Jornada com oito trilhas, 32 missões e um Projeto Integrador.','Jornada com 16 missões principais, 16 opcionais e um Projeto Integrador.')
    inicio_path.write_text(inicio_html,encoding='utf-8')
    dados=json.loads((ROOT/'conteudos/programa.json').read_text(encoding='utf-8'))
    dados['LABORATORIO']={'versao':lab.VERSAO,'trilhas':lab.TRILHAS,'niveis':lab.NIVEIS,'principais':lab.PRINCIPAIS,'missoes':lab.MISSOES,'selos':lab.SELOS,'percursos':lab.PERCURSOS,'desafios':lab.DESAFIOS,'projeto_integrador':lab.PROJETO}
    (ROOT/'conteudos/programa.json').write_text(json.dumps(dados,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Laboratório gerado:',len(lab.TRILHAS),'trilhas,',len(lab.MISSOES),'missões; histórico antigo separado.')

def atualizar_oficina_modulo8():
    """Atualiza só a etapa 8 e seus rótulos no HTML já existente da oficina."""
    caminho=ROOT/'oficina.html'
    atual=caminho.read_text(encoding='utf-8')
    gerado=oficina()
    inicio='<div class="modulo-grupo etapa" id="modulo-8"'
    fim='<nav class="toolbar" aria-label="Anterior e próxima etapa">'
    def limites(documento):
        a=documento.index(inicio)
        b=documento.index(fim,a)
        return a,b
    a,b=limites(atual)
    c,d=limites(gerado)
    atualizado=atual[:a]+gerado[c:d]+atual[b:]
    padrao=r'<a href="#modulo-8">[^<]*</a>'
    rotulos=re.findall(padrao,gerado)
    if len(rotulos)!=2 or len(re.findall(padrao,atualizado))!=2:
        raise ValueError('Esperados dois rótulos do Módulo 8: cronograma e menu.')
    rotulos=iter(rotulos)
    atualizado=re.sub(padrao,lambda _:next(rotulos),atualizado)
    caminho.write_text(atualizado,encoding='utf-8')
    print('Módulo 8 de oficina.html atualizado; demais conteúdos e páginas preservados.')

if __name__=='__main__':
    if sys.argv[1:]==['--oficina']:
        atualizar_oficina_modulo8()
    elif sys.argv[1:]==['--guia']:
        (ROOT/'guia-pratico.html').write_text(guia(),encoding='utf-8')
        (ROOT/'biblioteca-prompts.html').write_text(biblioteca_prompts(),encoding='utf-8')
        (ROOT/'galeria-exemplos.html').write_text(pagina_galeria(),encoding='utf-8')
        print('Guia, Biblioteca de Prompts e Galeria de Exemplos atualizados; Oficina e Laboratório preservados.')
    elif sys.argv[1:]==['--laboratorio']:
        gerar_laboratorio()
    elif not sys.argv[1:]:
        gerar()
    else:
        raise SystemExit('Uso: py -3.13 scripts/gerar_site.py [--oficina|--guia|--laboratorio]')
