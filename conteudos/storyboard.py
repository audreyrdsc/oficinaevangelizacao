"""Configuração do formulário de criação de storyboard.

As escolhas ficam no navegador e servem apenas para montar o prompt da atividade.
"""

from ilustracao import FAIXAS

PUBLICOS = ['Infância', 'Juventude', 'Pais']
ESTILOS = [
    'Desenho', 'Aquarela', 'Cartoon', 'Lápis de cor',
    'Colagem de papel', 'Guache', 'Giz de cera', 'Nanquim suave',
    'Livro ilustrado', 'Quadrinhos', 'Arte digital suave',
    'Minimalista editorial', 'Recorte geométrico', 'Stop motion de papel',
    'Realista cinematográfico'
]
CENARIOS = [
    'Pátio escolar acolhedor', 'Sala de aula', 'Biblioteca', 'Centro espírita',
    'Casa', 'Praça', 'Cidade', 'Campo', 'Floresta', 'Praia', 'Montanhas',
    'Deserto', 'Rio ou lago', 'Personalizado'
]
FORMATOS = ['Horizontal 16:9', 'Horizontal 4:3', 'Quadrado 1:1', 'Vertical 4:5', 'Vertical A4']
ILUMINACOES = ['Luz diurna', 'Luz suave da manhã', 'Luz do fim de tarde', 'Luz interna suave', 'Luz difusa', 'Luz noturna']
PALETAS = ['Suave e acolhedora', 'Vibrante com contraste', 'Econômica para impressão', 'Personalizada']
PERSPECTIVAS = ['Plano aberto', 'Plano médio', 'Plano geral', 'Plano aproximado', 'Perspectiva ao nível dos olhos', 'Personalizada']
ELEMENTOS_CENARIO = [
    'Árvore à esquerda, banco ao fundo, caminho acessível e espaço livre para os personagens',
    'Árvore central, banco à direita e caminho amplo no primeiro plano',
    'Banco sob uma árvore, canteiro de flores e espaço livre no centro',
    'Caminho acessível em diagonal, arbustos baixos e banco ao fundo',
    'Rio ao fundo, ponte baixa e margem com pedras',
    'Montanhas no horizonte, campo aberto e trilha sinalizada',
    'Deserto com pedras, trilha marcada e céu amplo',
    'Cidade com praça, faixa de pedestres e árvores jovens',
    'Biblioteca com estantes baixas, mesa e corredor livre',
    'Sala de aula com quadro, janelas e espaço de circulação',
    'Casa com jardim, varanda e caminho de entrada',
    'Praia com mar ao fundo, faixa de areia livre e coqueiros',
    'Floresta com clareira, trilha acessível e árvores espaçadas',
    'Centro espírita com jardim, entrada visível e bancos',
    'Campo com árvores, cerca baixa e caminho aberto'
]
TECNICAS = [
    'Aquarela com papel granulado, linhas suaves e acabamento acolhedor',
    'Cartoon com contornos limpos, cores chapadas e sombras leves',
    'Desenho infantil com traços arredondados, cores simples e textura de lápis',
    'Lápis de cor com hachuras delicadas, contorno visível e acabamento artesanal',
    'Colagem de papel com bordas recortadas, sobreposição e textura fosca',
    'Guache com manchas opacas, pinceladas visíveis e cores sólidas',
    'Giz de cera com textura granulada, linhas espontâneas e cores vivas',
    'Nanquim suave com linhas finas, preenchimentos leves e papel claro',
    'Livro ilustrado com pintura detalhada, contornos discretos e acabamento editorial',
    'Quadrinhos com contorno consistente, áreas de cor e composição em quadros',
    'Arte digital suave com bordas limpas, volume discreto e luz difusa',
    'Minimalista editorial com formas simples, poucos elementos e alto contraste',
    'Recorte geométrico com formas planas, sobreposição e paleta organizada',
    'Stop motion de papel com textura física, sombras suaves e recortes visíveis',
    'Realista cinematográfico com iluminação natural, proporções realistas e textura sutil',
    'Ilustração vetorial com formas precisas, cores uniformes e contornos regulares',
    'Tinta e lápis com contorno expressivo, preenchimento translúcido e papel texturizado',
    'Pastel seco com textura aveludada, bordas suaves e cores moderadas',
    'Gravura colorida com linhas marcadas, áreas de hachura e acabamento artesanal',
    'Modelagem 3D estilizada com materiais foscos, luz suave e proporções amigáveis'
]
PALETAS_DETALHADAS = [
    'Azul, verde, amarelo e tons naturais',
    'Azul-claro, verde-menta, amarelo suave e branco',
    'Verde-floresta, terracota, areia e azul-petróleo',
    'Azul-marinho, mostarda, coral e cinza-claro',
    'Rosa antigo, lilás, verde-sálvia e creme',
    'Vermelho, amarelo, azul e branco com contraste alto',
    'Laranja, turquesa, violeta e amarelo luminoso',
    'Tons terrosos: ocre, marrom, terracota e bege',
    'Tons frios: azul, lavanda, cinza e verde-azulado',
    'Tons quentes: coral, pêssego, dourado e terracota',
    'Pastéis suaves: azul-bebê, rosa-claro, amarelo-claro e menta',
    'Econômica: preto, branco, cinza e uma cor de destaque',
    'Natureza: verde, azul, marrom e amarelo-sol',
    'Praia: azul-mar, areia, coral e branco',
    'Montanha: verde-escuro, cinza-pedra, azul e neve',
    'Deserto: areia, terracota, laranja queimado e azul-céu',
    'Cidade: azul, cinza, amarelo de sinalização e verde',
    'Floresta: verdes variados, marrom, musgo e luz dourada',
    'Acolhedora: creme, azul suave, verde-claro e coral',
    'Alto contraste acessível: azul-escuro, amarelo, branco e preto'
]

INSTRUCOES = (
    'Para cada cena, informe duração, quadro, ação, personagens, enquadramento, fala, som e transição. '
    'Antes das cenas, registre um único estilo visual para todo o projeto, incluindo técnica, traço, textura, '
    'acabamento e paleta. Use exatamente esse mesmo estilo em todas as imagens dos personagens, do cenário e dos '
    'elementos; não misture estilos, técnicas, traços, texturas ou paletas. Crie uma ficha de continuidade com as '
    'características fixas de cada personagem — fisionomia, cabelo, pele, roupas, cores, acessórios e proporções — '
    'e do cenário — local, iluminação, paleta, perspectiva, objetos e posições. Repita o estilo único e a ficha de '
    'continuidade em cada cena e no prompt final para a ferramenta de vídeo. Preserve essas características e varie '
    'apenas pose, expressão e ação quando o roteiro indicar. Inclua transcrição, legendas e alternativa sem áudio. '
    'Primeiro apresente apenas o storyboard para revisão e pergunte se está aprovado ou se desejo ajustes. Depois da '
    'aprovação, crie uma seção “Prompt para produção do vídeo” com texto completo e pronto para colar, contendo '
    'exatamente o storyboard aprovado, a ficha de continuidade, o estilo visual único, duração, formato, cenário, '
    'personagens, ações, falas, sons, enquadramentos, transições, legendas, transcrição e alternativa acessível. '
    'Limite essa seção a no máximo 9.500 caracteres, contando espaços; se exceder, compacte a redação sem omitir '
    'requisitos essenciais. Ao final, se a interface permitir, apresente um botão ou link funcional chamado '
    '“Copiar prompt para produção do vídeo” que copie somente esse novo prompt. Caso não permita, mostre o texto em '
    'um bloco selecionável e instrua o usuário a copiá-lo. Não simule controles clicáveis que não funcionem. Não gere '
    'o vídeo nesta etapa nem afirme que o storyboard é um arquivo de vídeo. Não invente citações ou referências. '
    'Diferencie criação autoral de conteúdo doutrinário e sinalize o que exige conferência humana.'
)

PROMPT_INICIAL = (
    'Escreva em português do Brasil. Contexto: encontro de Evangelização Espírita com 12 participantes; público: '
    'Infância; faixa etária: 7 e 8 anos — 1º Ciclo da Infância; tema: caridade no cotidiano; objetivo: reconhecer '
    'atitudes de auxílio sem humilhar ninguém. Elabore um storyboard de 15 segundos em quatro cenas: 0–3 s, livros '
    'no chão; 3–7 s, Ana oferece ajuda; 7–11 s, os dois recolhem juntos; 11–15 s, Lucas agradece. Personagens: '
    'Ana e Lucas, fictícios. Cenário: pátio escolar acolhedor. Estilo visual único: aquarela, com técnica, traço, '
    'textura, acabamento e paleta coerentes. Formato: horizontal 16:9.\n\n' + INSTRUCOES
)
