"""Conteúdo editorial exclusivo do Módulo 8 em oficina.html.

O guia e o laboratório continuam usando conteudos/programa.py.
Revisão legislativa: 27/12/2026. Conferir os links oficiais antes de nova edição.
"""

TITULO = 'Ética, segurança e uso responsável da Inteligência Artificial'
OBJETIVO = ('Compreender os princípios éticos, legais, pedagógicos e doutrinários que orientam '
            'o uso responsável da Inteligência Artificial na evangelização espírita, '
            'reconhecendo suas possibilidades, riscos e limitações.')
REVISAO_LEGISLATIVA = '27/12/2026'

INTRODUCAO = ('A Inteligência Artificial pode apoiar a preparação, a criatividade e o planejamento. '
              'O conhecimento, o discernimento, a responsabilidade e a sensibilidade do evangelizador '
              'continuam indispensáveis em cada decisão.')

# Título, descrição, orientação e cuidado situado na evangelização.
EIXOS = [
    ('Princípios éticos', 'Respeito, dignidade, honestidade e supervisão humana orientam cada uso.',
     'Avalie finalidade, efeitos e possíveis prejuízos antes de utilizar um resultado.',
     'Não use a facilidade de gerar conteúdo para substituir escuta e discernimento.'),
    ('Privacidade e proteção de dados pessoais', 'Dados de pessoas exigem cuidado desde a coleta até o compartilhamento.',
     'Informe à IA apenas o contexto necessário e evite dados identificáveis.',
     'Troque nomes e relatos reais por situações fictícias; anonimização exige impedir a reidentificação.'),
    ('Proteção da infância e juventude', 'Crianças e adolescentes merecem proteção prioritária no ambiente digital.',
     'Confira idade mínima, condições da plataforma e melhor interesse dos participantes.',
     'Não envie fotos, vozes, histórias familiares ou dados de saúde dos evangelizandos.'),
    ('Direitos autorais, de imagem e de voz', 'Textos, imagens, gravações e identidades pessoais têm titulares e condições de uso.',
     'Confira licença, créditos, autorizações e limites de distribuição.',
     'Não imite a voz ou a imagem de alguém nem reutilize obra de terceiros sem verificar os direitos.'),
    ('Fidelidade doutrinária', 'Uma resposta convincente pode atribuir ideias ou frases à obra errada.',
     'Localize passagens na obra original e separe citação, síntese e interpretação.',
     'Nunca apresente texto da IA como escrito de Kardec ou comunicação mediúnica.'),
    ('Limitações da Inteligência Artificial', 'A IA pode errar, omitir contexto e produzir referências inexistentes.',
     'Abra as fontes e compare afirmações importantes antes de utilizá-las.',
     'Não trate fluência, imagens realistas ou links gerados como prova de veracidade.'),
    ('Inclusão e acessibilidade', 'O mesmo material deve oferecer formas acessíveis de compreender e participar.',
     'Revise contraste, linguagem, texto alternativo, legendas e alternativas de participação.',
     'Considere diferentes idades, capacidades e condições de acesso, sem estereótipos.'),
    ('Segurança digital', 'Contas, arquivos e links podem expor pessoas e materiais.',
     'Use serviços legítimos, senhas próprias e recursos de proteção da conta.',
     'Antes de abrir, anexar ou compartilhar, confira origem do link e sensibilidade do arquivo.'),
    ('Responsabilidade pedagógica', 'O recurso deve servir ao objetivo educativo e ao diálogo.',
     'Adequar linguagem e proposta à turma; fazer revisão humana antes do encontro.',
     'Não entregue à IA decisões sobre aprendizagem, comportamento ou condição espiritual.'),
    ('Legislação e regulamentação', 'Leis vigentes, orientações oficiais e propostas legislativas têm naturezas diferentes.',
     'Consulte o texto atualizado e identifique o status de cada referência.',
     'Não apresente projeto de lei como obrigação vigente nem substitua orientação jurídica especializada.'),
]

PRATIQUE = [
    'Conferir as informações geradas.', 'Utilizar fontes confiáveis.', 'Proteger dados pessoais.',
    'Preferir situações e personagens fictícios.', 'Respeitar direitos autorais.',
    'Conferir referências doutrinárias.', 'Revisar todos os materiais.',
    'Promover inclusão e acessibilidade.', 'Ser transparente sobre o uso de IA quando relevante.',
    'Preservar a autonomia do evangelizador.',
]
EVITE = [
    'Confiar cegamente nas respostas da IA.', 'Divulgar informações não verificadas.',
    'Compartilhar informações pessoais desnecessárias.', 'Expor crianças e adolescentes.',
    'Clonar imagens ou vozes sem autorização.', 'Reproduzir preconceitos e estereótipos.',
    'Inventar ou aceitar citações sem conferência.', 'Apresentar conteúdo fictício como verdadeiro.',
    'Criar dependência tecnológica.', 'Transferir decisões pedagógicas à IA.',
]

# Tipo: lei, orientacao ou projeto. Aplicações são orientações educativas, não pareceres jurídicos.
REFERENCIAS_LEGAIS = [
    dict(nome='Constituição Federal de 1988 — artigo 5º', tipo='lei',
         finalidade='Reúne direitos e garantias fundamentais, incluindo igualdade, liberdade, intimidade, imagem e proteção de dados pessoais.',
         aplicacao='Fundamenta o respeito à dignidade e à esfera privada de participantes e autores.',
         orientacao='Evite exposição de pessoas e uso enganoso de sua imagem ou voz.',
         url='https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm'),
    dict(nome='Lei Geral de Proteção de Dados Pessoais — Lei nº 13.709/2018', tipo='lei',
         finalidade='Disciplina o tratamento de dados pessoais e protege direitos dos titulares.',
         aplicacao='Orienta o cuidado com informações de evangelizandos, familiares e equipe.',
         orientacao='Reduza os dados ao necessário; não envie dados identificáveis ou sensíveis a ferramentas de IA sem avaliação adequada.',
         url='https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm'),
    dict(nome='Estatuto da Criança e do Adolescente — Lei nº 8.069/1990', tipo='lei',
         finalidade='Protege direitos de crianças e adolescentes e reconhece sua condição de pessoas em desenvolvimento.',
         aplicacao='Reforça o cuidado com privacidade, imagem, respeito e participação na evangelização.',
         orientacao='Evite exposição, constrangimento e relatos pessoais identificáveis em materiais ou plataformas.',
         url='https://www.planalto.gov.br/ccivil_03/leis/l8069compilado.htm'),
    dict(nome='Estatuto Digital da Criança e do Adolescente — Lei nº 15.211/2025', tipo='lei',
         finalidade='Estabelece proteção para crianças e adolescentes em ambientes digitais; está vigente desde 17/03/2026.',
         aplicacao='Ajuda a avaliar o uso de serviços digitais direcionados ou de acesso provável ao público infantojuvenil.',
         orientacao='Confira a idade mínima e as condições da plataforma; preserve dados e priorize o melhor interesse dos evangelizandos.',
         url='https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm'),
    dict(nome='Lei de Direitos Autorais — Lei nº 9.610/1998', tipo='lei',
         finalidade='Protege obras intelectuais e disciplina seus usos.',
         aplicacao='Importa ao adaptar textos, músicas, ilustrações, vídeos e outros recursos.',
         orientacao='Confira titularidade, licença e autorização; registre créditos e evite reprodução indevida.',
         url='https://www.planalto.gov.br/ccivil_03/leis/l9610.htm'),
    dict(nome='Código Civil — Lei nº 10.406/2002', tipo='lei',
         finalidade='Estabelece regras gerais de direitos da personalidade e responsabilidade civil.',
         aplicacao='É relevante ao uso de nome, imagem, voz e outros atributos pessoais.',
         orientacao='Evite imitações e divulgações que possam atingir a dignidade ou a imagem de alguém.',
         url='https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm'),
    dict(nome='Lei Brasileira de Inclusão — Lei nº 13.146/2015', tipo='lei',
         finalidade='Promove direitos e inclusão das pessoas com deficiência.',
         aplicacao='Orienta a remoção de barreiras de acesso a conteúdos e atividades.',
         orientacao='Ofereça texto alternativo, legendas, leitura clara e formas equivalentes de participação.',
         url='https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm'),
    dict(nome='Enunciado CD/ANPD nº 1/2023', tipo='orientacao',
         finalidade='Orienta a interpretação da LGPD para dados de crianças e adolescentes, com prevalência de seu melhor interesse.',
         aplicacao='Ajuda a avaliar situações que envolvam dados de evangelizandos.',
         orientacao='Não presuma que uma única hipótese legal autorize todo uso; avalie necessidade, contexto e melhor interesse.',
         url='https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-divulga-enunciado-sobre-o-tratamento-de-dados-pessoais-de-criancas-e-adolescentes/Enunciado1ANPD.pdf'),
    dict(nome='Regulamentação geral de IA — PL nº 2.338/2023', tipo='projeto',
         finalidade='Proposta legislativa sobre desenvolvimento, fomento e uso ético e responsável de IA; não é lei vigente.',
         aplicacao='Permite acompanhar o debate sobre regras gerais para IA no Brasil.',
         orientacao='Em 27/12/2026, a tramitação está na Câmara dos Deputados. Confira a ficha atual antes de mencionar seu andamento.',
         url='https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262'),
]

DIMENSOES = [
    ('Fidelidade doutrinária', [
        'Conferir as referências nas obras originais.',
        'Diferenciar citações, interpretações, sínteses e conteúdos autorais.',
        'Não atribuir textos gerados por IA a Allan Kardec ou a autores espirituais.',
        'Não apresentar mensagens produzidas pela IA como comunicações mediúnicas autênticas.',
        'Não substituir o estudo sistemático do Espiritismo por consultas à IA.',
    ]),
    ('Responsabilidade pedagógica', [
        'Preservar a metodologia da Mediação Dialógica.',
        'Adequar os materiais à faixa etária e estimular reflexão, escuta e participação.',
        'Preservar o protagonismo dos evangelizandos.',
        'Não usar IA para diagnosticar ou julgar a condição espiritual das pessoas.',
    ]),
    ('Proteção dos evangelizandos', [
        'Preservar nomes, fotografias, vozes e informações pessoais.',
        'Evitar relatos familiares identificáveis e proteger dados de saúde e outros dados sensíveis.',
        'Usar situações fictícias ou efetivamente anonimizadas.',
        'Considerar as condições de uso e a idade mínima das plataformas.',
    ]),
    ('Produção responsável de materiais', [
        'Verificar licenças e respeitar direitos de autoria, imagem e voz.',
        'Preservar a originalidade e evitar manipulações enganosas.',
        'Fazer revisão humana antes de distribuir qualquer material.',
    ]),
]

RECURSOS = [
    ('Textos e histórias', 'Conferir fatos e referências; identificar criação fictícia e revisar idade, linguagem e estereótipos.'),
    ('Pesquisas', 'Abrir fontes originais, registrar localização e data; não aceitar citações ou links apenas porque parecem precisos.'),
    ('Imagens e ilustrações', 'Conferir licença, representação respeitosa, autorização de imagem e descrição alternativa.'),
    ('Cards e materiais gráficos', 'Revisar textos, créditos, contraste, legibilidade e uso correto de marcas e logotipos.'),
    ('Apresentações', 'Conferir fontes e leitura dos slides; evitar excesso de texto e prever explicação acessível.'),
    ('Áudios e narrativas', 'Usar vozes autorizadas, evitar imitação de pessoas e oferecer transcrição.'),
    ('Músicas', 'Conferir autoria e licença de letra, melodia e gravação; não imitar artistas ou obras protegidas.'),
    ('Vídeos', 'Verificar direitos de imagem, voz, trilha e cenas; incluir legendas e descrição quando pertinente.'),
    ('Planejamentos pedagógicos', 'Preservar a Mediação Dialógica, adequar à turma sem expor dados pessoais e assumir a decisão final.'),
    ('Documentos e materiais impressos', 'Conferir créditos, revisão final, tamanho real, margens, contraste e alternativa acessível.'),
]

REGRAS = [
    'Utilize a IA como apoio, nunca como substituta do ser humano.',
    'Preserve a privacidade e a dignidade das pessoas.',
    'Proteja especialmente crianças e adolescentes.',
    'Verifique informações antes de utilizá-las.',
    'Respeite a autoria e a propriedade intelectual.',
    'Confira as referências doutrinárias nas fontes originais.',
    'Promova a inclusão e combata preconceitos.',
    'Seja transparente, honesto e responsável.',
    'Não compartilhe materiais sem revisão humana.',
    'Coloque a finalidade educativa acima da tecnologia.',
]

FLUXO = [
    'Definir a finalidade', 'Proteger as informações', 'Utilizar a IA conscientemente',
    'Verificar o conteúdo produzido', 'Observar a ética e a legislação',
    'Conferir a fundamentação doutrinária', 'Realizar a revisão humana',
    'Utilizar ou compartilhar com responsabilidade',
]

FONTES = [
    ('ANPD — proteção de dados e orientações', 'https://www.gov.br/anpd/pt-br'),
    ('Portal da Legislação Brasileira — textos oficiais', 'https://www4.planalto.gov.br/legislacao'),
    ('Câmara dos Deputados — tramitação do PL nº 2.338/2023', 'https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262'),
    ('Senado Federal — origem do PL nº 2.338/2023', 'https://www25.senado.leg.br/web/atividade/materias/-/materia/157233'),
    ('UNESCO — Recomendação sobre a Ética da IA', 'https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence'),
    ('CERT.br — orientações de segurança digital', 'https://cartilha.cert.br/'),
    ('FEB — orientações ao Centro Espírita', 'https://www.febnet.org.br/aij/wp-content/uploads/2023/03/3-_-Orientacao-ao-Centro-Espirita.pdf'),
]

FACILITADOR = [
    ('2 minutos', 'Princípios e fundamentos éticos: IA como apoio e responsabilidade humana.'),
    ('2 minutos', 'Boas práticas e condutas a evitar: conferência, privacidade, direitos e transparência.'),
    ('2 minutos', 'Legislação e proteção dos evangelizandos: distinguir leis, orientação da ANPD e projeto de lei.'),
    ('2 minutos', 'Responsabilidade doutrinária e pedagógica: fonte original, Mediação Dialógica e revisão humana.'),
    ('2 minutos', 'Regras de ouro e mensagem de encerramento: finalidade educativa e dignidade humana.'),
]
