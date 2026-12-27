# Oficina de IA aplicada à Evangelização Espírita — FEAP 2027

Guia estático em português do Brasil. Oito módulos presenciais somam 165 minutos e o intervalo soma 15: **180 minutos**. O Laboratório extraclasse possui oito trilhas, 16 missões principais, 16 opcionais e um Projeto Integrador. O progresso e o portfólio ficam no navegador; não há autenticação, integração com API ou transmissão dos registros.

## Organização

```text
index.html                     entrada e materiais
oficina.html                   roteiro presencial
guia-pratico.html              Guia de Orientação temático
biblioteca-prompts.html         modelos de pedidos, busca e filtro por finalidade
galeria-exemplos.html           exemplos visuais e vídeo local
exercicios-praticos.html        oito trilhas extraclasse
referencias.html               bibliografia, fontes e orientação de uso responsável
assets/css/                    estilos e identidade visual
assets/js/                     interações, navegação e progresso local
assets/imagens/                logo, capa, referências visuais, fluxos e QR Code
assets/imagens/plataformas/    símbolos das ferramentas, fontes e licenças
assets/video/                  vídeos locais de demonstração
materiais/referencias/         modelo pedagógico, PDF de apoio e página de consulta
materiais/pdf/                 três materiais gerados
conteudos/programa.py           fonte editorial compartilhada da Oficina e do conteúdo legado
conteudos/laboratorio.py        missões, trilhas, selos, percursos e Projeto Integrador
conteudos/guia_orientacao.py    orientações exclusivas do Guia
conteudos/programa.json         exportação legível da fonte editorial
conteudos/projeto_integrador.py opções e prompt do construtor de planejamento
conteudos/historico_ia.py       linha do tempo, tecnologias, diagrama e fontes
conteudos/referencias.py        bibliografia e créditos comuns ao HTML e aos PDFs
conteudos/plataformas.json      acessos, símbolos e descrições das ferramentas
conteudos/documentos.json       documentos de apoio e respectivos caminhos
conteudos/acessos_trilhas.py     descrições e ícones dos acessos às oito trilhas
conteudos/origem-anterior.json  conteúdo anterior preservado para consulta
scripts/                       geração e verificações reproduzíveis
validacao/                     evidências de testes e relatórios
referencias/                   protótipos e script anterior preservados
recuperacao/                    cópias seguras; não publicar
```

Os arquivos originais foram preservados na cópia de recuperação. As quatro entradas de aprendizagem continuam na raiz, acompanhadas de referencias.html; a página de consulta do PDF fica junto ao documento, em `materiais/referencias`. Caminhos antigos para PDFs e mídia precisam ser atualizados em endereços compartilhados anteriormente. Não usar os protótipos em `referencias/designs` como parte da oficina.

## Abrir e usar

Abra `index.html`. O HTML estático e os scripts locais funcionam sem servidor; ferramentas externas e links oficiais exigem internet. Restrições do navegador podem afetar cópia e armazenamento em `file://`: há seleção manual de texto e progresso em memória como alternativas. Para testes HTTP, execute na pasta do projeto:

```powershell
py -3.13 -m http.server 8000 --bind 127.0.0.1
```

Abra `http://127.0.0.1:8000/`. Encerre com Ctrl+C. O servidor é apenas local, não publica o site. Hospedagem HTTPS é preferível para recursos da área de transferência.

O endereço web da oficina é **https://oficinaevangelizacao.audreyrdsc.workers.dev/**. Na página inicial, o card “Acesse pelo celular” usa `assets/imagens/qrcodesite.png`; ao lado, “Acesse pela web” exibe o endereço e um botão que abre o site em nova aba. Esses cards seguem a grade responsiva dos demais acessos.

Na oficina, selecione um módulo, leia os objetivos e faça somente a prática principal. O botão de orientações revela a distribuição do tempo para o facilitador. O guia e o laboratório aprofundam as alternativas posteriormente. Os formulários montam texto: copie para a ferramenta externa e revise o resultado. O módulo 07 apresenta `assets/video/lucas_pedro_ajuda.mp4`, uma sequência ilustrada de aproximadamente 25 segundos, acompanhada de descrição textual. A atividade de animação com referência oferece duas imagens locais com controles individuais de cópia e download.

Cada quadro de comparação “Antes” e “Depois” tem **Copiar imagem** e **Salvar PNG**, na oficina e no guia. O primeiro grava a imagem PNG na área de transferência quando o navegador permite; depois, cole na ferramenta ou documento desejado. Uma mensagem ao lado do quadro informa sucesso ou bloqueio. Se não houver suporte ou permissão, use Salvar PNG e anexe o arquivo; também é possível abrir as opções da imagem com o botão direito ou toque prolongado. Os PNGs são incorporados uma vez em cada HTML que utiliza esses quadros, evitando depender de busca de arquivos locais por JavaScript. O download continua disponível sem JavaScript. A cópia real depende do navegador e do contexto de segurança; a alternativa de download permanece disponível.

Esses controles usam ícones compactos: duas folhas para copiar e uma seta para baixo para salvar o PNG. A descrição aparece com o mouse ou foco do teclado; os nomes das ações continuam disponíveis para leitores de tela. Cada alvo mede 44 × 44 pixels, inclusive em telas pequenas.

As confirmações de cópia de texto e imagem desaparecem após 5 segundos. Uma nova ação reinicia o prazo do respectivo aviso. A orientação para copiar texto manualmente permanece por 9 segundos, e os avisos de bloqueio de imagem por 12 segundos. A mensagem de processamento dura até a operação terminar. Mudanças de página ou módulo limpam os avisos temporários. Erros de preenchimento, contagens, progresso e informações de armazenamento permanecem junto aos controles enquanto forem relevantes.

Os acessos às ferramentas usam logotipos clicáveis, com nome abaixo nas tabelas e modais ou em formato compacto junto aos prompts. Passe o mouse ou navegue com Tab para ler a descrição curta; Escape fecha a dica. No celular, toque no ícone para abrir a ferramenta. Os recursos visuais das ferramentas e catálogos estão no próprio projeto. Na seção de plataformas all-in-one, os ícones dos sites são obtidos do serviço de favicons do Google e exigem conexão; os nomes e links continuam disponíveis se as imagens não carregarem. Fontes e licenças estão em `assets/imagens/plataformas/`; os símbolos identificam serviços externos, sem indicar parceria com a FEAP.

## Construir o projeto final

O Laboratório oferece oito trilhas com 16 missões principais e 16 opcionais, além de desafios e Projeto Integrador com três modalidades. As missões principais são curtas e organizadas em três etapas: entenda, experimente, revise e conclua. Ferramentas, prompts, exemplos e critérios detalhados ficam sob demanda. O progresso da etapa e as conclusões são registrados localmente; o painel mostra o percurso declarado e não certifica domínio. Os oito cards ao fim dos módulos da Oficina levam à trilha relacionada. O histórico antigo é mantido separado e não é convertido em conclusões novas.

**Minha Jornada** e o **Meu Portfólio** usam armazenamento local do navegador. É possível editar ou excluir registros, exportar e importar JSON validado, e imprimir o portfólio. A importação mescla registros e ignora IDs em conflito após confirmação. Em `file://`, o navegador pode bloquear o armazenamento; nesse caso os dados ficam somente na sessão. Exporte uma cópia regularmente. Nenhum arquivo indicado como localização do produto é aberto ou copiado pelo site.

## Atualizar o conteúdo

Edite `conteudos/programa.py`; missões, trilhas, selos, percursos e Projeto Integrador do Laboratório estão em `conteudos/laboratorio.py`; o conteúdo temático do Guia está em `conteudos/guia_orientacao.py`. As opções, os valores iniciais e o texto do construtor estão em `conteudos/projeto_integrador.py`. O card sanfona do módulo 01 usa `conteudos/historico_ia.py`, compartilhado com os PDFs. Para interações ou visual, edite os arquivos de `assets`. Não edite os HTMLs gerados como fonte principal, pois serão sobrescritos na próxima geração. A geração usa somente a biblioteca padrão do Python:

Os cards da página inicial e o rodapé compartilhado são gerados em `scripts/gerar_site.py`; seus estilos estão em `assets/css/estilos.css`. O rodapé acompanha a largura do conteúdo e contém o título centralizado, a declaração de cessão e os links Referências e fontes, Informações do projeto e Sugestões de melhoria (`mailto:audreyrdsc@gmail.com`).

```powershell
py -3.13 scripts/gerar_site.py
py -3.13 scripts/gerar_site.py --guia
py -3.13 scripts/gerar_site.py --laboratorio
py -3.13 scripts/validar.py
py -3.13 scripts/validar_logos.py
node --check assets/js/interatividade.js
node scripts/testar_interacoes.cjs
```

Sem argumento, o gerador atualiza `conteudos/programa.json` e todas as páginas. Use `--laboratorio` para atualizar `exercicios-praticos.html`, `conteudos/programa.json`, o resumo do Laboratório em `index.html` e os oito cards de continuidade em `oficina.html`; o conteúdo dos módulos não é regenerado por essa opção. As missões têm fonte própria em `conteudos/laboratorio.py`. Use `--guia` para atualizar as páginas do Guia, Biblioteca e Galeria. O PDF do guia é uma edição anterior e não é atualizado por `--guia`. Revise os resultados antes de gerar PDFs. Os testes de DOM simulado verificam lógica; **não equivalem** a teste visual, navegador real, área de transferência do sistema ou leitor de tela. Consulte `validacao` e `REGISTRO_ALTERACOES.md` para os resultados efetivamente executados.

Para atualizar acessos ou descrições dos ícones, edite `conteudos/plataformas.json` e regenere os HTMLs. Preserve os SVGs e os registros de origem; não altere o desenho das marcas. Os links de fontes, preços e documentação continuam identificados por texto para distinguir consulta de informações e acesso à ferramenta.

O módulo 1 da oficina e seu tutorial correspondente no guia incluem “Catálogos de Ferramentas de IA”, logo abaixo das ferramentas recomendadas: Ferramentas-IA.net, IA Tracker, There's an AI for That, Futurepedia e AIxploria. Os cinco ícones de catálogo são vetores editoriais locais, identificados pelos nomes dos sites; não são logotipos oficiais. A categoria `catalogo` nos metadados permite manter esses acessos separados dos assistentes de IA. As descrições usam o mesmo mecanismo de dicas acessível das ferramentas.

## PDFs

Após revisão dos HTMLs, o script de PDF usa Python 3.13 e `pypdf` (disponível neste ambiente) e imagens JPEG auxiliares. Não é uma dependência do site publicado. O documento A4 recebe cabeçalhos, páginas numeradas, marcadores e links oficiais. Procedimento:

```powershell
py -3.12 scripts/preparar_imagens_pdf.py
py -3.13 scripts/gerar_pdfs.py
```

Para uma alteração restrita ao projeto integrador, regenere somente o caderno e confira seus textos:

```powershell
py -3.13 scripts/gerar_pdfs.py --somente-caderno
py -3.13 scripts/conferir_pdfs.py
```

O caderno atualizado possui 59 páginas e contém o mesmo exemplo inicial de prompt do construtor. O formulário HTML personaliza as escolhas durante o uso; o PDF permanece um material estático de consulta e anotações. Os PDFs de oficina e guia possuem 39 páginas cada, incluindo histórico, quadro de tecnologias e diagrama. Para atualizar apenas esses dois materiais, preservando o caderno:

```powershell
py -3.13 scripts/gerar_pdfs.py --oficina-e-guia
py -3.13 scripts/conferir_pdfs.py
```

Renderize e inspecione os PDFs após a geração. O histórico é aprofundamento opcional, sem acrescentar minutos ao cronograma. No HTML, sua sanfona fica entre objetivo e conhecimentos essenciais. O botão de comparação fica logo abaixo dos logotipos, antes dos catálogos.

O diagrama utiliza superfícies claras e a paleta institucional em azul, verde e lavanda. No HTML ele é composto por texto e CSS, com ramos em coluna no celular; não é uma imagem raster. Preserve as cores correspondentes no desenho vetorial de `scripts/gerar_pdfs.py` ao alterar seu visual. As cores de texto e bordas foram conferidas por cálculo de contraste; a inspeção em navegador e aparelhos continua necessária.

O comparativo multimídia do módulo 07 usa os registros `MULTIMIDIA` de `conteudos/programa.py`, com os campos nome, URL, uso, limite, alternativa e fonte. A oficina, o guia HTML e os dois PDFs usam esses mesmos registros. A tabela preserva os logotipos clicáveis e as dicas; em telas estreitas, sua região com foco permite rolagem horizontal sem alargar a página.

O primeiro comando usa Pillow para converter as imagens locais; nenhuma imagem é enviada a um serviço. Para inspeção, use um renderizador PDF disponível. Neste computador:

```powershell
& 'C:/Program Files (x86)/gs/gs8.64/bin/gswin32c.exe' -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r90 '-sOutputFile=validacao/pdf-oficina-%03d.png' materiais/pdf/oficina-completa.pdf
```

Abra todas as páginas renderizadas em tamanho legível e confira cortes, margens, contraste e caracteres. O Ghostscript localizado é antigo e foi usado apenas com os documentos deste projeto; uma instalação moderna pode ser usada para manutenção futura. Se Python 3.12/Pillow não estiver disponível, converta as imagens para JPEG com um editor instalado e siga as entradas documentadas no script. Não declarar PDF atualizado ou inspecionado sem executar e conferir.

## Autoria e cessão de direitos

Desenvolvido por **Audrey Regison dos Santos Cardoso**.

Todos os direitos patrimoniais sobre o desenvolvimento e os materiais autorais deste projeto foram cedidos à **Federação Espírita do Amapá — FEAP**, conforme declaração solicitada pela responsável pelo projeto. O rodapé das páginas exibe a declaração de cessão; a autoria permanece registrada neste README e nos materiais em PDF.

A declaração refere-se à produção autoral do projeto. Fontes, obras doutrinárias, documentos pedagógicos, marcas, logotipos e materiais de terceiros conservam os direitos e condições de seus respectivos titulares; sua disponibilidade no projeto não comprova autorização de redistribuição. Este registro não representa garantia sobre direitos de terceiros.

## Referências, permissões e distribuição

A bibliografia fica em **referencias.html**, disponível no menu das seis páginas de conteúdo. A fonte compartilhada **conteudos/referencias.py** alimenta essa página e o capítulo final de cada apostila. Os três antigos cards “Referências e condições de uso” foram retirados das atividades; seus endereços com #referencias continuam levando a um link discreto para a página central. Links diretamente ligados à pesquisa, ao planejamento, ao histórico e às ferramentas permanecem nas atividades.

As condições de acesso gratuito relevantes para escolher uma ferramenta permanecem nos comparativos e exercícios. Procedimentos de geração, hospedagem, empacotamento e permissões de distribuição são documentados aqui, fora do percurso pedagógico.

O modelo Afetividade na Família menciona **O Coração cheio**, da Turma da Mônica em Jesus no Lar. Essa história não foi reproduzida nem tratada como obra fundamental no guia. A publicação dos materiais do projeto foi autorizada pela responsável. O exemplo de caridade do guia é autoral, não uma transcrição dessa história. O modelo pedagógico mantém sua atribuição às facilitadoras Larissa e Rayra, data 16/08/2025, e sua sequência de mediação dialógica.

Os símbolos das plataformas servem à identificação de links; não indicam parceria ou endosso à FEAP. Recursos institucionais existentes foram preservados. O modelo e o recorte da questão 886 estão autorizados para publicação.

## Publicação e direitos

A responsável autorizou a publicação dos materiais existentes e futuros, incluindo o modelo pedagógico e o PDF da questão 886. Preserve os créditos e as atribuições. Não é necessária confirmação adicional de direitos para publicação dos materiais deste projeto.

A pasta atual é a única raiz de desenvolvimento, versionamento e hospedagem. Não gere cópias de produção ou ZIPs. O ZIP histórico permanece apenas localmente. `.gitignore` exclui arquivos internos do versionamento; `.assetsignore` define os arquivos públicos. Novos materiais devem ficar em `materiais/`; novos recursos visuais, em `assets/`. Atualize as regras se forem usadas outras pastas, sem incluir credenciais ou backups.

O projeto já está versionado nesta pasta, com o remoto `https://github.com/audreyrdsc/oficinaevangelizacao.git`. A configuração `wrangler.jsonc` usa a raiz como diretório de arquivos estáticos e `404.html` para endereços inexistentes. Antes de cada commit ou envio autorizado, revise `git status`, os arquivos selecionados e `.assetsignore`; publique somente os arquivos públicos do site. Não envie credenciais, cópias de recuperação ou arquivos internos. Teste navegação e downloads antes de uma nova publicação. Commit, push e implantação devem seguir instrução explícita da responsável.

## Conferência de links e responsividade

`scripts/validar.py` confere caminhos e âncoras locais. Links oficiais, limites gratuitos, disponibilidade com login, cotas individuais e comportamento regional precisam de revisão perto da oficina. Registre erros e alternativas, sem prometer recursos ilimitados.

Em navegador real, conferir larguras de 360, 390, 768, 1024 e 1440 pixels, orientação horizontal e vertical, zoom de 200% e projeção. Percorrer por teclado, testar foco, links diretos, anterior/próxima, voltar/avançar, atualização, cópia e sua alternativa, filtros combinados, persistência após recarregar, armazenamento negado e reinício cancelado/confirmado. Testar impressão com seções abertas e fechadas. Validar contraste e leitor de tela com pessoas e ferramentas apropriadas.

O progresso usa exclusivamente a chave `feap-oficina-2027-progresso-v1` do localStorage, contendo IDs de exercícios. Campos de planejamento e respostas não são armazenados pelo guia. O botão de reinício pede confirmação e altera somente essa chave. Não há sincronização entre aparelhos; apagar dados do navegador pode apagar o progresso.

## Manutenção

O PDF fornecido para o estudo da questão 886 está organizado em `materiais/referencias/o-livro-dos-espiritos-questao-886.pdf`, sem alteração de seus bytes. A página `materiais/referencias/questao-886.html` oferece consulta, download e instruções para anexá-lo no NotebookLM. Está ligada ao módulo 03, ao guia e à área de materiais da página inicial. O arquivo original da raiz foi movido para essa pasta, com cópia de recuperação preservada.

O ícone PDF ao lado do NotebookLM abre o documento em nova aba, preservando a página da atividade. A página de apoio também apresenta a referência online em cartão com ícone de livro, título, indicação da questão e descrição curta. Nela, o botão **Copiar PDF (se compatível)** tenta copiar o conteúdo em `application/pdf` somente quando `ClipboardItem.supports` confirma suporte. Sem suporte, mantém o download nativo; em caso de recusa, oferece download. Não copia caminho ou texto fingindo ser arquivo, não usa formatos personalizados incompatíveis e não garante que o NotebookLM aceite colagem de PDF. O caminho confiável é baixar e usar **Adicionar fontes**. Não há envio de arquivos pelo guia. A cópia utiliza bytes incorporados apenas na página de apoio, sem buscar o PDF por rede, inclusive quando ela é aberta localmente. Os testes de DOM simulado verificam bytes e decisões da lógica; permissões e colagem reais precisam de navegador disponível.

O recorte fornecido integra os materiais autorizados para publicação. Para trocar ou acrescentar documentos, edite `conteudos/documentos.json`, mantenha os caminhos existentes ou atualize-os, regenere o HTML e confira a página de apoio e os arquivos públicos.

Antes de cada edição, guarde uma cópia de recuperação. Atualize fontes e condições de ferramentas, revise linguagem e referências, regenere HTML e PDFs, valide os links, teste em aparelhos representativos e confira os arquivos públicos. Registre evidências e pendências. Preserve o modelo original; alterações doutrinárias exigem fonte conferida e decisão do evangelizador responsável.

## Cards das trilhas e cores institucionais

A Oficina possui oito cards “Continue em casa”, cada um separado do painel de conteúdo do seu módulo. O Guia de Orientação usa seções temáticas e mantém #guia-1 a #guia-8 como âncoras de compatibilidade. Na oficina, somente o agrupamento da etapa ativa fica visível. Cada acesso mantém exercicios-praticos.html#trilha-N e o título oficial de programa.TRILHAS. O componente de navegação é compartilhado com o card verde do Módulo 09, que foi preservado.

As descrições e os SVGs ficam em conteudos/acessos_trilhas.py. A variação usa laboratorio-acesso--trilha e variáveis --trilha-* em assets/css/estilos.css; não exige JavaScript adicional. Para alterar a apresentação, edite esses arquivos e scripts/gerar_site.py, regenere o HTML, execute as verificações e confira os arquivos públicos.

A análise de assets/imagens/logo.png identificou amostras RGB presentes no arquivo original: violeta #3E4096, azul #1F79C3, verde #00A758 e amarelo-dourado #FFCC29. Há gradientes: essas amostras não substituem um manual oficial de identidade. O ocre foi obtido escurecendo o dourado com preto: normal #735C12 (45% da cor original), hover #635010 (39%), foco #6B5611 (42%), ativo #57450E (34%) e borda #5C490F (36%). Os valores são centralizados nas variáveis CSS; os demais componentes mantêm suas cores.

Contraste calculado de texto branco: 6,42:1 no normal, 7,82:1 em hover, 7,08:1 em foco e 9,28:1 no ativo. Ícones brancos sobre a superfície suave: mínimo 5,34:1. Há foco de 3 px, afastamento de 4 px, navegação nativa por link e preferência por movimento reduzido. Os cálculos verificam contraste, não certificam conformidade integral WCAG ou aparência em aparelhos. Evidências: validacao/paleta-feap-trilhas.json e validacao/cards-trilhas.json. Testar os cards em 320, 390, 768, 1024 e 1440 px, teclado, toque, zoom e impressão quando houver navegador acessível.

## Papel de carta do módulo 5

A atividade unificada e as opções do formulário ficam em `conteudos/papel_carta.py`; a lógica de atualização do prompt está em `assets/js/interatividade.js`. Após editá-las, regenere os HTMLs e valide a atividade. As escolhas são locais e não são enviadas automaticamente.

## Atividades do módulo 5

O card **Personalize seu material**, após os tutoriais complementares da oficina, configura um material por vez em nove categorias e 24 tipos. Seu catálogo, limites, valores iniciais e instruções estão em `conteudos/personalize_material.py`; a renderização está em `scripts/gerar_site.py` e a atualização em `assets/js/interatividade.js`. Campos de outros tipos ficam ocultos, desativados e fora do prompt. As escolhas não são transmitidas nem armazenadas. Referências marcadas precisam ser anexadas diretamente à IA. O Mapa das Virtudes exige a obra legível e a exportação de qualquer material aguarda a escolha entre PDF, PNG ou ambos. Sem JavaScript, o texto inicial pode ser selecionado e editado manualmente.

Os tutoriais criativos adicionais estão em `conteudos/recursos_criativos_modulo5.py`; o Mapa das Virtudes usa `conteudos/mapa_virtudes.py`. A adequação a Infância, Juventude e Pais está em `conteudos/publicos_modulo5.py`. No Mapa das Virtudes, a quantidade de participantes varia de 5 a 20 (padrão 12) e atualiza o prompt e a distribuição cooperativa dos núcleos. As escolhas são independentes e não são enviadas nem armazenadas. A atividade solicita uma edição legível de O Evangelho segundo o Espiritismo para conferir citações literais antes de gerar materiais; o site não contém citações pré-selecionadas desse jogo nem anexa o livro automaticamente.

As versões recuperadas das sete atividades complementares da oficina estão em `conteudos/atividades_modulo5.py`. Edite essa fonte para atualizar textos, prompts e controles do módulo 5; as fontes compartilhadas do guia e do laboratório permanecem em `conteudos/programa.py`. Regenere e valide os HTMLs após alterações.

## Planejamento do módulo 4

Os prompts e tutoriais restaurados da oficina estão em `conteudos/planejamento_modulo4.py`. O formulário é gerado em `scripts/gerar_site.py` e atualizado localmente por `assets/js/interatividade.js`. Mantenha público e faixa etária junto à modalidade, data e facilitadores ao alterar o planejamento. Regenere e valide os HTMLs.
