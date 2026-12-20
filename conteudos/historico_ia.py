"""Histórico compartilhado pelo HTML e pelos PDFs, sem dependência de rede."""
HISTORICO_IA = {
    'consulta': '10/12/2026',
    'introducao': 'Um panorama para iniciantes. As datas destacam marcos e períodos de expansão; uma tecnologia não elimina as anteriores.',
    'linha_tempo': [
        {'periodo': '1950', 'titulo': 'Os fundamentos da IA', 'texto': 'Alan Turing propõe o jogo da imitação, conhecido como teste de Turing, para discutir o comportamento inteligente de uma máquina.'},
        {'periodo': '1956', 'titulo': 'Nascimento da Inteligência Artificial', 'texto': 'O encontro de Dartmouth consolida a Inteligência Artificial como campo de pesquisa. O termo já aparecia na proposta de 1955.'},
        {'periodo': '1960–1980', 'titulo': 'IA simbólica e sistemas especialistas', 'texto': 'Ganham espaço sistemas baseados em regras, lógica e conhecimentos previamente programados.'},
        {'periodo': '1990–2000', 'titulo': 'Expansão do aprendizado de máquina', 'texto': 'Amplia-se o uso de dados para aprender padrões, além de regras programadas. Essa abordagem já tinha antecedentes nas décadas anteriores.'},
        {'periodo': '2010–2016', 'titulo': 'Avanço do aprendizado profundo', 'texto': 'Redes neurais profundas impulsionam o reconhecimento de imagens, voz e linguagem.'},
        {'periodo': '2017', 'titulo': 'Arquitetura Transformer', 'texto': 'O artigo Attention Is All You Need apresenta a arquitetura que fundamenta muitos dos grandes modelos de linguagem atuais.'},
        {'periodo': '2022', 'titulo': 'Popularização da IA generativa', 'texto': 'O lançamento público do ChatGPT, em 30 de novembro, amplia o acesso às ferramentas de geração de conteúdo.'},
        {'periodo': '2023–2026', 'titulo': 'IA multimodal e agentes inteligentes', 'texto': 'Expandem-se sistemas que combinam textos, imagens, áudios e vídeos, além de ferramentas e tarefas em etapas. Os recursos variam entre produtos.'},
    ],
    'tecnologias': [
        {'nome': 'IA simbólica', 'definicao': 'Baseada em regras e lógica explicitamente definidas.', 'aplicacoes': 'Sistemas especialistas e apoio à tomada de decisões.'},
        {'nome': 'Machine Learning (ML)', 'definicao': 'Aprendizado de máquina: identifica padrões a partir de dados.', 'aplicacoes': 'Previsões, recomendações e classificações.'},
        {'nome': 'Deep Learning (DL)', 'definicao': 'Aprendizado com redes neurais de muitas camadas; é uma parte do ML.', 'aplicacoes': 'Reconhecimento de rostos, voz e imagens.'},
        {'nome': 'IA preditiva', 'definicao': 'Usa padrões para estimar resultados ou acontecimentos; pode utilizar ML.', 'aplicacoes': 'Previsão de demanda e análise de tendências.'},
        {'nome': 'IA generativa', 'definicao': 'Produz novos conteúdos a partir de padrões aprendidos e instruções.', 'aplicacoes': 'Textos, imagens, músicas, vídeos e códigos.'},
        {'nome': 'LLM', 'definicao': 'Grandes modelos de linguagem, treinados com grandes volumes de dados.', 'aplicacoes': 'Conversação, resumos, explicações e apoio ao planejamento.'},
        {'nome': 'IA multimodal', 'definicao': 'Processa ou combina diferentes tipos de informação, conforme o modelo.', 'aplicacoes': 'Interpretação conjunta de textos, imagens, áudios e vídeos.'},
        {'nome': 'IA agêntica', 'definicao': 'Organiza e executa tarefas em etapas, podendo utilizar ferramentas e graus variados de autonomia.', 'aplicacoes': 'Pesquisas complexas, automação e organização de atividades, com supervisão humana.'},
    ],
    'diagrama': {
        'niveis': ['Inteligência Artificial', 'Machine Learning', 'Deep Learning', 'IA generativa moderna'],
        'ramos': [
            {'titulo': 'LLM', 'itens': ['Linguagem', 'GPT, Claude, Gemini, Llama']},
            {'titulo': 'Outros modelos', 'itens': ['Imagens', 'Áudios', 'Vídeos', 'Músicas']},
        ],
        'legenda': 'Representação simplificada de abordagens modernas, baseada no esquema fornecido. ML é parte da IA; DL é parte do ML. O recorte destaca a geração de conteúdo baseada em DL, sem representar toda a história da IA generativa.',
        'nota': 'As categorias se sobrepõem: LLMs podem integrar sistemas multimodais; GPT, Claude, Gemini e Llama identificam famílias de modelos. A multimodalidade e a IA agêntica podem combinar modelos e técnicas; não são camadas adicionais dessa hierarquia.',
    },
    'aprofundamento': {'titulo': 'IBM — A história da Inteligência Artificial', 'url': 'https://www.ibm.com/br-pt/think/topics/history-of-artificial-intelligence'},
    'fontes': [
        {'titulo': 'IBM — Aprendizado de máquina e seus antecedentes', 'url': 'https://www.ibm.com/br-pt/think/topics/machine-learning'},
        {'titulo': 'IBM — Deep Learning', 'url': 'https://www.ibm.com/br-pt/think/topics/deep-learning'},
        {'titulo': 'Vaswani e colaboradores — Attention Is All You Need (2017)', 'url': 'https://arxiv.org/abs/1706.03762'},
        {'titulo': 'OpenAI — Apresentação do ChatGPT (30/11/2022; em inglês)', 'url': 'https://openai.com/index/chatgpt/'},
        {'titulo': 'IBM — Grandes modelos de linguagem', 'url': 'https://www.ibm.com/br-pt/think/topics/large-language-models'},
        {'titulo': 'IBM — IA multimodal', 'url': 'https://www.ibm.com/br-pt/think/topics/multimodal-ai'},
        {'titulo': 'IBM — IA agêntica', 'url': 'https://www.ibm.com/br-pt/think/topics/agentic-ai'},
    ],
}
