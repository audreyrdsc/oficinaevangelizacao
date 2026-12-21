"""Catálogo editorial do ateliê: um material por vez, com escolhas progressivas."""
from publicos_modulo5 import FAIXAS, ORIENTACOES, PRIMEIRA_INFANCIA
from mapa_virtudes import RECURSO as MAPA

ENCERRAMENTO = 'Ao final, pergunte se desejo gerar um PDF pronto para impressão, imagens PNG em alta resolução ou ambos e aguarde minha resposta. Somente depois, gere os formatos escolhidos. Inclua todas as páginas necessárias; para PNG, entregue uma imagem por página e identifique a sequência. Use texto legível e bom contraste. Apresente links separados e identificados apenas para arquivos realmente criados. Se não puder gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com o material diagramado, pronto para salvar, abrir no navegador e imprimir. Não afirme que uma descrição ou um roteiro é um arquivo de mídia pronto.'

def numero(nome, rotulo, minimo, maximo, valor):
    return dict(nome=nome, rotulo=rotulo, tipo='number', min=minimo, max=maximo, valor=valor)

def texto(nome, rotulo, valor=''):
    return dict(nome=nome, rotulo=rotulo, tipo='text', valor=valor)

def tipo(id, titulo, instrucao, campos=()):
    return dict(id=id, titulo=titulo, instrucao=instrucao, campos=list(campos))

CATEGORIAS = [
    dict(id='historia', titulo='História', tipos=[
        tipo('linear', 'Linear', 'Crie uma história autoral com começo, desenvolvimento e encerramento aberto ao diálogo, com escolhas e consequências plausíveis. Evite moral pronta e recompensa como única motivação. Inclua três perguntas abertas e sugestões de ilustração.', [numero('palavras','Quantidade aproximada de palavras',100,1000,300)]),
        tipo('caminhos', 'Com caminhos diferentes', 'Organize seis páginas: apresentação, situação, duas escolhas, continuação A, continuação B e encerramento reflexivo. São dois caminhos alternativos, não acontecimentos sucessivos. Inclua três perguntas abertas e um guia de leitura.', [texto('personagens','Personagens da história','Ana e Lucas, personagens fictícios')]),
        tipo('sonorizada', 'Sonorizada', 'Crie uma narrativa e uma tabela com tempo, narração, som ou silêncio, objetos seguros e papéis voluntários. Use até cinco sons suaves, sinais visuais e uma alternativa silenciosa. PDF e PNG correspondem à narrativa e ao roteiro visual. Não gere áudio automaticamente.', [numero('minutos','Duração da narrativa (minutos)',1,5,3)]),
        tipo('quadrinhos', 'Em quadrinhos', 'Organize os quadros com enquadramento, ação, falas curtas e sequência clara. Mantenha consistência das personagens e balões legíveis. Inclua uma pergunta aberta de fechamento.', [numero('quadros','Quantidade de quadros',4,12,6)]),
    ]),
    dict(id='jogo', titulo='Jogo', tipos=[
        tipo('percurso', 'Percurso cooperativo', 'Crie um tabuleiro com caminho contínuo, início, chegada e desafios integrados ao percurso. Use um marcador compartilhado. Avance após a conversa, sem exigir resposta única ou consenso. Entregue regras, montagem, perguntas e guia do facilitador.', [numero('casas','Quantidade de casas',8,20,12)]),
        tipo('associacao', 'Associação', 'Crie pares de situações e possibilidades de cuidado, com regras cooperativas e perguntas abertas. Aceite associações alternativas justificadas e inclua um guia de possibilidades sem classificar participantes.', [numero('pares','Quantidade de pares',4,12,6)]),
        tipo('quebracabeca', 'Quebra-cabeça coletivo', 'Crie uma cena temática dividida em peças grandes, com molde de corte e imagem-guia. A montagem será compartilhada, sem corrida. Inclua perguntas sobre a cena e instruções de montagem e uso.', [numero('pecas','Quantidade de peças',4,24,12)]),
    ]),
    dict(id='mapa', titulo='Mapa', tipos=[
        tipo('virtudes', 'Das Virtudes', MAPA['pedido']),
        tipo('ideias', 'De ideias', 'Crie um mapa de ideias com tema central e ramos identificados por palavras e imagens. Reserve espaços para contribuições do grupo e inclua perguntas que convidem a relacionar os ramos.', [numero('ramos','Quantidade de ramos',3,8,5),texto('paisagens','Paisagens ou elementos desejados')]),
        tipo('descobertas', 'Percurso de descobertas', 'Crie um mapa com pontos numerados e caminhos conectados, pistas autorais, perguntas abertas e solução de localização. As descobertas devem ser compartilhadas em uma única expedição cooperativa, sem corrida nem eliminação.', [numero('pontos','Quantidade de pontos',4,12,8),texto('paisagens','Paisagens ou elementos desejados')]),
    ]),
    dict(id='teatro', titulo='Teatro', tipos=[
        tipo('sombras', 'Sombras', 'Entregue roteiro, falas, silhuetas grandes para recortar, cenário e orientações de montagem e apresentação com luz segura. Proponha diferentes desfechos e conversa final, com papéis voluntários.'),
        tipo('fantoches', 'Fantoches', 'Entregue roteiro, falas, moldes simples de fantoches, cenário e instruções de montagem com materiais acessíveis. Permita narrar, manipular ou observar, com participação voluntária.'),
        tipo('cenas', 'Cenas dialogadas', 'Entregue roteiro de cenas, falas e orientações simples de encenação. Inclua pausas para o grupo propor possibilidades e perguntas de fechamento, sem exigir exposição pessoal ou contato físico.'),
    ]),
    dict(id='livro', titulo='Livro', tipos=[
        tipo('ilustrado', 'Ilustrado', 'Crie um livro com conteúdo por página, ilustrações consistentes, capa e sequência clara. Identifique a capa na contagem de páginas e inclua perguntas para leitura compartilhada.', [numero('paginas','Quantidade de páginas, incluindo capa',2,16,6)]),
        tipo('sanfonado', 'Sanfonado', 'Crie um livro sanfonado com sequência visual, textos breves, marcas de dobra e instruções de montagem. Reserve espaço para contribuições do grupo.', [numero('partes','Quantidade de partes',4,12,6)]),
        tipo('coletivo', 'Coletivo', 'Crie um modelo de livro para construção coletiva, com capa, propostas por página e espaços para desenhos, escrita ou registro de falas pelo facilitador. Não preencha como se fossem produções reais dos participantes.', [numero('paginas','Quantidade de páginas, incluindo capa',2,16,6)]),
    ]),
    dict(id='visual', titulo='Material visual', tipos=[
        tipo('cards', 'Cards educativos', 'Crie cards com títulos curtos, até 25 palavras por card e ilustrações ou ícones simples. Combine situações, perguntas e mensagens autorais. Entregue organização para impressão e recorte.', [numero('cards','Quantidade de cards',4,20,6)]),
        tipo('painel', 'Painel para diálogo', 'Crie uma cena central significativa com diferentes pontos de vista e detalhes para observar. Apresente perguntas abertas separadas da imagem para mediar a conversa.', [numero('perguntas','Quantidade de perguntas abertas',2,6,3)]),
        tipo('infografico', 'Infográfico', 'Crie um infográfico com hierarquia clara, textos concisos, relações visuais e fontes quando pertinentes. Diferencie informações verificáveis e sugestões autorais.', [numero('blocos','Quantidade de blocos de informação',3,8,5)]),
    ]),
    dict(id='publicacao', titulo='Publicação', tipos=[
        tipo('jornal', 'Jornal do encontro', 'Crie um jornal com seções, perguntas, ilustrações e espaços para registros coletivos. Não invente relatos, entrevistas ou acontecimentos como se fossem reais.', [numero('paginas','Quantidade de páginas',2,8,4),texto('assuntos','Assuntos ou seções desejadas')]),
        tipo('fanzine', 'Fanzine', 'Crie um fanzine com expressão visual, textos autorais breves, propostas de participação e instruções simples de montagem. Evite imagens e textos de terceiros sem autorização.', [numero('paginas','Quantidade de páginas',2,8,4),texto('assuntos','Assuntos ou seções desejadas')]),
    ]),
    dict(id='papel', titulo='Papel e atividade de expressão', tipos=[
        tipo('carta', 'Papel de carta', 'Crie papéis de carta com decoração discreta, área ampla para expressão e instruções de impressão. Preserve as linhas regulares quando solicitadas.', [numero('versoes','Quantidade de versões',1,5,1),dict(nome='linhas',rotulo='Incluir linhas para escrita',tipo='checkbox',valor=True),numero('quantidade_linhas','Quantidade de linhas',5,40,25)]),
        tipo('atividade', 'Folha de atividade', 'Crie folhas com situações fictícias e propostas de reflexão. Reserve espaço adequado às formas de resposta escolhidas e inclua orientações de aplicação e síntese coletiva voluntária.', [numero('paginas','Quantidade de páginas',1,5,1),dict(nome='escrita',rotulo='Resposta por escrita',tipo='checkbox',valor=True),dict(nome='desenho',rotulo='Resposta por desenho',tipo='checkbox',valor=True)]),
    ]),
    dict(id='apresentacao', titulo='Apresentação', tipos=[
        tipo('slides', 'Slides', 'Crie slides 16:9 com títulos claros, pouco texto por tela, ilustrações pertinentes e perguntas abertas. Inclua notas do facilitador separadas dos slides.', [numero('slides','Quantidade de slides',3,12,5)]),
    ]),
]
for categoria in CATEGORIAS:
    if categoria['id']=='teatro':
        for item in categoria['tipos']:
            item['campos']=[numero('personagens','Quantidade de personagens',2,6,3),numero('cenas','Quantidade de cenas',2,6,3),numero('minutos','Duração de aplicação (minutos)',5,30,10)]

TEMAS = ['Caridade e solidariedade','Amor ao próximo','Convivência','Respeito','Perdão','Gratidão','Família','Cooperação','Cuidado com a natureza','Outro']
ESTILOS = ['Aquarela','Cartoon','Lápis de cor','Colagem','Guache','Minimalista editorial']
PALETAS = ['Suave e acolhedora','Vibrante com contraste','Econômica para impressão']
FORMATOS = ['A4 vertical','A4 horizontal','A3 horizontal']
CENARIOS = ['Nenhum específico','Casa','Centro espírita','Escola','Cidade','Campo','Floresta','Praia','Personalizado']
MOMENTOS = ['Acolhimento','Resgate','Problematização','Sistematização','Síntese','Encerramento']
ACESSIBILIDADE = ['Leitura pelo facilitador','Texto ampliado','Linguagem simples','Resposta oral','Resposta por desenho','Resposta por apontamento','Participação sem deslocamento','Menor quantidade de estímulos visuais']
PERMANENTE = 'Use bom contraste e texto legível. Garanta participação voluntária e alternativas de expressão, sem exigir relatos pessoais ou dados identificáveis. Nos jogos e propostas coletivas, favoreça cooperação e apoio, sem corrida, eliminação ou classificação moral. Diferencie criação autoral de conteúdo doutrinário e sinalize o que exige conferência humana. Adapte a complexidade ao público, preservando a finalidade pedagógica; em citações, preserve sempre a literalidade.'
CONTINUIDADE = 'Use exclusivamente o estilo escolhido em todas as imagens. Preserve fisionomia, proporções, roupas, cores, acessórios, cenários e objetos recorrentes. Defina referências visuais e reutilize-as entre páginas; varie pose, expressão e enquadramento conforme a narrativa, sem alterar a identidade das personagens.'
REVISAO = 'Apresente primeiro o conteúdo completo para revisão, organizado por página, cena ou componente conforme o material. Inclua instruções de preparação e aplicação e perguntas de reflexão pertinentes. Não gere arquivos antes da revisão e da escolha final dos formatos. Identifique o material e a sequência de todas as páginas; separe soluções e notas do facilitador quando necessário.'
TEMPLATE = '''Escreva em português do Brasil. Atue como assistente de criação de um material pedagógico para a Evangelização Espírita.

PÚBLICO E FINALIDADE
{contexto}

MATERIAL ESCOLHIDO
{material}

APARÊNCIA E CONTINUIDADE VISUAL
{visual}

PARTICIPAÇÃO E ACESSIBILIDADE
{acessibilidade}

REFERÊNCIAS E ANEXOS
{referencias}

REVISÃO DO CONTEÚDO
{revisao}

{encerramento}'''

INICIAL = dict(publico='Infância',faixa=FAIXAS['Infância'][4],participantes=12,tema=TEMAS[0],objetivo='Reconhecer uma atitude de ajuda e explicar como praticá-la respeitando a outra pessoa',momento='Problematização',categoria='historia',tipo='linear',estilo=ESTILOS[0],paleta=PALETAS[0],formato=FORMATOS[0],cenario=CENARIOS[0])

def prompt_inicial():
    return TEMPLATE.format(
        contexto='Público: Infância; faixa etária: '+INICIAL['faixa']+'. Participantes: 12.\nTema: '+INICIAL['tema']+'.\nObjetivo: '+INICIAL['objetivo']+'.\nMomento de utilização: Problematização.\n'+ORIENTACOES['Infância'],
        material='Categoria: História. Tipo: Linear.\nQuantidade aproximada de palavras: 300.\n'+CATEGORIAS[0]['tipos'][0]['instrucao'],
        visual='Estilo único: Aquarela. Paleta: Suave e acolhedora. Formato: A4 vertical.\nCenário: Nenhum específico.\n'+CONTINUIDADE,
        acessibilidade=PERMANENTE,
        referencias='Crie conteúdo autoral. Não invente citações ou referências e não apresente criações como trechos de uma obra. Referências informadas não equivalem a fontes verificadas.',
        revisao=REVISAO,encerramento=ENCERRAMENTO)

CONFIG = dict(categorias=CATEGORIAS,faixas=FAIXAS,orientacoes=ORIENTACOES,primeiraInfancia=PRIMEIRA_INFANCIA,temas=TEMAS,estilos=ESTILOS,paletas=PALETAS,formatos=FORMATOS,cenarios=CENARIOS,momentos=MOMENTOS,acessibilidade=ACESSIBILIDADE,inicial=INICIAL,permanente=PERMANENTE,continuidade=CONTINUIDADE,revisao=REVISAO,encerramento=ENCERRAMENTO,template=TEMPLATE)
