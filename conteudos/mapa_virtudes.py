"""Proposta autoral cooperativa; as citações serão selecionadas na edição anexada."""

LOCAIS = [
    ('A1', 'Campo das Sementes', 'Paciência'),
    ('D1', 'Cidade das Janelas', 'Respeito'),
    ('G1', 'Floresta dos Encontros', 'Solidariedade'),
    ('A4', 'Rio das Pontes', 'Perdão'),
    ('G4', 'Montanhas dos Passos', 'Perseverança'),
    ('A7', 'Deserto da Partilha', 'Generosidade'),
    ('D7', 'Mar da Escuta', 'Empatia'),
    ('G7', 'Manguezal das Conexões', 'Cooperação'),
    ('D4', 'Jardim do Encontro', 'Amor'),
]

RECURSO = {
    'id': 'mapa-virtudes',
    'titulo': 'Mapa das Virtudes',
    'pdf': 'materiais/referencias/o-evangelho-segundo-o-espiritismo.pdf',
    'participantes': True,
    'finalidade': 'Explorar, em uma única expedição cooperativa, atitudes relacionadas às virtudes a partir de citações literais de O Evangelho segundo o Espiritismo. As descobertas conduzem ao amor, no centro do mapa.',
    'materiais': 'Uma edição legível de O Evangelho segundo o Espiritismo, de Allan Kardec, para anexar à IA; mapa A3 ou duas folhas A4, 16 cards de pistas, oito peças do quebra-cabeça final e nove abas ou envelopes. Prepare recortes e montagem antes do encontro e use peças grandes e seguras.',
    'tempo': '30 a 40 minutos de aplicação completa, como referência ajustável: 5 de acolhimento e explicação, 15 a 20 de exploração das pistas, 5 de montagem final e 5 a 10 de diálogo. Na oficina de 25 minutos, escolha preparar uma parte do material; a aplicação com o grupo ocorrerá depois.',
    'passos': [
        'Escolha o público, a faixa etária quando aplicável e a quantidade de participantes. Anexe à ferramenta uma única edição legível do livro e copie o prompt. O formulário não anexa nem envia arquivos.',
        'Confira no livro os oito trechos das virtudes e o trecho de encerramento sobre o amor, suas referências e a autoria interna. Leia o contexto de cada passagem antes de aprovar os fragmentos.',
        'Quando a IA perguntar, escolha PDF, PNG ou ambos. Confira a impressão, a grade do mapa, a recomposição dos pares e a solução em D4. Recorte e monte os materiais antes de utilizá-los.',
        'Apresente o convite: vamos descobrir juntos diferentes maneiras de cuidar e reunir caminhos que se encontram no amor. Com 5 a 8 participantes, use um único círculo; de 9 a 20, forme núcleos de apoio equilibrados de três ou quatro pessoas, todos na mesma expedição.',
        'Compartilhe as pistas. Cada par recompõe um trecho literal: um card indica a coluna e o outro a linha. O grupo lê, procura o ponto correspondente e abre sua aba, que revela uma virtude, uma pergunta de reflexão e uma peça final.',
        'Ofereça leitura, pistas e tempo de escuta. Os cards e as informações podem circular entre todos; ninguém perde a vez nem precisa acertar sozinho. Convide a assumir ou alternar papéis voluntários, inclusive acompanhar a conversa sem manipular peças.',
        'Junte as oito peças para descobrir D4 e um coração. Abra o Jardim do Encontro, leia o trecho sobre o amor e disponha as virtudes ao redor do centro como uma flor coletiva. Converse sobre como cada atitude pode expressar cuidado no cotidiano.',
    ],
    'locais': LOCAIS,
    'pedido': (
        'Prepare a atividade Mapa das Virtudes — caminhos que se encontram no amor. '
        'Antes de selecionar qualquer citação, verifique se uma edição em português de '
        'O Evangelho segundo o Espiritismo, de Allan Kardec, está anexada e pode ser lida. '
        'Se o arquivo estiver ausente, solicite apenas o livro e aguarde. Se estiver '
        'ilegível, informe a dificuldade, peça uma versão legível e aguarde. Não prossiga '
        'com citações de memória ou sem conferência direta no arquivo. Use somente essa '
        'edição e identifique tradução, editora, edição e ano conforme os dados realmente '
        'disponíveis. Não invente dados bibliográficos.\n\n'
        'Selecione oito trechos curtos, contínuos e compreensíveis em seu contexto que '
        'sustentem a reflexão sobre as oito virtudes abaixo, mais um trecho sobre o amor '
        'para o encerramento. A associação deve ser justificada pelo conteúdo, mesmo '
        'quando a passagem não utilizar literalmente o nome da virtude. Não force uma '
        'associação: se não encontrar passagem pertinente ou não puder conferi-la, '
        'indique a pendência e aguarde a revisão antes de gerar os materiais finais. '
        'Identifique capítulo, item, página impressa e página do PDF quando disponíveis, '
        'além da autoria interna de mensagens assinadas ou de passagens evangélicas '
        'reproduzidas no livro. Não atribua indistintamente todas as falas a Kardec.\n\n'
        'Crie 16 cards, em oito pares. Divida cada um dos oito trechos em exatamente '
        'duas partes consecutivas, em uma fronteira entre palavras. Ao juntá-las, '
        'reproduza o trecho integral selecionado, com as mesmas palavras, grafia, '
        'acentuação e pontuação da edição. Não modernize a linguagem, complete frases, '
        'una passagens distintas nem apresente paráfrases como citações. Adapte ao '
        'público somente as explicações autorais e a mediação; a literalidade das '
        'citações deve permanecer mesmo quando a estrutura da atividade for simplificada. '
        'Use molduras e tipografia para separar as citações dos campos de jogo. '
        'No primeiro fragmento, indique a coluna; no segundo, a linha, sempre fora '
        'das aspas e do texto citado. No verso, coloque um identificador discreto '
        'do par e a referência completa; não revele a solução na frente.\n\n'
        'Desenhe um mapa de cenário diverso com grade discreta e legível: colunas '
        'A a G, da esquerda para a direita, e linhas 1 a 7, de cima para baixo. '
        'Marque um único ponto de descoberta em cada uma destas células: '
        + '; '.join(coordenada + ', ' + paisagem + ', ' + virtude for coordenada, paisagem, virtude in LOCAIS)
        + '. Inclua campo, cidade, floresta, rio, montanhas, deserto, mar e manguezal, '
        'com caminhos e cursos de água visualmente conectados. Use uma única linguagem '
        'visual, paisagens coerentes e texto legível. O mapa é uma fantasia pedagógica, '
        'não uma representação geográfica real. As associações entre paisagens e '
        'virtudes são criação pedagógica, não uma classificação doutrinária.\n\n'
        'Cada uma das oito localizações externas terá uma aba ou envelope com o nome '
        'da virtude, uma pergunta aberta identificada como criação do facilitador e '
        'uma peça do quebra-cabeça final. As oito peças, montadas sobre uma base com '
        'contorno de encaixe, devem revelar D4 e um coração. Não use uma frase '
        'inventada como se fosse citação para indicar a localização final. Em D4, '
        'coloque a aba Amor e o nono trecho literal, com referência. Disponha ao '
        'redor do centro os oito selos de virtudes, formando uma flor coletiva. '
        'Trabalhe o amor como elemento integrador da proposta, sem classificar o '
        'valor moral dos participantes nem afirmar que conquistaram uma qualidade espiritual.\n\n'
        'Todos participam de uma única expedição. Não use pontuação, corrida, '
        'eliminação, vencedor individual ou comparação entre núcleos. Todos podem '
        'compartilhar cards, pedir leitura e receber pistas, sem exigir consenso '
        'sobre uma interpretação. Preserve os oito pares para qualquer quantidade '
        'selecionada; não exija um card por pessoa. Com 5 a 8 participantes, '
        'trabalhe em um único círculo. Com 9 a 20, distribua em núcleos de apoio '
        'de três ou quatro pessoas, equilibrados, e informe os tamanhos exatos '
        'cuja soma corresponda à quantidade selecionada. Todos compartilham '
        'descobertas com o grupo inteiro. Proponha papéis voluntários e alternados '
        'de leitura, conexão de fragmentos, localização no mapa, montagem e '
        'acompanhamento da conversa, sem deixar alguém sem possibilidade de participar.\n\n'
        'Para quem ainda não lê, ofereça leitura do facilitador e apoio visual. '
        'Para bebês e crianças pequenas, use uma exploração acompanhada de poucas '
        'paisagens, sem exigir leitura ou solução do quebra-cabeça e sem peças '
        'pequenas. Para jovens e pais, adapte situações e perguntas ao público, '
        'mantendo as citações literais. Permita explorar o mapa em mesa ou '
        'projeção, sem exigir deslocamento físico. Preveja de 30 a 40 minutos '
        'para a aplicação completa, com alternativas de redução e retomada.\n\n'
        'Primeiro apresente o conteúdo para revisão: os nove trechos e suas '
        'referências, oito pares de fragmentos com coordenadas, uma tabela de '
        'soluções, nove conteúdos de abas e roteiro do facilitador com regras, '
        'distribuição das pessoas e perguntas abertas. A solução física de '
        'fragmentos tem conferência no guia; a conversa admite diferentes ideias. '
        'Depois da revisão e da escolha dos formatos, prepare um mapa A3 '
        'horizontal, alternativa em duas folhas A4 com marcas de montagem, '
        'os 16 cards com frente e verso alinhados e orientação de impressão, '
        'oito peças e base do quebra-cabeça, selos, conteúdos das abas e guia '
        'com referências. Separe materiais dos participantes e soluções do '
        'facilitador. Confira a recomposição literal dos pares, as coordenadas, '
        'o encaixe em D4 e a legibilidade. Não gere os arquivos antes de '
        'consultar o livro, submeter o conteúdo à revisão e aguardar minha '
        'escolha de PDF, PNG ou ambos.'
    ),
    'exemplo': 'Um par de fragmentos conferidos na edição anexada recompõe um trecho relacionado à paciência. Nos campos gráficos separados, os cards indicam coluna A e linha 1. O grupo encontra A1, abre o Campo das Sementes e conversa: como respeitar o tempo de quem está aprendendo? Essa pergunta é autoral; nenhum trecho do livro é reproduzido neste exemplo sem conferência na edição.',
    'adaptacao': 'Ajuste a mediação ao público e à quantidade escolhidos. Leia os trechos em voz alta, descreva as paisagens e ofereça texto ampliado e bom contraste. As citações permanecem literais; explicações acessíveis ficam separadas. Para crianças pequenas, explore poucas paisagens com um adulto, usando peças grandes e sem exigir solução das pistas.',
    'revisao': 'Cada fragmento foi conferido no livro e sua junção preserva exatamente o trecho escolhido? As referências e a autoria interna estão corretas? Coluna e linha levam ao ponto esperado? As oito peças revelam D4? Todos podem contribuir, pedir apoio ou passar a vez, sem competição nem classificação moral?',
}
