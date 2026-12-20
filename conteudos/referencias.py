"""Referências e créditos compartilhados pelo site e pelos materiais de impressão."""
import programa as c

AUTOR = 'Audrey Regison dos Santos Cardoso'
CREDITO = 'Desenvolvido por ' + AUTOR + '.'
CESSAO = ('Todos os direitos patrimoniais sobre o desenvolvimento e os materiais autorais '
          'deste projeto foram cedidos à Federação Espírita do Amapá — FEAP.')
TERCEIROS = ('Fontes, marcas e materiais de terceiros permanecem sujeitos aos direitos '
             'e às condições de seus respectivos titulares.')
ORIENTACAO = ('Confira autor, obra, edição, localização e contexto na fonte original antes de usar. '
              'Respeite direitos autorais e utilize apenas trechos e arquivos permitidos. '
              'Revise as respostas da IA: ela pode criar informações e referências incorretas; '
              'a decisão pedagógica e doutrinária permanece com o evangelizador.')

DOUTRINARIAS = [
    dict(titulo='Allan Kardec — O Livro dos Espíritos',
         local='Parte terceira, capítulo XI, questão 886.',
         nota='Referência para o estudo de caridade e ajuda respeitosa. Leia a questão e seu contexto.',
         url=c.LE886),
    dict(titulo='Allan Kardec — O Evangelho segundo o Espiritismo',
         local='Capítulo XIII.',
         nota='Leitura complementar para comparar o tema da caridade com a referência pesquisada.',
         url=c.ESE13),
]
PEDAGOGICAS = [
    dict(titulo='Afetividade na Família — roteiro didático-pedagógico',
         local='16/08/2025. Facilitadoras: Larissa e Rayra. Documento fornecido no projeto.',
         nota='Modelo da mediação dialógica: momento inicial, resgate, problematização, sistematização, síntese e momento final.',
         url='materiais/referencias/modelo.pdf'),
]
HISTORICO = [c.HISTORICO_IA['aprofundamento']] + c.HISTORICO_IA['fontes']
FERRAMENTAS = []
for ferramenta in c.FERRAMENTAS + c.MULTIMIDIA:
    if not any(f['url'] == ferramenta['url'] for f in FERRAMENTAS):
        FERRAMENTAS.append({k: ferramenta[k] for k in ['nome', 'url', 'fonte']})
