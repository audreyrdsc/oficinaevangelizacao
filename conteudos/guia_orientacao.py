"""Conteúdo editorial exclusivo do Guia de Orientação do Evangelizador."""

TITULO = 'Guia de Orientação do Evangelizador'
SUBTITULO = 'Inteligência Artificial aplicada à Evangelização Espírita'

USOS = [
    ('Planejamento de encontros', 'Organizar ideias, objetivos, tempos e alternativas de participação.'),
    ('Pesquisa e estudo', 'Levantar perguntas e fontes para conferência direta.'),
    ('Histórias', 'Esboçar narrativas fictícias adequadas ao grupo.'),
    ('Imagens', 'Explorar descrições e ilustrações com licença conferida.'),
    ('Apresentações', 'Estruturar slides a partir de conteúdo já revisado.'),
    ('Materiais impressos', 'Preparar textos e elementos para diagramação e teste de impressão.'),
    ('Áudio, música e vídeo', 'Planejar roteiros e recursos com direitos e acessibilidade revisados.'),
    ('Adaptação pedagógica', 'Propor linguagem e formatos alternativos sem expor participantes.'),
]

PEDIDOS = [
    ('Contexto', 'Explique o tema e a situação educativa.'),
    ('Público', 'Informe a etapa ou faixa adotada pela FEAP, sem identificar pessoas.'),
    ('Objetivo', 'Diga o que os participantes devem compreender ou discutir.'),
    ('Formato', 'Indique texto, quadro, roteiro, card ou outro produto.'),
    ('Restrições', 'Defina duração, extensão, recursos, limites éticos e fontes disponíveis.'),
    ('Revisão', 'Peça indicação de dúvidas, fontes a conferir e critérios de adequação.'),
]

# Bebês e pré-adolescentes são recortes da Infância no material institucional.
PUBLICOS = [
    ('Bebês', 'Infância • Bebê (0–2 anos)', 'Falas curtas, concretas e acolhedoras.', 'Objetos seguros, imagens simples, canto e interação presencial.', 'Sem telas como substitutas do vínculo; observar sinais e ritmo do grupo.', 'Descrição oral de imagens e estímulos sensoriais adequados.', 'Selecionar, mediar e acompanhar cada experiência.'),
    ('Infância', 'Infância • 2–10 anos', 'Frases claras, histórias breves e perguntas abertas.', 'Narrativas, desenhos, jogos cooperativos e materiais manuais.', 'Conferir compreensão, tempo e possibilidade de participação.', 'Texto legível, contraste e modos oral, visual ou tátil de resposta.', 'Escutar, contextualizar e adaptar sem expor crianças.'),
    ('Pré-adolescência', 'Infância • 3º Ciclo (11–12 anos)', 'Linguagem respeitosa, sem infantilização.', 'Situações fictícias, comparação de ideias e diálogo.', 'Evitar rótulos e interpretações automáticas de comportamento.', 'Oferecer leitura clara e participação oral ou escrita.', 'Facilitar reflexão e preservar autonomia crescente.'),
    ('Juventude', 'Juventude • 13–21 anos', 'Diálogo aberto, exemplos contextualizados e fontes explícitas.', 'Debates, pesquisa orientada, mídia e produção autoral.', 'Distinguir opinião, evidência e referência doutrinária.', 'Legendas, transcrição e escolha de meios de expressão.', 'Mediar a análise crítica e respeitar a voz dos jovens.'),
    ('Pais e responsáveis', 'Pais e responsáveis', 'Linguagem direta e espaço para experiências sem exposição.', 'Estudo, conversa e planejamento de ações educativas.', 'Não usar IA para julgar famílias ou pessoas.', 'Materiais legíveis e formatos alternativos de acesso.', 'Acolher, escutar e relacionar fontes à prática cotidiana.'),
]

ERROS = [
    ('Citação sem fonte', 'Há frase atribuída a autor sem obra e localização.', 'Localizar o texto original ou apresentar a ideia como síntese própria.'),
    ('Referência inexistente', 'Capítulo, questão ou link não é encontrado.', 'Consultar catálogo e obra original; retirar a referência não confirmada.'),
    ('Linguagem inadequada à idade', 'Termos abstratos ou tom infantilizado para o grupo.', 'Reescrever com exemplos e vocabulário adequados à etapa.'),
    ('Duração incorreta', 'A soma dos momentos excede o encontro.', 'Somar tempos, reduzir etapas e reservar espaço para diálogo.'),
    ('Atividade sem objetivo', 'A tarefa não se liga ao que se pretende aprender.', 'Definir o objetivo e escolher recurso que o apoie.'),
    ('Imagem com estereótipos', 'Pessoas ou papéis aparecem de modo repetitivo ou inferiorizante.', 'Revisar descrição e representação; substituir a imagem se necessário.'),
    ('Texto complexo', 'Períodos longos e muitas ideias por parágrafo.', 'Dividir, explicar termos e testar a leitura com o público.'),
    ('Baixa legibilidade', 'Fonte pequena, contraste fraco ou texto sobre imagem.', 'Aumentar fonte, melhorar contraste e testar impressão.'),
    ('Dados pessoais expostos', 'Nome, foto, voz, saúde ou relato permite identificar alguém.', 'Remover o dado e usar situação fictícia ou anonimização efetiva.'),
    ('Imagem ou voz sem autorização', 'Não há registro de licença ou permissão pertinente.', 'Trocar por recurso próprio ou licenciado e guardar a comprovação.'),
    ('Resposta genérica', 'Não considera público, objetivo ou recursos disponíveis.', 'Acrescentar contexto, formato, limites e critérios ao pedido.'),
    ('Imprecisão doutrinária', 'Afirmação não corresponde à fonte indicada.', 'Ler a passagem e seu contexto; corrigir ou excluir a afirmação.'),
    ('Material sem acessibilidade', 'Imagem sem descrição ou vídeo sem legenda.', 'Oferecer texto alternativo, legenda, transcrição ou recurso equivalente.'),
]

FLUXOS = [
    ('Planejamento', ('Tema', 'Público', 'Objetivo', 'Fontes', 'Planejamento', 'Revisão humana')),
    ('Produção de materiais', ('Finalidade', 'Escolha do recurso', 'Produção', 'Revisão', 'Utilização')),
    ('Verificação doutrinária', ('Afirmação', 'Localização da fonte', 'Conferência', 'Contextualização')),
    ('Uso responsável', ('Proteger informações', 'Utilizar a IA', 'Verificar resultados', 'Revisar', 'Compartilhar com responsabilidade')),
]

# Identificador de recurso já existente, finalidade e natureza do modelo.
MODELOS = [
    ('Planejamento', 'planejamento', 'Organizar objetivo, etapas, tempo e revisão. Modelo editorial.'),
    ('História', 'historia', 'Preparar narrativa fictícia para diálogo. Sugestão de produção.'),
    ('Card educativo', 'cards', 'Sintetizar uma mensagem com legibilidade. Modelo visual.'),
    ('Apresentação', 'slides', 'Distribuir ideias em telas acessíveis. Sugestão de produção.'),
    ('Folha de atividade', 'impressao', 'Prever escrita, desenho e teste A4. Modelo editorial.'),
    ('Roteiro de áudio', 'audio', 'Aprovar texto antes da gravação. Sugestão de produção.'),
    ('Roteiro de vídeo', 'video', 'Planejar cenas, falas e acessibilidade. Sugestão de produção.'),
    ('Referência doutrinária', 'estudo', 'Conferir obra, questão, contexto e evidências antes da síntese. Modelo de consulta.'),
]

CATEGORIAS = [
    ('Pesquisa e doutrina', ('Pesquisa', 'Estudo doutrinário')),
    ('Planejamento e mediação', ('Planejamento', 'Mediação dialógica', 'Avaliação e revisão')),
    ('Histórias e atividades', ('Histórias', 'Dinâmicas', 'Jogos', 'Atividades')),
    ('Visual e gráfico', ('Imagens', 'Quadrinhos', 'Infográficos', 'Cards', 'Papéis de carta')),
    ('Apresentação e impressão', ('Slides', 'Impressão')),
    ('Áudio e música', ('Áudios', 'Músicas')),
    ('Vídeo', ('Vídeos',)),
]

NECESSIDADES = [
    ('Preciso planejar um encontro', 'modelos'),
    ('Preciso pesquisar uma questão de Kardec', 'fidelidade-doutrinaria'),
    ('Preciso adaptar uma história', 'publicos'),
    ('Preciso criar uma imagem', 'biblioteca'),
    ('Preciso revisar um vídeo', 'erros-frequentes'),
    ('Preciso escolher uma ferramenta', 'ferramentas'),
    ('Preciso conferir uma referência', 'fidelidade-doutrinaria'),
    ('Preciso proteger dados pessoais', 'etica-seguranca'),
    ('Preciso revisar um material', 'erros-frequentes'),
]
