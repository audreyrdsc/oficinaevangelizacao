"""Tutoriais autorais de materiais criativos para o módulo 5 da oficina."""

CONTEXTO = (
    'Escreva em português do Brasil. Contexto editável: encontro de Evangelização Espírita '
    'com 12 crianças de 7 a 9 anos; tema: caridade no cotidiano; objetivo: reconhecer '
    'uma atitude de auxílio e explicar como praticá-la respeitando a outra pessoa, sem humilhá-la. '
    'Use personagens e situações fictícias. Não solicite dados pessoais nem relatos íntimos. '
    'A participação deve ser voluntária, com possibilidade de observar ou passar a vez. '
    'Diferencie a criação autoral de conteúdo doutrinário. Não invente citações ou referências; '
    'se utilizar uma referência doutrinária, indique onde conferi-la na obra original e '
    'sinalize o que depende de conferência humana.\n\n'
)

ENTREGA = (
    '\n\nAo final, pergunte se desejo gerar um PDF pronto para impressão, imagens PNG em '
    'alta resolução ou ambos e aguarde minha resposta. Somente depois, gere os formatos '
    'escolhidos. Inclua todas as páginas necessárias; para PNG, entregue uma imagem por '
    'página e identifique a sequência. Use texto legível e bom contraste. Apresente links '
    'separados e identificados apenas para arquivos realmente criados. Se não puder gerar '
    'algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e '
    'forneça um HTML completo com o material diagramado, pronto para salvar, abrir no '
    'navegador e imprimir. Não afirme que uma descrição ou um roteiro é um arquivo de mídia pronto.'
)

RECURSOS = [
    {
        'id': 'historia-caminhos',
        'titulo': 'História com caminhos diferentes',
        'finalidade': 'Criar um pequeno livro ilustrado que permita explorar escolhas e consequências, ouvindo diferentes ideias sobre como oferecer ajuda com respeito.',
        'materiais': 'Livro impresso ou exibido em tela; folhas e lápis opcionais para registrar outra continuação.',
        'tempo': '12 minutos de aplicação: 4 de apresentação e leitura até a escolha, 5 para explorar as duas continuações e dialogar, 3 de fechamento.',
        'passos': [
            'Ajuste o público, o tema e o objetivo no prompt; copie e envie à ferramenta escolhida.',
            'Revise o texto e as ilustrações. Leia em voz alta para conferir a duração e verifique se as duas escolhas têm consequências plausíveis, sem ridicularizar personagens.',
            'Depois de conferir o conteúdo, escolha PDF, PNG ou ambos quando a IA perguntar. Confira a ordem e a legibilidade das seis páginas.',
            'Leia as três primeiras páginas e faça uma pausa. Acolha as escolhas e justificativas; depois leia as duas continuações, sem votação para escolher a resposta certa.',
            'Converse a partir da última página. Aceite fala, desenho, apontamento ou observação e retome como perguntar antes de ajudar.',
        ],
        'pedido': (
            'Crie um pequeno livro ilustrado de seis páginas, com uma história autoral de '
            '250 a 350 palavras no total. Ana e Lucas são personagens fictícios. Organize: '
            'página 1, apresentação das personagens e do ambiente; página 2, uma situação '
            'cotidiana em que alguém pode precisar de ajuda; página 3, pausa para duas '
            'escolhas possíveis; página 4, continuação da escolha A; página 5, continuação '
            'da escolha B; página 6, encerramento aberto que retome as duas possibilidades '
            'sem tratar as páginas 4 e 5 como acontecimentos sucessivos. Identifique com '
            'clareza cada caminho. As duas escolhas devem ter consequências plausíveis, '
            'sem classificar personagens como bons ou maus, impor uma moral pronta ou '
            'usar recompensa como única motivação.\n\n'
            'Apresente o texto de cada página e uma descrição curta da ilustração, mantendo '
            'as personagens visualmente consistentes. Antes de gerar as ilustrações, '
            'pergunte qual único estilo desejo para todo o livro: aquarela ou cartoon, '
            'e aguarde minha escolha. Use exclusivamente o estilo escolhido em todas '
            'as imagens, sem misturar estilos nem alterná-los entre as páginas. '
            'Defina uma ficha visual de referência para cada personagem, com fisionomia, '
            'formato do rosto, tom de pele, olhos, cabelo, idade aparente, proporções '
            'corporais, roupas, cores e acessórios. Use essas mesmas referências em '
            'todas as imagens em que a personagem aparecer, sem redesenhá-la como '
            'outra pessoa nem alterar sua identidade visual. Varie apenas pose, '
            'expressão e enquadramento conforme a cena, preservando sua fisionomia '
            'e forma. Mantenha também uma referência comum para as paisagens, '
            'os ambientes e os objetos recorrentes: mesma organização espacial, '
            'formas, cores, proporções, paleta e iluminação compatível com a história. '
            'Preserve os elementos que reaparecerem, sem mudanças arbitrárias entre '
            'as imagens. Nas continuações alternativas, parta do mesmo cenário '
            'e das mesmas referências; altere apenas o que decorrer da escolha '
            'narrativa. Reutilize as referências visuais aprovadas quando a ferramenta '
            'permitir e confira a continuidade antes de apresentar o conjunto. '
            'Planeje páginas A4 verticais com '
            'texto curto, fonte ampla, bom contraste e ilustrações que complementem o texto. '
            'O produto é um livro de páginas sequenciais e alternativas, não cartões avulsos. '
            'Inclua, em uma folha separada para o facilitador, instruções de leitura '
            'compartilhada e três perguntas abertas: uma antes da escolha, uma sobre as '
            'consequências e uma sobre aplicação no cotidiano. Ofereça participação por '
            'fala, desenho, apontamento ou observação. Distribua 12 minutos entre leitura '
            '(4), exploração dos caminhos e diálogo (5) e fechamento (3). Primeiro '
            'apresente o conteúdo para revisão; deixe a geração dos arquivos para depois da escolha do formato.'
        ),
        'exemplo': 'Ana vê Lucas tentando organizar livros. No caminho A, ela pergunta se ele quer ajuda e os dois combinam o que fazer. No caminho B, ela começa a organizar sem perguntar; Lucas explica que estava separando os livros de outro modo, e Ana pode ouvi-lo e rever sua ação. Pergunta: como descobrir que ajuda seria bem-vinda?',
        'adaptacao': 'Substitua a situação por outra pertinente ao grupo. Leia o texto em voz alta, descreva as imagens e permita apontar uma possibilidade ou criar outra continuação. Não peça que alguém conte uma experiência pessoal.',
        'revisao': 'Os caminhos permitem refletir sobre escolhas e consequências? As imagens ajudam a compreender a história? O grupo pode propor uma terceira possibilidade sem ser corrigido por fugir do roteiro?',
    },
    {
        'id': 'percurso-cooperativo',
        'titulo': 'Jogo de percurso cooperativo',
        'finalidade': 'Construir um tabuleiro em que o grupo avance junto e converse sobre formas respeitosas de ajudar, sem competição eliminatória.',
        'materiais': 'Tabuleiro A4 horizontal impresso ou exibido em tela e um marcador compartilhado, como uma tampinha grande ou um círculo de papel.',
        'tempo': '12 minutos de aplicação: 2 de explicação, 8 de percurso e diálogo, 2 de fechamento. Não é necessário chegar ao fim para concluir a reflexão.',
        'passos': [
            'Ajuste o contexto no prompt e solicite o tabuleiro e as regras à IA. Confira o percurso, a numeração e a legibilidade antes de escolher os arquivos.',
            'Use um único marcador para o grupo, sem dado, pontuação individual ou eliminação. Apresente o objetivo comum: reunir ideias sobre como oferecer ajuda respeitando o outro.',
            'A cada rodada, mova o marcador uma casa. Nas casas com situações, leia o texto e abra uma conversa breve; avance após a oportunidade de escuta, sem exigir consenso nem uma resposta correta.',
            'Distribua convites de participação sem obrigar ninguém a falar. O facilitador pode mover o marcador e ler o texto, sem exigir deslocamento físico.',
            'Ao fim dos oito minutos, encerre o percurso na casa em que estiverem e reserve dois minutos para retomar uma ideia construída pelo grupo.',
        ],
        'pedido': (
            'Crie um jogo de percurso cooperativo para mesa ou projeção, com um tabuleiro '
            'A4 horizontal. Desenhe um caminho contínuo de 12 casas numeradas, com início '
            'na casa 1 e chegada na casa 12. Integre quatro situações fictícias curtas às '
            'casas 3, 6, 9 e 11, cada uma com uma pergunta aberta sobre oferecer ajuda '
            'respeitando a vontade da outra pessoa. As demais casas apenas conduzem o '
            'percurso. Mantenha as situações e as perguntas no próprio tabuleiro, sem '
            'baralho nem cartões de desafios. Use ilustrações simples, números claros, '
            'bom contraste e textos legíveis na impressão A4.\n\n'
            'O grupo usa um único marcador compartilhado, sem dado, pontuação individual, '
            'prêmios ou eliminação. A casa 1 é a posição inicial; a cada rodada, o marcador '
            'avança uma casa. Nas quatro casas com situações, o grupo conversa antes de '
            'continuar. O avanço não depende de acertar uma resposta nem de chegar a um '
            'consenso. O objetivo comum é reunir ideias sobre ajuda respeitosa. Não atribua '
            'qualidades morais a participantes. Permita falar, apontar, ouvir ou passar a vez.\n\n'
            'Apresente primeiro o mapa das 12 casas e, em folha separada, regras simples, '
            'materiais, montagem e orientações ao facilitador. Distribua 12 minutos: '
            '2 de explicação, 8 de percurso e diálogo e 2 de fechamento. Reserve cerca '
            'de um minuto para cada situação e permita encerrar na casa alcançada, sem '
            'exigir completar o percurso. Inclua uma pergunta final sobre o que o grupo '
            'descobriu. Ofereça alternativa sem deslocamento físico: o facilitador move '
            'o marcador conforme as contribuições do grupo. Primeiro apresente o conteúdo '
            'para revisão; deixe a geração dos arquivos para depois da escolha do formato.'
        ),
        'exemplo': 'Casa 3: uma criança tenta levar vários livros para a estante. Pergunta: como podemos descobrir se ela quer ajuda? O grupo pode propor perguntar, oferecer carregar parte dos livros ou respeitar a escolha de tentar sozinha. O marcador avança depois da conversa, sem premiar uma resposta.',
        'adaptacao': 'Amplie o tabuleiro ou projete-o; leia cada situação em voz alta. Use um marcador fácil de visualizar, sem exigir que participantes o manipulem. Reduza a quantidade de situações se o grupo precisar de mais tempo de escuta.',
        'revisao': 'As regras promovem cooperação? O texto cabe e pode ser lido no tabuleiro? O avanço acolhe diferentes contribuições e a escolha de passar a vez? Há tempo para conversar e fechar a atividade?',
    },
    {
        'id': 'paisagem-sonora',
        'titulo': 'Paisagem sonora de uma história',
        'finalidade': 'Criar uma narrativa com sons suaves produzidos pelo grupo, explorando escuta, cooperação e diferentes formas de expressão.',
        'materiais': 'História e roteiro sonoro escritos; folhas de papel e objetos cotidianos seguros, escolhidos após testar o volume. Áudio digital e gravação não são necessários.',
        'tempo': '12 minutos de aplicação: 2 de preparação, 3 de ensaio, 3 de apresentação e 4 de conversa.',
        'passos': [
            'Copie o prompt e ajuste o público, o tema e os recursos disponíveis. Confira a história, as pausas e a tabela de sons antes de escolher os formatos dos arquivos.',
            'Leia a narrativa em voz alta e ajuste-a para aproximadamente três minutos, incluindo as pausas. Teste todos os sons em volume baixo e retire os que causarem incômodo.',
            'Convide voluntários para narrar, produzir sons ou acompanhar o roteiro visual. Permita observar e passar a vez, sem obrigar ninguém a vocalizar, manipular objetos ou fechar os olhos.',
            'Combine um sinal visual para iniciar e parar cada som; faça um ensaio breve e conte a história. Não grave vozes ou imagens de participantes como parte da atividade.',
            'Converse sobre as escolhas das personagens e sobre como a cooperação ajudou a contar a história. Disponibilize o texto e as indicações visuais para acompanhar sem depender da audição.',
        ],
        'pedido': (
            'Crie uma narrativa autoral sobre ajuda respeitosa com duração aproximada de '
            'três minutos em leitura pausada, incluindo intervalos para sons. Organize uma '
            'paisagem sonora com até cinco tipos de sons suaves, produzidos com voz, papel '
            'ou objetos cotidianos seguros. Não utilize sustos, gritos, sons súbitos ou '
            'volume elevado. Sons e música devem apoiar a compreensão, sem encobrir a fala.\n\n'
            'Entregue a história completa e uma tabela de execução com cinco colunas: '
            'tempo aproximado, trecho de narração, som ou silêncio, objeto ou recurso '
            'necessário e papel voluntário responsável. Use intervalos que cubram '
            'aproximadamente três minutos e distribua papéis sem exigir que todas as '
            'pessoas produzam sons. Inclua sinais visuais de início e fim, orientações '
            'de ensaio e teste de volume, alternativa silenciosa e acompanhamento pelo '
            'texto escrito com descrições dos sons. Ninguém deve ser obrigado a falar, '
            'fechar os olhos, manipular objetos ou produzir ruídos. Não solicite gravações '
            'de vozes ou imagens dos participantes.\n\n'
            'Organize 12 minutos: 2 de preparação, 3 de ensaio, 3 de apresentação e 4 '
            'de conversa. Inclua três perguntas abertas sobre as escolhas das personagens '
            'e a colaboração na atividade, sem exigir relatos pessoais. A entrega '
            'principal é a história escrita e o roteiro sonoro em páginas A4, não um '
            'arquivo de áudio. Não gere áudio automaticamente: ele será opcional, apenas '
            'se eu o solicitar depois e se a ferramenta tiver capacidade de produzi-lo. '
            'Nesse caso, use voz sintética ou sons autorizados, informe o formato e '
            'mantenha a transcrição. Primeiro apresente o conteúdo para revisão; a '
            'escolha entre PDF e PNG refere-se às páginas da história e do roteiro visual.'
        ),
        'exemplo': 'Uma brisa suave, feita com uma folha de papel, acompanha Ana e Lucas no jardim. Ao ver um colega tentando juntar folhas caídas, eles param; o som cessa para ouvirmos: “Você quer ajuda?”. A pausa também participa da história. Pergunta: por que ouvir a resposta faz diferença?',
        'adaptacao': 'Use somente sons que o grupo considere confortáveis; combine um sinal para interrompê-los. Ofereça a versão silenciosa, leitura do texto e acompanhamento visual das entradas. A compreensão da história não deve depender de ouvir os efeitos.',
        'revisao': 'Os sons ajudam a compreender a história sem encobrir a narração? As pausas e entradas são viáveis? É possível participar e compreender em silêncio? As perguntas retomam o tema e as escolhas das personagens?',
    },
]

from mapa_virtudes import RECURSO as MAPA_VIRTUDES
RECURSOS.insert(2, MAPA_VIRTUDES)

for recurso in RECURSOS:
    recurso['prompt'] = CONTEXTO + recurso['pedido'] + ENTREGA
