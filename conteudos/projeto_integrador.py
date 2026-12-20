"""Configuração e prompt compartilhados pelo construtor HTML e caderno PDF."""
CONFIG = {
 'grupos': [
  {'titulo':'1. Tema e turma','campos':[
   {'nome':'tema','rotulo':'Tema / unidade','tipo':'text','valor':'Lei de justiça, amor e caridade','obrigatorio':True},
   {'nome':'subtema','rotulo':'Subtema','tipo':'text','valor':'Caridade no cotidiano','obrigatorio':True},
   {'nome':'publico','rotulo':'Faixa etária / público','tipo':'select','valor':'Crianças de 7 a 9 anos','opcoes':['Crianças de 3 a 6 anos','Crianças de 7 a 9 anos','Pré-adolescentes de 10 a 12 anos','Adolescentes de 13 a 17 anos','Jovens a partir de 18 anos','Grupo com idades variadas']},
   {'nome':'numero','rotulo':'Quantidade de participantes','tipo':'number','valor':'12','min':1,'max':200,'obrigatorio':True},
   {'nome':'duracao','rotulo':'Duração do encontro (minutos)','tipo':'number','valor':'60','min':15,'max':240,'obrigatorio':True},
   {'nome':'modalidade','rotulo':'Modalidade','tipo':'select','valor':'Presencial','opcoes':['Presencial','On-line','Híbrido']},
   {'nome':'contexto','rotulo':'Características do grupo e conhecimentos prévios','tipo':'textarea','valor':'Experiências variadas; ouvir ideias sobre ajudar o próximo, sem exigir relatos íntimos.','obrigatorio':True},
   {'nome':'objetivo','rotulo':'Objetivo de aprendizagem observável','tipo':'textarea','valor':'Reconhecer uma atitude de caridade e explicar como praticá-la respeitando a dignidade do outro.','obrigatorio':True},
  ]},
  {'titulo':'2. Fontes e condições do encontro','campos':[
   {'nome':'fonte','rotulo':'Referências: autor, obra, localização, edição ou URL e data de conferência','tipo':'textarea','valor':'Allan Kardec, O Livro dos Espíritos, parte terceira, capítulo XI, questão 886. Registrar edição ou URL e data após conferir o texto original.','obrigatorio':True},
   {'nome':'fonte_status','rotulo':'Situação das referências','tipo':'select','valor':'Pendente: ainda preciso conferir a referência no original. Não trate a fonte como validada.','opcoes':['Pendente: ainda preciso conferir a referência no original. Não trate a fonte como validada.','Declaro ter conferido as referências indicadas. Esta declaração é do participante, não uma certificação da IA.']},
   {'nome':'materiais','rotulo':'Materiais e condições disponíveis','tipo':'textarea','valor':'Papel, lápis de cor, cartões e cartolina. Sem exigência de equipamento ou serviço pago.','obrigatorio':True},
   {'nome':'inclusao','rotulo':'Acessibilidade e formas de participação','tipo':'textarea','valor':'Oferecer resposta oral, desenho ou apontamento; fonte legível, alto contraste, tempo de escuta e direito de não se expor.','obrigatorio':True},
   {'nome':'data','rotulo':'Data do encontro (opcional)','tipo':'text','valor':'A definir'},
   {'nome':'equipe','rotulo':'Identificação geral da equipe (opcional)','tipo':'text','valor':'Equipe de evangelização'},
  ]},
  {'titulo':'3. Atividades e recursos','campos':[
   {'nome':'atividade','rotulo':'Atividade principal','tipo':'select','valor':'História educativa autoral, seguida de perguntas abertas e diálogo.','opcoes':['História educativa autoral, seguida de perguntas abertas e diálogo.','Dinâmica de grupo cooperativa, seguida de diálogo e reflexão.','Brincadeira temática cooperativa, seguida de perguntas e reflexão.','Jogo cooperativo com desafio coletivo, sem eliminação, seguido de diálogo.']},
   {'nome':'visual','rotulo':'Imagem de apoio','tipo':'select','valor':'Desenho manual: descrever uma cena e orientar sua criação com materiais simples.','opcoes':['Desenho manual: descrever uma cena e orientar sua criação com materiais simples.','Imagem gerada por IA: entregar prompt completo e um refinamento que preserve os demais elementos. Não afirmar que gerou um arquivo sem fazê-lo.','Imagem existente autorizada: pedir o arquivo de referência e propor uma utilização pedagógica sem redesenhar marcas.']},
   {'nome':'mensagem','rotulo':'Card ou papel de carta','tipo':'select','valor':'Card educativo: texto curto, pergunta reflexiva e proposta de composição para impressão.','opcoes':['Card educativo: texto curto, pergunta reflexiva e proposta de composição para impressão.','Papel de carta infantil A4: decoração discreta, espaço amplo de escrita e linhas horizontais.','Papel de carta juvenil A4: composição adequada à idade, pauta horizontal e espaço de expressão.']},
   {'nome':'impresso','rotulo':'Atividade para impressão','tipo':'select','valor':'Folha A4 com situações fictícias e espaço para escrever ou desenhar.','opcoes':['Folha A4 com situações fictícias e espaço para escrever ou desenhar.','Jogo de associação em A4, com peças, instruções e alternativa sem recorte.','Atividade de colorir em A4, com pergunta aberta e alternativa oral.','Ficha de reflexão em A4 com perguntas abertas e espaço de resposta.']},
  ]},
  {'titulo':'4. Modelo e entrega para a IA','campos':[
   {'nome':'modelo','rotulo':'Como utilizar o modelo pedagógico','tipo':'select','valor':'Vou anexar modelo.pdf à conversa. Antes de afirmar fidelidade ao documento, confirme que recebeu e leu o anexo; se faltar, peça o arquivo ou ofereça trabalhar somente com a estrutura descrita neste prompt, declarando a limitação.','opcoes':['Vou anexar modelo.pdf à conversa. Antes de afirmar fidelidade ao documento, confirme que recebeu e leu o anexo; se faltar, peça o arquivo ou ofereça trabalhar somente com a estrutura descrita neste prompt, declarando a limitação.','Não anexarei o modelo. Use somente a estrutura metodológica transcrita neste prompt e declare que não comparou o roteiro com o PDF original.']},
   {'nome':'entrega','rotulo':'Formato desejado','tipo':'select','valor':'Texto completo e revisável na conversa, seguido de PDF A4 real, quando a ferramenta permitir. Se não puder gerar arquivo, diga isso e forneça uma versão HTML A4 completa para eu salvar e imprimir em PDF. Nunca apresente um link fictício.','opcoes':['Texto completo e revisável na conversa, seguido de PDF A4 real, quando a ferramenta permitir. Se não puder gerar arquivo, diga isso e forneça uma versão HTML A4 completa para eu salvar e imprimir em PDF. Nunca apresente um link fictício.','Texto completo e revisável na conversa e versão HTML A4 completa para eu salvar e imprimir em PDF. Não é necessário gerar um PDF diretamente.']},
   {'nome':'observacoes','rotulo':'Outras preferências (opcional)','tipo':'textarea','valor':''},
  ]},
 ],
 'extras':[
  {'id':'quadrinhos','rotulo':'História em quadrinhos','texto':'Roteiro de quatro quadros, com cenas, falas curtas, continuidade e pergunta de reflexão.'},
  {'id':'infografico','rotulo':'Infográfico','texto':'Conteúdo de um infográfico simples com ideias centrais, fonte e sugestão de composição acessível.'},
  {'id':'slides','rotulo':'Cinco slides','texto':'Roteiro de cinco slides com título, até três tópicos e pergunta aberta por tela.'},
  {'id':'audio','rotulo':'Narração em áudio','texto':'Roteiro de narração breve e instruções opcionais de gravação, com alternativa textual equivalente; sem clonar vozes.'},
  {'id':'musica','rotulo':'Música educativa','texto':'Letra autoral curta e proposta rítmica; conferir licença da ferramenta e oferecer canto com melodia própria como alternativa.'},
  {'id':'video','rotulo':'Vídeo ou sequência ilustrada','texto':'Storyboard de quatro cenas e alternativa em sequência ilustrada, sem exigir geração de vídeo paga.'},
 ],
}

TEMPLATE = '''Atue como assistente pedagógico da Evangelização Espírita. Transforme as escolhas abaixo em um planejamento completo para revisão humana, em português do Brasil. Não invente informações, citações, referências, arquivos ou validações. Não peça dados identificáveis de crianças. Não exija ferramentas pagas.

DADOS DO ENCONTRO
Tema/unidade: {tema}
Subtema: {subtema}
Público: {publico}; participantes: {numero}.
Duração total: {duracao} minutos; modalidade: {modalidade}.
Data: {data}; equipe: {equipe}.
Características e conhecimentos prévios: {contexto}
Objetivo de aprendizagem: {objetivo}
Referências informadas: {fonte}
Situação declarada das referências: {fonte_status}
Materiais e condições: {materiais}
Acessibilidade e participação: {inclusao}
Outras preferências: {observacoes}

ATIVIDADES E RECURSOS ESCOLHIDOS
Atividade principal: {atividade}
Imagem de apoio: {visual}
Card ou papel de carta: {mensagem}
Atividade para impressão: {impresso}
Recursos complementares escolhidos:
{extras}
Integre cada recurso ao objetivo e ao momento adequado; não some tarefas sem conferir sua viabilidade no tempo. Entregue textos, instruções, materiais, perguntas, critérios de revisão e, quando necessário, prompts autossuficientes. Descrição de imagem, áudio ou vídeo não é um arquivo produzido. Preserve logotipos institucionais autorizados sem redesenho. Ofereça alternativas manuais e sem custo.

REFERÊNCIA METODOLÓGICA
Modelo: Afetividade na Família, roteiro didático-pedagógico de 16/08/2025, fornecido na oficina.
{modelo}
Preserve esta sequência da MEDIAÇÃO DIALÓGICA; não a substitua por um plano de aula genérico:
1. MOMENTO INICIAL: boas-vindas, acolhimento e sensibilização. Indique objetivo, materiais e como fazer.
2. RESGATE: perguntas abertas para ouvir conhecimentos e experiências prévios; escuta ativa, acolhendo respostas diferentes e o direito de não relatar vivências pessoais.
3. PROBLEMATIZAÇÃO: situação significativa e diálogo antes da confecção do recurso. Explicite os quatro movimentos: Pergunta inicial; Exploração; Ligação com a Doutrina Espírita; Desafio Reflexivo. Relacione-os ao objetivo e à atividade, com passos claros.
4. SISTEMATIZAÇÃO: leitura/reflexão sobre fonte pertinente e organização coletiva das ideias à luz da fundamentação conferida. Não atribua uma frase à obra sem localização. O texto de terceiros mencionado no modelo não deve ser reproduzido sem autorização.
5. SÍNTESE: preserve dois momentos complementares, como no modelo: MOMENTO 1, registro e organização do que foi construído; MOMENTO 2, expressão por imagens/palavras e compartilhamento voluntário. Adapte as atividades ao tema e à idade; não copie obrigatoriamente o Mapa do Afeto nem a colagem do exemplo. Identifique essas adaptações como sugestões.
6. MOMENTO FINAL: agradecimentos e prece de encerramento, com participação acolhedora e voluntária.
Os seis momentos, os quatro movimentos da problematização e a síntese em dois momentos provêm do documento. Tema, distribuição do tempo, objetivos, atividades, avaliação e recursos personalizados são adaptações propostas para este encontro. Diferencie documento e sugestões. Não faça afirmações doutrinárias sem fonte verificável.

ESTRUTURA DO PLANEJAMENTO
Use o título ROTEIRO DIDÁTICO-PEDAGÓGICO — MEDIAÇÃO DIALÓGICA. Apresente identificação (tema/unidade, subtema, público, quantidade, data e equipe), objetivos observáveis, fundamentação com localização e pendências, conhecimentos prévios, materiais e acessibilidade.
Depois descreva cada um dos seis momentos com: tempo, objetivo, materiais, perguntas abertas, procedimentos de mediação, participação do grupo, adaptações e evidência observável de aprendizagem. Confira que a soma dos momentos é exatamente {duracao} minutos, sem confundir a duração deste encontro com a oficina de três horas. Inclua cronograma resumido, avaliação formativa, replanejamento e anexos dos recursos escolhidos. Não classifique evolução espiritual nem prometa aprendizagem universal.

REGISTRO DO PARTICIPANTE — NÃO É CERTIFICAÇÃO
Etapas que o participante declarou concluídas:
{etapas_concluidas}
Etapas ainda não declaradas concluídas:
{etapas_pendentes}
Itens éticos que o participante declarou conferidos:
{etica_conferida}
Itens éticos ainda não declarados conferidos:
{etica_pendente}
Não transforme essas marcações em garantia de validade. Aponte inconsistências e providências de revisão. Entregue a proposta mesmo com pendências, claramente sinalizadas; o evangelizador deve resolvê-las antes de usar ou compartilhar.

ENTREGA FINAL
{entrega}
Para a versão de impressão: A4, margens de 15 mm, fonte legível, alto contraste, títulos hierárquicos, tabelas sem cortes, numeração de páginas e referências. O texto e o arquivo devem conter o mesmo planejamento e seus anexos. Sugira o nome planejamento-encontro.pdf. Liste ao final fontes não confirmadas, direitos a conferir e decisões que dependem do evangelizador. Se faltar dado essencial, pergunte; não preencha lacunas como se fossem fatos.'''

ROTULOS = {
 'fonte_status':['Ainda preciso conferir','Conferi no documento original'],
 'atividade':['História educativa e diálogo','Dinâmica de grupo e diálogo','Brincadeira cooperativa e reflexão','Jogo cooperativo e diálogo'],
 'visual':['Desenho manual','Imagem gerada por IA','Imagem existente autorizada'],
 'mensagem':['Card educativo','Papel de carta infantil A4','Papel de carta juvenil A4'],
 'impresso':['Folha de atividades A4','Jogo de associação A4','Atividade de colorir A4','Ficha de reflexão A4'],
 'modelo':['Vou anexar modelo.pdf à IA','Usar apenas a estrutura descrita no prompt'],
 'entrega':['Texto + PDF A4 (com alternativa em HTML)','Texto + HTML A4 para salvar em PDF'],
}
for grupo in CONFIG['grupos']:
    for campo in grupo['campos']:
        if campo['nome'] in ROTULOS:campo['rotulos']=ROTULOS[campo['nome']]

def campos():return [f for g in CONFIG['grupos'] for f in g['campos']]
def lista_texto(xs,vazio):return '\n'.join('- '+s for s in xs) if xs else vazio
def prompt_padrao(passos,etica):
    dados={f['nome']:f['valor'] or 'Sem preferência adicional.' for f in campos()}
    dados.update(extras='Nenhum recurso complementar selecionado; mantenha os quatro recursos principais acima.',etapas_concluidas='Nenhuma etapa declarada concluída.',etapas_pendentes=lista_texto(passos,''),etica_conferida='Nenhum item declarado conferido.',etica_pendente=lista_texto(etica,''))
    return TEMPLATE.format(**dados)
