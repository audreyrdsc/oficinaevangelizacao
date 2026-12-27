'use strict';
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
// Dica flutuante fora das tabelas roláveis; título nativo funciona sem JavaScript.
const dicaPlataforma=$('#dica-plataforma');let plataformaAtiva=null,tempoDica;
function esconderDica(){clearTimeout(tempoDica);plataformaAtiva?.removeAttribute('aria-describedby');plataformaAtiva=null;if(dicaPlataforma)dicaPlataforma.hidden=true;}
function posicionarDica(){
 if(!plataformaAtiva||!dicaPlataforma||dicaPlataforma.hidden)return;
 const r=plataformaAtiva.getBoundingClientRect(),d=dicaPlataforma.getBoundingClientRect(),largura=document.documentElement.clientWidth,altura=window.innerHeight;
 const esquerda=Math.max(12,Math.min(r.left+(r.width-d.width)/2,largura-d.width-12));
 const abaixo=r.bottom+6,cima=abaixo+d.height<=altura-12?abaixo:r.top-d.height-6;
 dicaPlataforma.style.left=esquerda+'px';dicaPlataforma.style.top=Math.max(12,Math.min(cima,altura-d.height-12))+'px';
}
function mostrarDica(link){if(!dicaPlataforma)return;esconderDica();plataformaAtiva=link;dicaPlataforma.textContent=link.dataset.dica;link.setAttribute('aria-describedby','dica-plataforma');dicaPlataforma.hidden=false;posicionarDica();}
if(dicaPlataforma){
 const adiar=()=>{clearTimeout(tempoDica);if(document.activeElement!==plataformaAtiva)tempoDica=setTimeout(esconderDica,180);};
 $$('[data-dica]').forEach(a=>{a.removeAttribute('title');a.addEventListener('mouseenter',()=>mostrarDica(a));a.addEventListener('mouseleave',adiar);a.addEventListener('focus',()=>mostrarDica(a));a.addEventListener('blur',esconderDica);a.addEventListener('click',esconderDica);});
 dicaPlataforma.addEventListener('mouseenter',()=>clearTimeout(tempoDica));dicaPlataforma.addEventListener('mouseleave',adiar);
 document.addEventListener('keydown',e=>{if(e.key==='Escape')esconderDica();});
 window.addEventListener('resize',posicionarDica);window.addEventListener('scroll',esconderDica,true);window.addEventListener('pagehide',esconderDica);
}
// Retornos de ações expiram por elemento; um novo aviso reinicia seu prazo.
const avisosTemporarios=new Map();
function mensagemTemporaria(e,texto,duracao=5000){
 if(!e)return;clearTimeout(avisosTemporarios.get(e)?.timer);
 const aviso={};avisosTemporarios.set(e,aviso);e.textContent='';
 requestAnimationFrame(()=>{
  if(avisosTemporarios.get(e)!==aviso)return;e.textContent=texto;
  if(duracao>0)aviso.timer=setTimeout(()=>{if(avisosTemporarios.get(e)===aviso){e.textContent='';avisosTemporarios.delete(e);}},duracao);
 });
}
function avisar(t,duracao=5000){mensagemTemporaria($('#status'),t,duracao);}
function limparAvisos(){avisosTemporarios.forEach((a,e)=>{clearTimeout(a.timer);e.textContent='';});avisosTemporarios.clear();}
window.addEventListener('pagehide',limparAvisos);window.addEventListener('hashchange',limparAvisos);
async function copiar(id){
 const e=document.getElementById(id);if(!e){avisar('Texto não encontrado.');return;}
 const t=e.innerText||e.textContent;const textoQuestao=e.dataset.copiaQuestao!==undefined;const sucesso=textoQuestao?'Texto da questão 886 copiado para a área de transferência.':'Prompt copiado para a área de transferência.';
 try{if(!navigator.clipboard?.writeText)throw Error();await navigator.clipboard.writeText(t);avisar(sucesso);}
 catch{const foco=document.activeElement,a=document.createElement('textarea');a.value=t;a.readOnly=true;a.style.cssText='position:fixed;left:-9999px;top:0';document.body.append(a);a.select();let ok=false;try{ok=document.execCommand('copy');}catch{}a.remove();foco?.focus({preventScroll:true});if(ok){avisar(sucesso);return;}if(textoQuestao)e.removeAttribute('class');const r=document.createRange();r.selectNodeContents(e);const s=window.getSelection();s.removeAllRanges();s.addRange(r);avisar('Texto selecionado. Use Ctrl+C ou a opção Copiar do dispositivo.',9000);}
}
window.copiar=copiar;

// Público independente por atividade do módulo 5; escolhas somente em memória.
$$('[data-publico-atividade]').forEach(form=>{
 const id=form.dataset.publicoAtividade;
 const publico=document.getElementById(id+'-publico');
 const faixa=document.getElementById(id+'-faixa');
 const participantes=document.getElementById(id+'-participantes');
 const prompt=document.getElementById(id);
 const dados=JSON.parse(document.getElementById(id+'-publico-dados').textContent);
 let publicoAnterior=publico.value;
 const atualizar=()=>{
  if(publico.value!==publicoAnterior){
   const faixas=dados.faixas[publico.value]||[];
   faixa.replaceChildren(...(faixas.length?faixas:['Não se aplica — público adulto']).map(texto=>{
    const option=document.createElement('option');
    option.value=faixas.length?texto:'';option.textContent=texto;return option;
   }));
   faixa.disabled=!faixas.length;
   publicoAnterior=publico.value;
  }
  const contexto=publico.value==='Pais'
   ? 'Público: Pais — pais e responsáveis adultos; faixa etária: não se aplica.'
   : 'Público: '+publico.value+'; faixa etária: '+faixa.value+'.';
  const primeiraInfancia=publico.value==='Infância'&&Number.parseInt(faixa.value,10)<=6;
  const quantidade=participantes?Number(participantes.value):12;
  let organizacao='';
  if(participantes){
   if(quantidade<=8)organizacao='Organização para '+quantidade+' participantes: um único círculo, com pistas compartilhadas.';
   else{
    const nucleos=Math.ceil(quantidade/4),base=Math.floor(quantidade/nucleos),resto=quantidade%nucleos;
    const tamanhos=Array.from({length:nucleos},(_,indice)=>base+(indice<resto?1:0));
    organizacao='Organização para '+quantidade+' participantes: '+nucleos+' núcleos de apoio com '+tamanhos.join(', ')+' pessoas, respectivamente. Todos integram uma única expedição e compartilham as descobertas.';
   }
  }
  prompt.textContent='Escreva em português do Brasil. Encontro de Evangelização Espírita com '+quantidade+' participantes. '+contexto+'\n\n'
   +dados.orientacoes[publico.value]+(primeiraInfancia?'\n\n'+dados.primeiraInfancia:'')
   +'\n\n'+dados.comum+(organizacao?'\n\n'+organizacao:'')+'\n\n'+dados.base;
 };
 form.addEventListener('change',atualizar);
 form.addEventListener('submit',evento=>evento.preventDefault());
 atualizar();
});
// Ateliê do módulo 5: um material por vez, sem transmissão ou persistência.
const materialForm=document.getElementById('pm-form');
if(materialForm){
 const config=JSON.parse(document.getElementById('pm-config').textContent);
 const campos=new Map(Array.from(document.querySelectorAll('[id]')).filter(elemento=>elemento.id.startsWith('pm-')).map(elemento=>[elemento.id,elemento]));
 const campo=nome=>campos.get('pm-'+nome);
 const texto=nome=>campo(nome).value.trim();
 const copia=document.querySelector('[data-copy="pm-prompt"]');
 const ativar=(elemento,ativo)=>{
  elemento.hidden=!ativo;
  elemento.querySelectorAll('input,select,textarea').forEach(input=>{input.disabled=!ativo;});
 };
 const opcoes=(select,valores,selecionado)=>{
  select.replaceChildren(...valores.map(([valor,rotulo])=>{
   const option=document.createElement('option');option.value=valor;option.textContent=rotulo;return option;
  }));
  if(selecionado!==undefined)select.value=selecionado;
 };
 let categoriaAnterior=texto('categoria'),tipoAnterior=texto('tipo'),publicoAnterior=texto('publico'),modoAntesMapa='autoral';
 const atualizar=()=>{
  const categoria=config.categorias.find(item=>item.id===texto('categoria'));
  if(categoriaAnterior!==categoria.id){
   opcoes(campo('tipo'),categoria.tipos.map(item=>[item.id,item.titulo]));
   categoriaAnterior=categoria.id;
  }
  const tipo=categoria.tipos.find(item=>item.id===texto('tipo'));
  const mudouTipo=tipoAnterior!==tipo.id;
  const publico=texto('publico');
  if(publicoAnterior!==publico){
   const faixas=config.faixas[publico]||[];
   opcoes(campo('faixa'),faixas.length?faixas.map(faixa=>[faixa,faixa]):[['','Não se aplica — público adulto']]);
   campo('faixa').disabled=!faixas.length;publicoAnterior=publico;
  }
  for(const grupo of config.categorias){
   for(const item of grupo.tipos){
    const ativo=item.id===tipo.id;
    const fieldset=campo('detalhes-'+item.id);
    fieldset.disabled=!ativo;ativar(fieldset,ativo);
    if(ativo&&mudouTipo){
     item.campos.forEach(detalhe=>{
      const input=campo(item.id+'-'+detalhe.nome);
      if(detalhe.tipo==='checkbox')input.checked=detalhe.valor;else input.value=String(detalhe.valor);
     });
    }
   }
  }
  const mapa=tipo.id==='virtudes',slides=tipo.id==='slides';
  if(mapa&&tipoAnterior!=='virtudes')modoAntesMapa=texto('conteudo');
  if(!mapa&&tipoAnterior==='virtudes')campo('conteudo').value=modoAntesMapa;
  if(mapa)campo('conteudo').value='literal';
  campo('conteudo').disabled=mapa;
  campo('formato').disabled=mapa||slides;
  campo('formato-nota').textContent=mapa?'Este mapa usa A3 horizontal e alternativa em duas folhas A4.':slides?'Slides usam a proporção 16:9.':'O formato escolhido será aplicado ao material impresso.';
  ativar(campo('tema-extra-grupo'),texto('tema')==='Outro');
  ativar(campo('cenario-extra-grupo'),texto('cenario')==='Personalizado');
  ativar(campo('silencio-grupo'),tipo.id==='sonorizada');
  if(tipo.id==='carta'){
   const input=campo('carta-quantidade_linhas');
   input.disabled=!campo('carta-linhas').checked;input.closest('label').hidden=input.disabled;
  }
  campo('livro-link').hidden=!mapa;
  const literal=texto('conteudo')==='literal';
  campo('fonte-nota').textContent=mapa?'Anexe uma edição legível de O Evangelho segundo o Espiritismo. O link abre o livro; ele não é anexado automaticamente.':literal?'Anexe a obra da qual serão retiradas as citações literais. A IA deverá lê-la antes de prosseguir.':'O conteúdo será autoral; referências informadas precisam de conferência humana.';
  tipoAnterior=tipo.id;
  const erros=[];
  materialForm.querySelectorAll('input,select,textarea').forEach(input=>{
   if(input.disabled)return;
   if(input.getAttribute('required')!==null&&!input.value.trim())erros.push('Preencha '+(input.closest('label')?.textContent.split('\n')[0]||input.id)+'.');
   else if(input.type==='number'){
    const n=Number(input.value),min=Number(input.getAttribute('min')),max=Number(input.getAttribute('max'));
    if(!Number.isInteger(n)||n<min||n>max)erros.push('Revise '+input.closest('label').textContent+': use um número inteiro de '+min+' a '+max+'.');
   }
  });
  const quantidade=Number(texto('participantes'));
  if(!Number.isInteger(quantidade)||quantidade<5||quantidade>20)erros.push('Escolha de 5 a 20 participantes.');
  if(erros.length){
   copia.disabled=true;campo('aviso').textContent=erros.join(' ');
   campo('prompt').textContent='Complete os campos indicados para atualizar o prompt.';return;
  }
  copia.disabled=false;
  campo('aviso').textContent='Prompt atualizado. Revise, copie e anexe os arquivos necessários na ferramenta escolhida.';
  const faixa=texto('faixa');
  const contexto=[
   'Público: '+publico+(publico==='Pais'?'; faixa etária: não se aplica — público adulto.':'; faixa etária: '+faixa+'.')+' Participantes: '+quantidade+'.',
   'Tema: '+(texto('tema')==='Outro'?texto('tema-extra'):texto('tema'))+'.',
   'Objetivo: '+texto('objetivo')+'.',
   'Momento de utilização: '+texto('momento')+'.',config.orientacoes[publico]
  ];
  if(publico==='Infância'&&Number.parseInt(faixa,10)<=6)contexto.push(config.primeiraInfancia);
  const material=['Categoria: '+categoria.titulo+'. Tipo: '+tipo.titulo+'.'];
  tipo.campos.forEach(detalhe=>{
   const input=campo(tipo.id+'-'+detalhe.nome);
   if(input.disabled)return;
   const valor=detalhe.tipo==='checkbox'?(input.checked?'Sim':'Não'):input.value.trim();
   if(valor)material.push(detalhe.rotulo+': '+valor+'.');
  });
  material.push(tipo.instrucao);
  const formato=mapa?'A3 horizontal e alternativa em duas folhas A4':slides?'16:9':texto('formato');
  const visual=['Estilo único: '+texto('estilo')+'. Paleta: '+texto('paleta')+'. Formato: '+formato+'.','Cenário: '+(texto('cenario')==='Personalizado'?texto('cenario-extra'):texto('cenario'))+'.'];
  for(const [nome,rotulo] of [['personagens','Personagens e características'],['elementos','Elementos desejados'],['evitar','Evitar na composição']])if(texto(nome))visual.push(rotulo+': '+texto(nome)+'.');
  visual.push(campo('continuidade').checked?config.continuidade:'Use exclusivamente o estilo escolhido em todas as imagens.');
  const acessibilidade=[config.permanente];
  config.acessibilidade.forEach((item,i)=>{if(campo('acesso-'+i).checked)acessibilidade.push(item+'.');});
  if(tipo.id==='sonorizada'&&campo('silencio').checked)acessibilidade.push('Inclua uma alternativa silenciosa com acompanhamento visual e texto equivalente.');
  if(texto('acesso-extra'))acessibilidade.push('Outras necessidades: '+texto('acesso-extra')+'.');
  const referencias=[];
  if(literal)referencias.push('Consulte a obra anexada antes de selecionar citações. Preserve exatamente palavras, grafia, acentuação e pontuação; não una passagens diferentes nem invente trechos. Registre autor, título, tradutor, edição, capítulo, item, páginas disponíveis e autoria interna de mensagens. Adapte somente as explicações autorais, mantendo-as separadas das citações.');
  else referencias.push('Crie conteúdo autoral. Não invente citações ou referências e não apresente criações como trechos de uma obra. Referências informadas não equivalem a fontes verificadas.');
  if(texto('referencias'))referencias.push('Referências informadas: '+texto('referencias')+'.');
  const anexos=[];
  if(literal)anexos.push(mapa?'edição de O Evangelho segundo o Espiritismo':'obra para citações literais');
  if(campo('anexo-plano').checked){anexos.push('planejamento');referencias.push('Consulte o planejamento anexado e alinhe o material ao objetivo e à etapa informados.');}
  if(campo('anexo-imagem').checked){anexos.push('imagem de referência');referencias.push('Consulte a imagem de referência e preserve as características solicitadas, respeitando o estilo escolhido.');}
  if(campo('anexo-logo').checked){anexos.push('logo original');referencias.push('Insira a logo original sem redesenhá-la; preserve textos, cores, formas e proporções. Não crie uma marca substituta nem altere seu desenho.');}
  if(anexos.length)referencias.push('Anexos necessários: '+anexos.join('; ')+'. Antes de elaborar o conteúdo, verifique se todos estão presentes e legíveis. Se algum estiver ausente ou ilegível, solicite apenas os arquivos necessários e aguarde. As marcações do formulário não comprovam o envio nem a leitura dos arquivos.');
  const revisao=config.revisao+(texto('observacoes')?'\nObservações adicionais: '+texto('observacoes'):'');
  const partes={contexto:contexto.join('\n'),material:material.join('\n'),visual:visual.join('\n'),acessibilidade:acessibilidade.join('\n'),referencias:referencias.join('\n'),revisao,encerramento:config.encerramento};
  campo('prompt').textContent=config.template.replace(/\{(\w+)\}/g,(_,chave)=>partes[chave]);
 };
 materialForm.addEventListener('input',atualizar);
 materialForm.addEventListener('change',atualizar);
 materialForm.addEventListener('submit',evento=>evento.preventDefault());
 atualizar();
}
// PNGs já incorporados ao HTML: não depende de fetch ou canvas em file://.
let imagensCopiaveis={};try{imagensCopiaveis=JSON.parse($('#imagens-copiaveis')?.textContent||'{}');}catch{}
async function copiarImagem(chave,botao){
 if(botao.disabled)return;
 const retorno=$('[data-image-status]',botao.closest('.quadro-comparacao'));
 const informar=(t,duracao=5000)=>mensagemTemporaria(retorno||$('#status'),t,duracao);
 if(!imagensCopiaveis[chave]){informar('Imagem indisponível para cópia. Use o ícone de download (Salvar PNG).',12000);return;}
 if(!navigator.clipboard?.write||typeof ClipboardItem==='undefined'){informar('Este navegador não permite copiar a imagem automaticamente. Use o ícone de download (Salvar PNG) e anexe o arquivo, ou clique na imagem com o botão direito (no celular, toque e segure) para ver as opções disponíveis.',12000);return;}
 botao.disabled=true;botao.setAttribute('aria-busy','true');informar('Copiando imagem…',0);
 try{
  const binario=atob(imagensCopiaveis[chave]),bytes=Uint8Array.from(binario,c=>c.charCodeAt(0));
  const png=new Blob([bytes],{type:'image/png'});
  await navigator.clipboard.write([new ClipboardItem({'image/png':png})]);
  informar('Imagem copiada para a área de transferência.');
 }catch{informar('O navegador bloqueou a cópia da imagem. Use o ícone de download (Salvar PNG) e anexe o arquivo, ou use as opções da própria imagem.',12000);}
 finally{botao.disabled=false;botao.removeAttribute('aria-busy');}
}
// PDF original incorporado uma vez por página, também utilizável em file://.
let pdfsCopiaveis={};try{pdfsCopiaveis=JSON.parse($('#pdfs-copiaveis')?.textContent||'{}');}catch{}
function baixarPDF(link){
 const a=document.createElement('a');a.href=link.href;a.setAttribute('download',link.getAttribute('download')||'documento.pdf');document.body.append(a);a.click();a.remove();
}
async function copiarPDF(evento,link){
 if(link.getAttribute('aria-busy')==='true'){evento.preventDefault();return;}
 let compativel=false;
 try{compativel=!!navigator.clipboard?.write&&typeof ClipboardItem!=='undefined'&&typeof ClipboardItem.supports==='function'&&ClipboardItem.supports('application/pdf');}catch{}
 if(!compativel){avisar('Este navegador não copia PDF como arquivo. Baixe o PDF e anexe-o em “Adicionar fontes” no NotebookLM.',12000);return;}
 evento.preventDefault();link.setAttribute('aria-busy','true');link.setAttribute('aria-disabled','true');avisar('Copiando PDF…',0);
 try{
  const arquivo=pdfsCopiaveis[link.dataset.copyPdf];if(!arquivo?.base64)throw Error('PDF indisponível');
  const bytes=Uint8Array.from(atob(arquivo.base64),c=>c.charCodeAt(0)),pdf=new Blob([bytes],{type:'application/pdf'});
  await navigator.clipboard.write([new ClipboardItem({'application/pdf':pdf})]);
  avisar('Conteúdo PDF copiado. A colagem como arquivo depende da ferramenta; se ela não aceitar, baixe e anexe o PDF pela página de apoio.',12000);
 }catch{try{baixarPDF(link);}catch{}avisar('Não foi possível copiar o PDF. Use o arquivo baixado ou os links da página de apoio para anexá-lo no NotebookLM.',12000);}
 finally{link.removeAttribute('aria-busy');link.removeAttribute('aria-disabled');}
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(b)copiar(b.dataset.copy);const imagem=e.target.closest('[data-copy-image]');if(imagem)copiarImagem(imagem.dataset.copyImage,imagem);const pdf=e.target.closest('[data-copy-pdf]');if(pdf)copiarPDF(e,pdf);});
async function tela(){try{if(document.fullscreenElement)await document.exitFullscreen();else if(document.documentElement.requestFullscreen)await document.documentElement.requestFullscreen();else avisar('Tela cheia indisponível; use o modo de apresentação do navegador.');}catch{avisar('O navegador não permitiu tela cheia.');}}
window.tela=tela;$$('[data-fullscreen]').forEach(b=>b.addEventListener('click',tela));
$('#orientacoes')?.addEventListener('click',e=>{const a=document.body.classList.toggle('mostrar-orientacoes');e.currentTarget.setAttribute('aria-pressed',String(a));e.currentTarget.textContent=a?'Ocultar orientações do facilitador':'Mostrar orientações do facilitador';});
// Hash nativo preserva endereços e histórico; pageshow não força a rolagem.
const etapas=$$('[data-etapa]');let atual=0;
function mostrarEtapa(focar=false){
 if(!etapas.length)return;let hash;try{hash=decodeURIComponent(location.hash.slice(1));}catch{hash='';}
 const antigo=/^etapa([0-8])$/.exec(hash),alvo=document.getElementById(hash),etapa=alvo?.closest('[data-etapa]');
 if(antigo)atual=Number(antigo[1]);else if(etapa)atual=etapas.indexOf(etapa);
 etapas.forEach((e,i)=>{e.hidden=i!==atual;});$$('.etapas-nav a').forEach((a,i)=>{if(i===atual)a.setAttribute('aria-current','step');else a.removeAttribute('aria-current');});
 $('#prog').value=atual+1;$('#pos').textContent=`${atual+1} / ${etapas.length} etapas (inclui intervalo)`;
 $('#anterior').href='#'+etapas[Math.max(0,atual-1)].id;$('#anterior').setAttribute('aria-disabled',String(atual===0));
 $('#proxima').href=atual<etapas.length-1?'#'+etapas[atual+1].id:'exercicios-praticos.html';$('#proxima').textContent=atual<etapas.length-1?'Próxima':'Continuar no laboratório';
 if(focar){if(alvo&&alvo!==etapas[atual]){for(let p=alvo.parentElement;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;alvo.scrollIntoView({block:'start'});}else{$('h2',etapas[atual])?.focus({preventScroll:true});etapas[atual].scrollIntoView({block:'start'});}}
}
function ir(n){if(etapas.length)location.hash=etapas[Math.max(0,Math.min(etapas.length-1,n))].id;}
window.ir=ir;
if(etapas.length){mostrarEtapa();window.addEventListener('hashchange',()=>mostrarEtapa(true));window.addEventListener('pageshow',()=>mostrarEtapa());$('#anterior').addEventListener('click',e=>{if(atual===0)e.preventDefault();});document.addEventListener('keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.defaultPrevented||e.target.closest('input,textarea,select,button,a,summary,[contenteditable]'))return;if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();ir(atual+(e.key==='ArrowRight'?1:-1));}});}
function compor(){const a=$('#composto');if(!a)return;a.textContent=$$('.parte:checked').map(e=>e.dataset.texto).join('\n');$('[data-copy="composto"]').disabled=!a.textContent.trim();if(!a.textContent.trim())a.textContent='Selecione ao menos um componente.';}
window.compor=compor;$$('.parte').forEach(e=>e.addEventListener('change',compor));compor();
let publicoPlanoAnterior='';
function montar(){const f=$('#planejamento'),t=$('#plano-template');if(!f||!t)return;const publico=$('#f-publico'),faixa=$('#f-faixa'),dadosFaixas=$('#plano-faixas');if(publico&&faixa&&dadosFaixas&&publico.value!==publicoPlanoAnterior){const faixas=JSON.parse(dadosFaixas.textContent)[publico.value]||[];const anterior=faixa.value;faixa.replaceChildren(...(faixas.length?faixas:['Não se aplica']).map(texto=>{const o=document.createElement('option');o.value=faixas.length?texto:'';o.textContent=texto;return o;}));if(!publicoPlanoAnterior&&faixas.includes(anterior))faixa.value=anterior;faixa.disabled=!faixas.length;publicoPlanoAnterior=publico.value;}const inputs=$$('input,select',f),ok=inputs.every(e=>e.checkValidity()&&(!e.required||e.value.trim()));$('[data-copy="personalizado"]').disabled=!ok;$('#form-aviso').textContent=ok?'Prompt atualizado automaticamente. Revise e copie. Se desejar, anexe referências na IA.':'Preencha os campos obrigatórios; quantidade e duração devem ser números positivos no intervalo indicado.';if(!ok)return;let texto=JSON.parse(t.textContent);const modalidadePlano={'Infância':'INFANTIL','Juventude':'JUVENIL','Pais':'DOS PAIS'};texto=texto.replaceAll('{modalidade}',modalidadePlano[publico?.value]||'A DEFINIR');inputs.forEach(e=>{let valor=e.value.trim()||'A definir';if(e.type==='date'&&e.value){const [ano,mes,dia]=e.value.split('-');valor=`${dia}/${mes}/${ano}`;}if(e.name==='modalidade')valor=valor.toLocaleUpperCase('pt-BR');if(e.name==='publico'&&faixa?.value)valor+=' — '+faixa.value;texto=texto.replaceAll('{'+e.name+'}',valor);});const referenciaPlano=$('#plano-ref-sim');if(referenciaPlano)texto=referenciaPlano.checked?'O usuário deseja anexar um arquivo de referência. É obrigatório que o arquivo esteja anexado e acessível: antes de elaborar o planejamento ou gerar qualquer material, verifique se ele está disponível e pode ser lido. Se estiver ausente, solicite o anexo e aguarde antes de elaborar qualquer conteúdo; se não puder ser lido, solicite um arquivo legível e aguarde. Consulte o documento e use seu conteúdo pertinente como base do planejamento.\n\n'+texto:texto+'\n\nNão há arquivo de referência anexado; use apenas os dados informados e não afirme ter consultado um arquivo.';$('#personalizado').textContent=texto;}
window.montar=montar;$('#planejamento')?.addEventListener('input',montar);$('#planejamento')?.addEventListener('change',montar);$('#planejamento')?.addEventListener('submit',e=>{e.preventDefault();montar();});montar();
// O projeto integrador compõe somente texto local; não persiste escolhas nem chama IA.
const projetoRaiz=$('#projeto-integrador'),projetoForm=$('#projeto-formulario');let projetoConfig=null;
try{projetoConfig=JSON.parse($('#projeto-config')?.textContent||'null');}catch{}
function atualizarProjeto(){
 if(!projetoForm||!projetoConfig)return;
 const dados={},faltas=[],campos=projetoConfig.grupos.flatMap(g=>g.campos);
 campos.forEach(f=>{
  const e=document.getElementById('projeto-'+f.nome),valor=e.value.trim();
  const numeroValido=f.tipo!=='number'||(Number.isInteger(Number(valor))&&Number(valor)>=f.min&&Number(valor)<=f.max);
  const valido=e.checkValidity()&&numeroValido&&(!f.obrigatorio||!!valor);
  if(!valido)faltas.push(f.rotulo+(f.tipo==='number'?` (número inteiro de ${f.min} a ${f.max})`:''));e.setAttribute('aria-invalid',String(!valido));
  dados[f.nome]=valido&&valor?valor:f.obrigatorio?'[Preencher: '+f.rotulo+']':f.nome==='observacoes'?'Sem preferência adicional.':'A definir.';
 });
 const lista=(xs,vazio)=>xs.length?xs.map(t=>'- '+t).join('\n'):vazio;
 dados.extras=lista($$('[data-projeto-extra]',projetoForm).filter(e=>e.checked).map(e=>e.value),'Nenhum recurso complementar selecionado; mantenha os quatro recursos principais acima.');
 const etapasProjeto=$$('[data-projeto-etapa]',projetoRaiz),etica=$$('input',$('[data-checklist]',projetoRaiz));
 const textos=(xs,marcado)=>xs.filter(e=>e.checked===marcado).map(e=>e.parentElement.textContent.trim());
 dados.etapas_concluidas=lista(textos(etapasProjeto,true),'Nenhuma etapa declarada concluída.');
 dados.etapas_pendentes=lista(textos(etapasProjeto,false),'Nenhuma etapa pendente declarada; ainda é necessária revisão humana.');
 dados.etica_conferida=lista(textos(etica,true),'Nenhum item declarado conferido.');
 dados.etica_pendente=lista(textos(etica,false),'Nenhum item pendente declarado; as marcações não certificam o material.');
 $('#projeto-prompt').textContent=projetoConfig.template.replace(/\{([a-z_]+)\}/g,(_,nome)=>dados[nome]??'[Informação a preencher]');
 $('[data-copy="projeto-prompt"]').disabled=!!faltas.length;
 const mensagem=faltas.length?'Revise os campos antes de copiar: '+faltas.join('; ')+'.':'Prompt atualizado com suas escolhas. Revise o texto e copie quando estiver pronto.';
 if($('#projeto-aviso').textContent!==mensagem)$('#projeto-aviso').textContent=mensagem;
 $('#projeto-resumo').textContent=`${dados.publico} • ${dados.numero} participantes • ${dados.duracao} minutos • ${dados.modalidade}`;
}
if(projetoForm&&projetoConfig){
 $$('input,textarea,select',projetoRaiz).forEach(e=>{e.addEventListener('input',atualizarProjeto);e.addEventListener('change',atualizarProjeto);});
 projetoForm.addEventListener('submit',e=>{e.preventDefault();atualizarProjeto();});atualizarProjeto();
}
$$('[data-checklist]').forEach(g=>g.addEventListener('change',()=>{$('[data-check-status]',g).textContent=`${$$('input:checked',g).length} de ${$$('input',g).length} itens conferidos. A decisão final continua humana.`;}));
// Persistem apenas IDs de exercícios concluídos, sem conteúdo dos formulários.
const exercicios=$$('.exercicio'),caixas=$$('[data-completed]'),chave='feap-oficina-2027-progresso-v1';let persistente=false,concluidos=new Set();
if(exercicios.length){
 try{const d=JSON.parse(localStorage.getItem(chave)||'[]');if(Array.isArray(d))concluidos=new Set(d.filter(id=>caixas.some(c=>c.dataset.completed===id)));localStorage.setItem(chave,JSON.stringify([...concluidos]));persistente=true;}catch{}
 $('#armazenamento-status').textContent=persistente?'Progresso local disponível neste navegador.':'Armazenamento indisponível: o progresso funciona somente nesta sessão e será perdido ao recarregar.';
 function atualizar(){caixas.forEach(c=>{c.checked=concluidos.has(c.dataset.completed);});$('#contagem-geral').textContent=`${concluidos.size} de ${caixas.length} exercícios concluídos`;$('#progresso-geral').value=concluidos.size;$$('.trilha').forEach(t=>{const a=$$('[data-completed]',t),n=a.filter(c=>c.checked).length;$('progress',t).value=n;$('[data-track-count]',t).textContent=`${n} de ${a.length}`;});}
 function salvar(){if(!persistente)return;try{localStorage.setItem(chave,JSON.stringify([...concluidos]));}catch{persistente=false;$('#armazenamento-status').textContent='Não foi possível salvar; o progresso continua somente nesta sessão.';}}
 caixas.forEach(c=>c.addEventListener('change',()=>{if(c.checked)concluidos.add(c.dataset.completed);else concluidos.delete(c.dataset.completed);salvar();atualizar();}));
 $('#reiniciar').addEventListener('click',()=>{if(!window.confirm('Reiniciar a conclusão dos 54 exercícios neste navegador? Seus materiais externos não serão alterados.'))return;concluidos.clear();salvar();atualizar();avisar('Progresso reiniciado.');});
 const norm=t=>t.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLocaleLowerCase('pt-BR');exercicios.forEach(e=>{e.dataset.busca=norm(e.textContent);});
 function filtrar(){const b=norm($('#busca-exercicios').value.trim()),n=$('#nivel').value,t=$('#tipo').value;let count=0;exercicios.forEach(e=>{e.hidden=!((!b||e.dataset.busca.includes(b))&&(!n||e.dataset.nivel===n)&&(!t||e.dataset.tipo===t));if(!e.hidden)count++;});$$('.trilha').forEach(t=>{t.hidden=!$$('.exercicio',t).some(e=>!e.hidden);});$('#filtro-status').textContent=count?`${count} de ${exercicios.length} exercícios encontrados. O progresso considera todos.`:'Nenhum exercício encontrado. Limpe os filtros ou tente outra palavra.';}
 function limpar(){['busca-exercicios','nivel','tipo'].forEach(id=>{document.getElementById(id).value='';});filtrar();}
 ['busca-exercicios','nivel','tipo'].forEach(id=>document.getElementById(id).addEventListener('input',filtrar));$('#limpar-filtros').addEventListener('click',limpar);
 $('#expandir').addEventListener('click',()=>exercicios.filter(e=>!e.hidden).forEach(e=>{$('details',e).open=true;}));$('#recolher').addEventListener('click',()=>exercicios.filter(e=>!e.hidden).forEach(e=>{$('details',e).open=false;}));
 window.addEventListener('hashchange',()=>{const t=document.getElementById(location.hash.slice(1));if(t?.classList.contains('trilha')&&t.hidden){limpar();t.scrollIntoView();}});atualizar();filtrar();
}
if($('#busca-prompts')){
 const normalizarPrompt=texto=>texto.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLocaleLowerCase('pt-BR');
 const filtrarPrompts=()=>{
  const termo=normalizarPrompt($('#busca-prompts').value.trim()),categoria=$('#categoria-prompts')?.value||'';
  let quantidade=0;
  $$('.prompt-item').forEach(item=>{
   item.hidden=!!((termo&&!normalizarPrompt(item.textContent).includes(termo))||(categoria&&item.dataset.categoria!==categoria));
   if(!item.hidden)quantidade++;
  });
  $('#prompts-contagem').textContent=quantidade?`${quantidade} prompts encontrados.`:'Nenhum prompt encontrado. Tente outra palavra ou selecione todas as finalidades.';
 };
 $('#busca-prompts').addEventListener('input',filtrarPrompts);
 $('#categoria-prompts')?.addEventListener('change',filtrarPrompts);
 filtrarPrompts();
}
let estados=[];window.addEventListener('beforeprint',()=>{estados=$$('details').map(d=>[d,d.open]);estados.forEach(([d])=>{d.open=true;});});window.addEventListener('afterprint',()=>{estados.forEach(([d,a])=>{d.open=a;});estados=[];});$$('[data-print]').forEach(b=>b.addEventListener('click',()=>window.print()));

// Personalização do papel de carta no módulo 5.
const cartaForm = document.querySelector('#carta-form');
const cartaPrompt = document.querySelector('#m5-carta');
if (cartaForm && cartaPrompt) {
  const textoBaseCarta = cartaPrompt.textContent;
  const estilosCarta = {
    'Aquarela editorial': 'Use uma estética editorial infantojuvenil, delicada, poética, orgânica e acolhedora, com pintura digital de aparência artesanal de aquarela e guache sobre papel, textura granulada fina, pigmentação suave, transparências e formas orgânicas sobrepostas.',
    'Anime suave': 'Use estilo anime suave, com traços delicados, personagens expressivos e cores leves.',
    'Cartoon': 'Use estilo cartoon acolhedor, com formas arredondadas, traços simples e cores alegres e suaves.',
    'Lápis de cor': 'Use ilustração artesanal em lápis de cor, com traços suaves e textura discreta de papel.',
    'Colagem de papel': 'Use estilo de colagem de papel, com formas recortadas, camadas e texturas delicadas.',
    'Minimalista': 'Use estilo minimalista, com poucos elementos, linhas simples e amplo espaço em branco.',
    'Livro ilustrado': 'Use estilo de livro ilustrado, com pintura digital acolhedora e detalhes delicados.',
    'Arte floral botânica': 'Use estilo botânico delicado, com flores e folhas em aquarela e detalhes suaves.',
    'Estilo Ghibli': 'Use uma ilustração poética e acolhedora no estilo Ghibli, com natureza exuberante, cores suaves e aparência de animação pintada à mão.'
  };
  const faixaCarta = document.getElementById?.('carta-faixa');
  const dadosFaixasCarta = document.getElementById?.('carta-faixas');
  const publicoCarta = document.getElementById?.('carta-publico');
  const faixasCarta = dadosFaixasCarta ? JSON.parse(dadosFaixasCarta.textContent) : null;
  let publicoCartaAnterior = '';
  const atualizarCarta = () => {
    if (faixaCarta && publicoCarta && faixasCarta && publicoCarta.value !== publicoCartaAnterior) {
      const faixas = faixasCarta[publicoCarta.value] || [];
      faixaCarta.replaceChildren(...(faixas.length ? faixas : ['Não se aplica']).map(texto => {
        const option = document.createElement('option');
        option.value = faixas.length ? texto : '';
        option.textContent = texto;
        return option;
      }));
      faixaCarta.disabled = !faixas.length;
      publicoCartaAnterior = publicoCarta.value;
    }
    const dados = new FormData(cartaForm);
    const lista = nome => dados.getAll(nome).join(', ') || 'nenhum selecionado';
    const publico = dados.get('publico') === 'Pais' ? 'dos Pais' : `da ${dados.get('publico')}`;
    const faixaEtaria = dados.get('faixa') ? `, faixa etária: ${dados.get('faixa')}` : '';
    const quantidade = Number(dados.get('quantidade')) || 1;
    const variacao = quantidade > 1 ? 'Varie a composição e os detalhes entre as versões, respeitando as escolhas informadas.' : 'Respeite as escolhas informadas.';
    const abertura = `Crie ${quantidade} ${quantidade === 1 ? 'versão' : 'versões'} de papel de carta para a Evangelização ${publico}${faixaEtaria}, em formato A4 vertical (210 × 297 mm), com o tema ${dados.get('tema')} e a paisagem ${dados.get('paisagem')}. Inclua os seguintes elementos naturais: ${lista('naturais')}; personagens ou elementos simbólicos: ${lista('personagens')}. ${variacao}`;
    const restante = textoBaseCarta.slice(textoBaseCarta.indexOf('\n\n'));
    let conteudo = restante.replace(estilosCarta['Aquarela editorial'], estilosCarta[dados.get('estilo')] || estilosCarta['Aquarela editorial']);
    if (dados.get('incluir_logo') === 'sim') {
      conteudo = conteudo.replace('Não inclua logotipos, marcas institucionais, títulos, legendas, assinaturas ou marcas-d’água.', 'Não inclua outros logotipos, marcas institucionais, títulos, legendas, assinaturas ou marcas-d’água.');
      const instrucaoLogo = 'Verifique se o arquivo da logo foi anexado. Se não estiver disponível, peça que seja anexado antes de gerar os arquivos escolhidos. Insira a logo original sobre a superfície do papel, no centro superior, logo abaixo da borda, sem cobrir as linhas. Preserve integralmente seus textos, cores, formas e proporções, sem redesenhá-la. Aceite a logo em qualquer formato de imagem que consiga abrir, com ou sem fundo transparente. Se houver fundo opaco, primeiro remova apenas o fundo externo, preservando os detalhes e as áreas internas da logo, para inseri-la sem caixa ou fundo branco retangular visível. Se não conseguir abrir ou tratar o arquivo, informe a limitação e solicite um formato compatível ou uma versão com fundo transparente. Mantenha a logo nítida e com o mesmo tamanho relativo em todas as folhas, entre 22% e 25% da largura da página. Preserve os demais elementos, cores, textura e linhas do papel de carta.\n\n';
      conteudo = conteudo.replace('Ao final, pergunte se desejo gerar', instrucaoLogo + 'Ao final, pergunte se desejo gerar');
    }
    cartaPrompt.textContent = abertura + conteudo;
  };
  cartaForm.addEventListener('change', atualizarCarta);
  cartaForm.addEventListener('submit', evento => evento.preventDefault());
  atualizarCarta();
}


// Personalização local da ilustração no módulo 6.
const ilustracaoForm = document.getElementById('ilustracao-form');
const ilustracaoPrompt = document.getElementById('m6-ilustracao');
if (ilustracaoForm && ilustracaoPrompt) {
  const campoIlustracao = nome => document.getElementById(`ilustracao-${nome}`);
  const faixasIlustracao = JSON.parse(document.getElementById('ilustracao-faixas').textContent);
  let publicoAnterior = '';
  const atualizarIlustracao = () => {
    const publicoAtual = campoIlustracao('publico').value;
    const seletorFaixa = campoIlustracao('faixa');
    if (publicoAtual !== publicoAnterior) {
      const faixas = faixasIlustracao[publicoAtual] || [];
      seletorFaixa.replaceChildren(...(faixas.length ? faixas : ['Não se aplica']).map(texto => {
        const option = document.createElement('option');
        option.value = faixas.length ? texto : '';
        option.textContent = texto;
        return option;
      }));
      seletorFaixa.disabled = !faixas.length;
      publicoAnterior = publicoAtual;
    }
    const escolha = nome => {
      const select = campoIlustracao(nome);
      const campoOutro = campoIlustracao(`${nome}-outra-campo`);
      const outro = select.value === 'outra';
      campoOutro.hidden = !outro;
      return outro ? (campoIlustracao(`${nome}-outra`).value.trim() || 'a definir') : select.value;
    };
    const estilo = escolha('estilo'), tema = escolha('tema'), situacao = escolha('situacao');
    const publico = publicoAtual;
    const valor = nome => campoIlustracao(nome).value.trim();
    const publicoInfo = [`Público: ${publico}`];
    if (valor('faixa')) publicoInfo.push(`faixa etária: ${valor('faixa')}`);
    const detalhes = [`Tema: ${tema}`];
    if (valor('subtema')) detalhes.push(`Subtema: ${valor('subtema')}`);
    detalhes.push(`Situação: ${situacao}`, `Estilo visual: ${estilo}`, `Formato: ${valor('formato')}`);
    for (const [nome, titulo] of [['cenario','Cenário'],['personagens','Personagens ou elementos'],['finalidade','Finalidade pedagógica']]) {
      if (valor(nome)) detalhes.push(`${titulo}: ${valor(nome)}`);
    }
    ilustracaoPrompt.textContent = `Crie uma ilustração educativa para a Evangelização Espírita. ${publicoInfo.join('; ')}. ${detalhes.join('. ')}.\n\nAdapte a cena e a linguagem visual ao público e à finalidade pedagógica informados. Use personagens fictícios e uma representação respeitosa, inclusiva e adequada à idade. Não inclua dados pessoais, marcas, logotipos ou textos na imagem. Não invente citações ou referências. Se não puder gerar a imagem, apresente uma descrição visual clara para criação manual. Escreva em português do Brasil.`;
  };
  ilustracaoForm.addEventListener('input', atualizarIlustracao);
  ilustracaoForm.addEventListener('change', atualizarIlustracao);
  ilustracaoForm.addEventListener('submit', evento => evento.preventDefault());
  atualizarIlustracao();
}


// Ficha e cartão-resumo da personagem.
const personagemForm = document.getElementById('personagem-form');
const personagemPrompt = document.getElementById('m6-personagem');
if (personagemForm && personagemPrompt) {
  const camposPersonagem = [['nome','Nome'],['idade','Idade'],['aparencia','Aparência'],['roupas','Roupas e calçados'],['cores','Paleta de cores'],['estilo','Estilo visual'],['poses','Poses ou ações'],['detalhes','Outros detalhes']];
  const valorPersonagem = nome => document.getElementById(`personagem-${nome}`).value.trim();
  const atualizarPersonagem = () => {
    const dados = camposPersonagem.filter(([nome]) => valorPersonagem(nome)).map(([nome,rotulo]) => `${rotulo}: ${valorPersonagem(nome)}`);
    for (const [nome] of camposPersonagem) document.getElementById(`personagem-resumo-${nome}`).textContent = valorPersonagem(nome) || 'Não informado';
    personagemPrompt.textContent = `Crie uma ficha de consistência visual para uma personagem fictícia. ${dados.join('; ')}${dados.length ? '. ' : ''}Apresente também em texto na conversa a ficha de consistência da personagem e a descrição de cada pose ou ação, incluindo aparência, roupas, cores, postura e expressão quando informadas ou necessárias. Diferencie a criação autoral de eventual conteúdo doutrinário e indique o que requer conferência humana. Crie cards visuais diagramados com a mesma personagem nas poses, preservando suas características. Use fundo neutro, sem texto na imagem, sem imitar pessoas reais e sem associar aparência a valor moral. Ao final, gere um PDF e uma imagem PNG em alta resolução e apresente links separados: “Baixar cards em PDF” e “Baixar cards em PNG”. Os links devem apontar para arquivos realmente criados. Se não conseguir gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com os cards diagramados, pronto para salvar, abrir no navegador e imprimir. Escreva em português do Brasil.`;
  };
  personagemForm.addEventListener('input', atualizarPersonagem);
  personagemForm.addEventListener('change', atualizarPersonagem);
  personagemForm.addEventListener('submit', evento => evento.preventDefault());
  window.addEventListener('pageshow', atualizarPersonagem);
  atualizarPersonagem();
}


// Personalização local do cenário para uma história.
const cenarioForm = document.getElementById('cenario-form');
const cenarioPrompt = document.getElementById('m6-cenario');
if (cenarioForm && cenarioPrompt) {
  const camposCenario = [['local','Local'],['tema','Tema da história'],['publico','Público'],['faixa','Faixa etária'],['estilo','Estilo visual'],['formato','Formato ou proporção'],['luz','Iluminação'],['composicao','Enquadramento e espaço para personagens'],['detalhes','Outros detalhes']];
  const faixasCenario = JSON.parse(document.getElementById('cenario-faixas').textContent);
  let publicoCenarioAnterior = '';
  const atualizarCenario = () => {
    const publico = document.getElementById('cenario-publico').value;
    const faixa = document.getElementById('cenario-faixa');
    if (publico !== publicoCenarioAnterior) {
      const opcoes = faixasCenario[publico] || [];
      faixa.replaceChildren(...(opcoes.length ? opcoes : ['Não se aplica']).map(texto => {
        const opcao = document.createElement('option');
        opcao.value = opcoes.length ? texto : '';
        opcao.textContent = texto;
        return opcao;
      }));
      faixa.disabled = !opcoes.length;
      publicoCenarioAnterior = publico;
    }
    const dados = camposCenario.map(([nome,rotulo]) => [rotulo,document.getElementById(`cenario-${nome}`).value.trim()]).filter(([,valor]) => valor).map(([rotulo,valor]) => `${rotulo}: ${valor}`);
    const elementos = Array.from(cenarioForm.querySelectorAll('[name="elementos"]')).filter(campo => campo.checked).map(campo => campo.value);
    if (elementos.length) dados.push(`Elementos do cenário: ${elementos.join(', ')}`);
    cenarioPrompt.textContent = `Crie um cenário para uma história de evangelização. ${dados.join('; ')}${dados.length ? '. ' : ''}Apresente também na conversa uma descrição textual do cenário, seus elementos, composição e iluminação. Gere a imagem sem pessoas, textos, marcas ou logotipos; mantenha uma composição acessível, coerente e adequada ao público. Ao final, pergunte se desejo gerar um PDF pronto para impressão, imagens PNG em alta resolução ou ambos e aguarde minha resposta. Apresente as opções: 1. PDF pronto para impressão; 2. Imagens PNG em alta resolução; 3. Ambos — PDF e PNG. Se a interface permitir, utilize opções de seleção única e um botão “Aprovar e gerar materiais”. Caso contrário, apresente as opções numeradas e peça que eu responda 1, 2 ou 3. Não simule controles clicáveis que não funcionem. Somente depois, gere os formatos escolhidos. Inclua todas as páginas necessárias; para PNG, entregue uma imagem por página e identifique a sequência. Use texto legível e bom contraste. Apresente links separados e identificados apenas para arquivos realmente criados. Se não puder gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com o material diagramado, pronto para salvar, abrir no navegador e imprimir. Não afirme que uma descrição ou um roteiro é um arquivo de mídia pronto. Escreva em português do Brasil.`;
  };
  cenarioForm.addEventListener('input', atualizarCenario);
  cenarioForm.addEventListener('change', atualizarCenario);
  cenarioForm.addEventListener('submit', evento => evento.preventDefault());
  atualizarCenario();
}


// Personalização local da história em quadrinhos.
const quadrinhosForm = document.getElementById('quadrinhos-form');
const quadrinhosPrompt = document.getElementById('m6-quadrinhos');
if (quadrinhosForm && quadrinhosPrompt) {
  const faixasQuadrinhos = JSON.parse(document.getElementById('quadrinhos-faixas').textContent);
  const camposQuadrinhos = [['tema','tema'],['situacao','situação ou conflito'],['publico','público'],['faixa','faixa etária'],['quantidade','quantidade de quadrinhos'],['por-pagina','quadrinhos por página ou imagem'],['estilo','estilo visual'],['personagens','personagens'],['cenario','cenário'],['iluminacao','iluminação'],['detalhes','outros detalhes']];
  let publicoQuadrinhosAnterior = '';
  const atualizarQuadrinhos = () => {
    const publico = document.getElementById('quadrinhos-publico').value;
    const faixa = document.getElementById('quadrinhos-faixa');
    if (publico !== publicoQuadrinhosAnterior) {
      const anterior = faixa.value, opcoes = faixasQuadrinhos[publico] || [];
      faixa.replaceChildren(...(opcoes.length ? opcoes : ['Não se aplica']).map(texto => {
        const opcao = document.createElement('option'); opcao.value = opcoes.length ? texto : ''; opcao.textContent = texto; return opcao;
      }));
      if (!publicoQuadrinhosAnterior && opcoes.includes(anterior)) faixa.value = anterior;
      faixa.disabled = !opcoes.length; publicoQuadrinhosAnterior = publico;
    }
    const dados = camposQuadrinhos.map(([nome,rotulo]) => [rotulo,document.getElementById(`quadrinhos-${nome}`).value.trim()]).filter(([,valor]) => valor).map(([rotulo,valor]) => `${rotulo}: ${valor}`);
    const elementos = Array.from(quadrinhosForm.querySelectorAll('[name="elementos-quadrinhos"]')).filter(campo => campo.checked).map(campo => campo.value);
    if (elementos.length) dados.push(`elementos do cenário: ${elementos.join(', ')}`);
    quadrinhosPrompt.textContent = `Dados para a história: ${dados.join('; ')}.\n\nCrie uma história em quadrinhos com a quantidade total de quadros informada. Organize até a quantidade indicada de quadrinhos por página ou imagem, mantendo a ordem de leitura; a última pode conter menos quadros. Primeiro, apresente uma prévia textual de todos os balões de fala da história, na ordem dos quadros, informando para cada um o número do quadro e do balão, a ação, o personagem e a fala curta sugerida. Identifique essa visão geral como rascunho ainda não aprovado. Depois da prévia completa, inicie a aprovação individual pelo primeiro balão: reapresente apenas esse balão, pergunte se o usuário aprova a fala ou deseja alterá-la e aguarde sua resposta. Continue com um balão por vez, na ordem apresentada, sempre aguardando a aprovação individual antes de avançar. A apresentação da prévia não equivale à aprovação das falas. Se solicitar uma alteração, modifique somente esse balão, reapresente a fala alterada e aguarde sua aprovação individual antes de passar ao próximo. Preserve as falas já aprovadas, exceto se o usuário pedir para revisitá-las. Depois que cada balão tiver sido aprovado individualmente, apresente o roteiro completo com número, ação, enquadramento, personagens e falas aprovadas para cada quadro; peça uma confirmação final explícita, por exemplo, “Aprovo todas as falas”. Não gere o texto final, imagens ou arquivos antes dessa confirmação. Após a confirmação, apresente o texto final e produza a história visual usando exatamente as falas aprovadas e preservando as características dos personagens fictícios; use falas legíveis e, caso o texto na imagem saia incorreto, forneça os textos aprovados separadamente para inserção no editor. Não imponha uma moral pronta, não imite pessoas reais e não invente citações ou referências.\n\nApresente também na conversa uma descrição textual do cenário, seus elementos, composição e iluminação. Gere separadamente a imagem do cenário sem pessoas, textos, marcas ou logotipos; mantenha uma composição acessível, coerente e adequada ao público. Ao concluir a apresentação do conteúdo, solicite minha aprovação e apresente uma seção “Escolha o formato dos materiais”, informando a quantidade real de páginas prevista. Apresente três opções de seleção única: 1. PDF pronto para impressão — documento completo com todas as páginas identificadas; 2. PNG em alta resolução — uma imagem por página, numerada e identificada; 3. Ambos — PDF e PNG — conjunto completo nos dois formatos. Se a interface permitir controles funcionais, utilize opções de seleção única e um botão “Aprovar e gerar materiais”. Caso contrário, apresente as opções numeradas e peça que eu responda 1, 2 ou 3. Não simule controles clicáveis que não funcionem. Encerre essa etapa com: “Aguardarei sua aprovação e escolha antes de gerar os arquivos definitivos.” Aguarde minha resposta; somente após minha aprovação e escolha, prossiga com a geração. Somente depois, gere os formatos escolhidos. Inclua todas as páginas necessárias; para PNG, entregue uma imagem por página e identifique a sequência. Use texto legível e bom contraste. Apresente links separados e identificados apenas para arquivos realmente criados. Se não puder gerar algum arquivo ou disponibilizar o download, informe a limitação sem inventar links e forneça um HTML completo com o material diagramado, pronto para salvar, abrir no navegador e imprimir. Não afirme que uma descrição ou um roteiro é um arquivo de mídia pronto. Escreva em português do Brasil.`;
  };
  quadrinhosForm.addEventListener('input', atualizarQuadrinhos);
  quadrinhosForm.addEventListener('change', atualizarQuadrinhos);
  quadrinhosForm.addEventListener('submit', evento => evento.preventDefault());
  atualizarQuadrinhos();
}


// Formulário local de Criação de Storyboard; escolhas somente em memória.
$$('[data-storyboard-form]').forEach(form=>{
 const promptId=form.dataset.storyboardPrompt;
 const prompt=document.getElementById(promptId);
 if(!prompt)return;
 const prefix=form.dataset.storyboardPrefix;
 const campo=nome=>form.querySelector(`[name="${nome}"]`);
 const texto=nome=>campo(nome)?.value.trim()||'';
 const faixa=form.querySelector('[name="faixa"]');
 const publico=campo('publico');
 const participantes=campo('participantes');
 const quantidadePersonagens=campo('quantidade-personagens');
 const quantidadeCenas=campo('quantidade-cenas');
 const tempoTotal=campo('tempo-total');
 const aviso=document.getElementById(promptId+'-aviso');
 const copiarBotao=document.querySelector(`[data-copy="${promptId}"]`);
 const faixas=JSON.parse(document.getElementById(promptId+'-faixas').textContent);
 const instrucoes=JSON.parse(document.getElementById(promptId+'-instrucoes').textContent);
 const cenario=campo('cenario');
 const estilo=campo('estilo');
 const grupoCenarioPersonalizado=document.getElementById(promptId+'-cenario-personalizado-grupo');
 const grupoEstiloPersonalizado=document.getElementById(promptId+'-estilo-personalizado-grupo');
 const elementosCenario=campo('elementos-cenario');
 const tecnica=campo('tecnica');
 const paletaEstilo=campo('paleta-estilo');
 const grupoElementosPersonalizado=document.getElementById(promptId+'-elementos-cenario-personalizado-grupo');
 const grupoTecnicaPersonalizada=document.getElementById(promptId+'-tecnica-personalizado-grupo');
 const grupoPaletaPersonalizada=document.getElementById(promptId+'-paleta-estilo-personalizado-grupo');
 let publicoAnterior=publico.value;
 let cenasAnterior=Number(quantidadeCenas.value);
 let tempoAnterior=Number(tempoTotal.value);
 const valor=(elemento)=>elemento?.value.trim()||'';
 const porId=sufixo=>document.getElementById(promptId+'-'+sufixo);
 const atualizarFaixa=()=>{
  if(publico.value===publicoAnterior)return;
  const anterior=faixa.value, opcoes=faixas[publico.value]||[];
  faixa.replaceChildren(...(opcoes.length?opcoes:['Não se aplica — público adulto']).map(opcaoTexto=>{
   const opcao=document.createElement('option');opcao.value=opcoes.length?opcaoTexto:'';opcao.textContent=opcaoTexto;return opcao;
  }));
  if(opcoes.includes(anterior))faixa.value=anterior;
  faixa.disabled=!opcoes.length;publicoAnterior=publico.value;
 };
 const linhasPersonagens=()=>Array.from(form.querySelectorAll('[data-storyboard-personagem]'));
 const linhasCenas=()=>Array.from(form.querySelectorAll('[data-storyboard-cena]'));
 const mostrarLinhas=()=>{
  const quantidade=Math.max(1,Math.min(5,Number(quantidadePersonagens?.value)||1));
  linhasPersonagens().forEach((linha,indice)=>{linha.hidden=indice>=quantidade;});
  const cenas=Math.max(4,Math.min(20,Number(quantidadeCenas.value)||4));
  linhasCenas().forEach((linha,indice)=>{linha.hidden=indice>=cenas;});
 };
 const distribuirTempos=()=>{
  const linhas=linhasCenas().filter(linha=>!linha.hidden);
  const total=Math.round((Number(tempoTotal.value)||15)*10);
  const base=Math.floor(total/linhas.length), resto=total%linhas.length;
  linhas.forEach((linha,indice)=>{
   const duracao=linha.querySelector('[data-storyboard-cena-duracao]');
   if(duracao)duracao.value=((base+(indice<resto?1:0))/10).toFixed(1).replace('.0','');
  });
 };
 const atualizarCamposPersonalizados=()=>{
  if(grupoCenarioPersonalizado)grupoCenarioPersonalizado.hidden=cenario.value!=='Personalizado';
  if(grupoEstiloPersonalizado)grupoEstiloPersonalizado.hidden=estilo.value!=='Outro (personalizado)'&&estilo.value!=='Personalizado';
  if(grupoElementosPersonalizado)grupoElementosPersonalizado.hidden=elementosCenario?.value!=='Outro (personalizado)';
  if(grupoTecnicaPersonalizada)grupoTecnicaPersonalizada.hidden=tecnica?.value!=='Outro (personalizado)';
  if(grupoPaletaPersonalizada)grupoPaletaPersonalizada.hidden=paletaEstilo?.value!=='Outro (personalizado)';
 };
 const personagens=()=>linhasPersonagens().filter(linha=>!linha.hidden).map((linha,indice)=>({
  nome:valor(linha.querySelector('[data-storyboard-personagem-nome]'))||`Personagem ${indice+1}`,
  caracteristicas:valor(linha.querySelector('[data-storyboard-personagem-caracteristicas]'))||'características a definir'
 }));
 const cenas=()=>linhasCenas().filter(linha=>!linha.hidden).map((linha,indice)=>{
  const ler=seletor=>valor(linha.querySelector(seletor))||'a definir';
  return {numero:indice+1,duracao:Number(linha.querySelector('[data-storyboard-cena-duracao]')?.value)||0,quadro:ler('[data-storyboard-cena-quadro]'),acao:ler('[data-storyboard-cena-acao]'),personagens:ler('[data-storyboard-cena-personagens]'),enquadramento:ler('[data-storyboard-cena-enquadramento]'),fala:ler('[data-storyboard-cena-fala]'),som:ler('[data-storyboard-cena-som]'),transicao:ler('[data-storyboard-cena-transicao]')};
 });
 const atualizar=()=>{
  atualizarFaixa();
  const quantidadeAtual=Math.max(4,Math.min(20,Number(quantidadeCenas.value)||4));
  const tempoAtual=Math.max(5,Math.min(120,Number(tempoTotal.value)||15));
  if(quantidadeAtual!==cenasAnterior||tempoAtual!==tempoAnterior){mostrarLinhas();distribuirTempos();cenasAnterior=quantidadeAtual;tempoAnterior=tempoAtual;}
  mostrarLinhas();atualizarCamposPersonalizados();
  const errors=[];
  const participantesNumero=Number(participantes.value),personagensNumero=Number(quantidadePersonagens?.value),quantidadeNumero=Number(quantidadeCenas.value),tempoNumero=Number(tempoTotal.value);
  const tema=texto('tema'),objetivo=texto('objetivo');
  if(!tema)errors.push('informe o tema');
  if(!objetivo)errors.push('informe o objetivo pedagógico');
  if(publico.value==='Pais'?false:!faixa.value)errors.push('selecione a faixa etária');
  if(!Number.isInteger(participantesNumero)||participantesNumero<1||participantesNumero>20)errors.push('a quantidade de participantes deve estar entre 1 e 20');
  if(!Number.isInteger(personagensNumero)||personagensNumero<1||personagensNumero>5)errors.push('a quantidade de personagens deve estar entre 1 e 5');
  if(!Number.isInteger(quantidadeNumero)||quantidadeNumero<4||quantidadeNumero>20)errors.push('a quantidade de cenas deve estar entre 4 e 20');
  if(!Number.isInteger(tempoNumero)||tempoNumero<5||tempoNumero>120)errors.push('o tempo total deve estar entre 5 e 120 segundos');
  if(!personagens().every(personagem=>personagem.nome&&personagem.caracteristicas))errors.push('preencha nome e características de cada personagem');
  if(cenario.value==='Personalizado'&&!valor(porId('cenario-personalizado')))errors.push('descreva o cenário personalizado');
  if((estilo.value==='Personalizado'||estilo.value==='Outro (personalizado)')&&!valor(porId('estilo-personalizado')))errors.push('descreva o estilo personalizado');
  if(elementosCenario?.value==='Outro (personalizado)'&&!valor(porId('elementos-cenario-personalizado')))errors.push('descreva os elementos recorrentes e posições');
  if(tecnica?.value==='Outro (personalizado)'&&!valor(porId('tecnica-personalizado')))errors.push('descreva a técnica, o traço, a textura e o acabamento');
  if(paletaEstilo?.value==='Outro (personalizado)'&&!valor(porId('paleta-estilo-personalizado')))errors.push('descreva a paleta detalhada');
  const listaCenas=cenas(), soma=listaCenas.reduce((total,cena)=>total+cena.duracao,0);
  if(Math.abs(soma-tempoAtual)>0.05)errors.push(`as durações das cenas somam ${soma.toFixed(1)} s, mas o total é ${tempoAtual} s`);
  const acesso=Array.from(form.querySelectorAll('[data-storyboard-acesso]:checked')).map(item=>item.dataset.storyboardAcesso);
  const publicoTexto=publico.value==='Pais'?'Pais — público adulto':`${publico.value}, faixa etária ${faixa.value}`;
  const cenarioTexto=cenario.value==='Personalizado'?valor(porId('cenario-personalizado')):cenario.value;
  const estiloTexto=(estilo.value==='Personalizado'||estilo.value==='Outro (personalizado)')?valor(porId('estilo-personalizado')):estilo.value;
  const elementosTexto=elementosCenario?.value==='Outro (personalizado)'?valor(porId('elementos-cenario-personalizado')):texto('elementos-cenario');
  const tecnicaTexto=tecnica?.value==='Outro (personalizado)'?valor(porId('tecnica-personalizado')):texto('tecnica');
  const paletaDetalhadaTexto=paletaEstilo?.value==='Outro (personalizado)'?valor(porId('paleta-estilo-personalizado')):texto('paleta-estilo');
  const fichaPersonagens=personagens().map(personagem=>`${personagem.nome}: ${personagem.caracteristicas}`).join('; ');
  const cenasTexto=listaCenas.map(cena=>`${cena.numero}. ${cena.duracao} s — quadro: ${cena.quadro}; ação: ${cena.acao}; personagens: ${cena.personagens}; enquadramento: ${cena.enquadramento}; fala: ${cena.fala}; som: ${cena.som}; transição: ${cena.transicao}.`).join('\n');
  prompt.textContent=[
   'Escreva em português do Brasil. Contexto: encontro de Evangelização Espírita.',
   `Público: ${publicoTexto}. Participantes: ${Number(participantes.value)||12}. Tema: ${tema}. Objetivo: ${objetivo}.`,
   `Elabore um storyboard de ${tempoAtual} segundos em ${listaCenas.length} cenas, no formato ${texto('formato')||'Horizontal 16:9'}.`,
   `Ficha de personagens: ${fichaPersonagens}.`,
   `Cenário e continuidade: local ${cenarioTexto}; iluminação ${texto('iluminacao')}; paleta ${texto('paleta')}; perspectiva ${texto('perspectiva')}; elementos recorrentes e posições: ${elementosTexto||'a definir'}; outros detalhes: ${texto('detalhes-cenario')||'nenhum'}.`,
   `Estilo visual único: ${estiloTexto}; ${tecnicaTexto||'técnica, traço, textura e acabamento a definir'}; paleta detalhada: ${paletaDetalhadaTexto||'a definir'}. Evitar: ${texto('evitar')||'nada informado'}.`,
   `Detalhes das cenas:\n${cenasTexto}`,
   `Acessibilidade solicitada: ${acesso.length?acesso.join(', '):'revisão acessível geral'}.`,
   porId('continuidade')?.checked?'Preserve fisionomia, roupas, proporções, cenário, objetos, cores e o mesmo estilo em todas as cenas.':'Confira a continuidade visual manualmente em todas as cenas.',
   `Resumo da história: ${texto('resumo')||'a definir'}.`,
   instrucoes
  ].join('\n\n');
  if(copiarBotao)copiarBotao.disabled=errors.length>0;
  if(aviso)aviso.textContent=errors.length?'Revise: '+errors.join('; '):'Prompt atualizado. Revise o storyboard antes de copiar e enviar à ferramenta escolhida.';
 };
 const distribuir=form.querySelector('[data-storyboard-distribuir]');
 distribuir?.addEventListener('click',()=>{mostrarLinhas();distribuirTempos();atualizar();});
 form.addEventListener('input',atualizar);form.addEventListener('change',atualizar);form.addEventListener('submit',evento=>evento.preventDefault());
 atualizar();
});


// Personalização local do infográfico com fontes.
const infoForm = document.getElementById('info-form');
const infoPrompt = document.getElementById('m6-infografico');
if (infoForm && infoPrompt) {
  const infoFaixas = JSON.parse(document.getElementById('info-faixas').textContent);
  const infoInstrucoes = JSON.parse(document.getElementById('info-instrucoes').textContent);
  const infoCampos = [['publico','Público'],['faixa','faixa etária'],['tema','tema'],['subtema','subtema'],['objetivo','objetivo'],['tipo','tipo'],['quantidade','quantidade de informações'],['formato','formato'],['estilo','estilo visual'],['personagens','personagens'],['cenario','cenário'],['iluminacao','iluminação'],['fontes','referências a consultar'],['detalhes','outros detalhes']];
  const camposComOutra = new Set(['tema','tipo','formato','estilo','personagens','cenario','iluminacao']);
  let publicoInfoAnterior = '';
  const atualizarInfo = () => {
    const publico = document.getElementById('info-publico').value;
    const faixa = document.getElementById('info-faixa');
    if (publico !== publicoInfoAnterior) {
      const anterior = faixa.value, opcoes = infoFaixas[publico] || [];
      faixa.replaceChildren(...(opcoes.length ? opcoes : ['Não se aplica']).map(texto => {
        const opcao = document.createElement('option'); opcao.value = opcoes.length ? texto : ''; opcao.textContent = texto; return opcao;
      }));
      if (!publicoInfoAnterior && opcoes.includes(anterior)) faixa.value = anterior;
      faixa.disabled = !opcoes.length; publicoInfoAnterior = publico;
    }
    const dados = [];
    for (const [nome,rotulo] of infoCampos) {
      const campo = document.getElementById(`info-${nome}`);
      let valor = campo.value.trim();
      if (camposComOutra.has(nome)) {
        const personalizado = valor === 'outra';
        document.getElementById(`info-${nome}-outra-campo`).hidden = !personalizado;
        if (personalizado) valor = document.getElementById(`info-${nome}-outra`).value.trim();
      }
      if (valor) dados.push(`${rotulo}: ${valor}`);
    }
    const elementos = Array.from(infoForm.querySelectorAll('[name="info-elementos"]')).filter(campo => campo.checked).map(campo => campo.value);
    if (elementos.length) dados.push(`elementos do cenário: ${elementos.join(', ')}`);
    infoPrompt.textContent = `Crie um infográfico para a Evangelização Espírita. ${dados.join('; ')}.\n\n${infoInstrucoes}`;
  };
  infoForm.addEventListener('input', atualizarInfo);
  infoForm.addEventListener('change', atualizarInfo);
  infoForm.addEventListener('submit', evento => evento.preventDefault());
  atualizarInfo();
}


// Personalização local da apresentação em slides.
const apresForm = document.getElementById('apres-form');
const apresPrompt = document.getElementById('m6-apresentacao');
if (apresForm && apresPrompt) {
  const faixasApres = JSON.parse(document.getElementById('apres-faixas').textContent);
  const instrucoesApres = JSON.parse(document.getElementById('apres-instrucoes').textContent);
  const camposApres = [['publico','público'],['faixa','faixa etária'],['tema','tema'],['subtema','subtema'],['objetivo','objetivo de aprendizagem'],['quantidade','quantidade de slides'],['estilo','estilo visual'],['fundo','fundo temático'],['fontes','referências a consultar'],['detalhes','outros detalhes']];
  let publicoApresAnterior = '';
  const atualizarApres = () => {
    const publico = document.getElementById('apres-publico').value;
    const faixa = document.getElementById('apres-faixa');
    if (publico !== publicoApresAnterior) {
      const anterior = faixa.value, opcoes = faixasApres[publico] || [];
      faixa.replaceChildren(...(opcoes.length ? opcoes : ['Não se aplica']).map(texto => {
        const opcao = document.createElement('option'); opcao.value = opcoes.length ? texto : ''; opcao.textContent = texto; return opcao;
      }));
      if (!publicoApresAnterior && opcoes.includes(anterior)) faixa.value = anterior;
      faixa.disabled = !opcoes.length; publicoApresAnterior = publico;
    }
    const dados = camposApres.map(([nome,rotulo]) => [rotulo,document.getElementById(`apres-${nome}`).value.trim()]).filter(([,valor]) => valor).map(([rotulo,valor]) => `${rotulo}: ${valor}`);
    const referencia = document.getElementById('apres-referencia').checked ? 'O usuário deseja anexar um arquivo de referência. Verifique se ele está anexado e acessível; se não estiver, peça que seja anexado e aguarde antes de elaborar a apresentação. Consulte e utilize seu conteúdo como base, respeitando o tema e o limite máximo de slides. Se não conseguir lê-lo, informe a limitação e solicite um arquivo legível.\n\n' : '';
    apresPrompt.textContent = `Dados para a apresentação: ${dados.join('; ')}.\n\n${referencia}${instrucoesApres}`;
  };
  apresForm.addEventListener('input', atualizarApres);
  apresForm.addEventListener('change', atualizarApres);
  apresForm.addEventListener('submit', evento => evento.preventDefault());
  atualizarApres();
}

// Modal de dicas por etapas para a produção da história narrada.
$$('[data-open-modal]').forEach(botao=>{
 const dialog=document.getElementById(botao.dataset.openModal);
 if(!dialog)return;
 let origem=null;
 const restaurarFoco=()=>origem?.focus({preventScroll:true});
 const fechar=()=>{
  if(dialog.open&&typeof dialog.close==='function')dialog.close();
  else{dialog.removeAttribute('open');dialog.classList.remove('modal-fallback');restaurarFoco();}
 };
 const abrir=()=>{
  origem=botao;
  if(typeof dialog.showModal==='function'){
   if(!dialog.open)dialog.showModal();
  }else{dialog.setAttribute('open','');dialog.classList.add('modal-fallback');}
  dialog.querySelector('[data-close-modal],a.plataforma-link')?.focus({preventScroll:true});
 };
 botao.addEventListener('click',abrir);
 dialog.querySelectorAll('[data-close-modal]').forEach(fecharBotao=>fecharBotao.addEventListener('click',fechar));
 dialog.addEventListener('click',evento=>{if(evento.target===dialog)fechar();});
 dialog.addEventListener('cancel',evento=>{evento.preventDefault();fechar();});
 dialog.addEventListener('keydown',evento=>{if(evento.key==='Escape'&&dialog.classList.contains('modal-fallback')){evento.preventDefault();fechar();}});
 dialog.addEventListener('close',restaurarFoco);
});
