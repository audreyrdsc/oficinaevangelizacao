// Testes de unidade sobre DOM simulado. Não representam execução em Chrome.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'..'),fixtures=JSON.parse(fs.readFileSync(path.join(root,'validacao/dom-fixtures.json'),'utf8'));
class Node {
 constructor(raw,doc){this.tagName=raw.tag.toUpperCase();this.attrs={...raw.attrs};this.doc=doc;this.children=[];this.parentElement=null;this.handlers={};this.dataset={};for(const [k,v]of Object.entries(this.attrs))if(k.startsWith('data-'))this.dataset[k.slice(5).replace(/-([a-z])/g,(_,c)=>c.toUpperCase())]=v;this._text=null;this.hidden='hidden'in this.attrs;this.checked='checked'in this.attrs;this.open='open'in this.attrs;this.disabled=false;this.style={};this.classList={contains:c=>(this.attrs.class||'').split(/\s+/).includes(c),toggle:c=>{let a=(this.attrs.class||'').split(/\s+/).filter(Boolean);const v=!a.includes(c);a=v?[...a,c]:a.filter(x=>x!==c);this.attrs.class=a.join(' ');return v;}};for(const x of raw.children||[]){if(typeof x==='string')this.children.push(x);else{const n=new Node(x,doc);n.parentElement=this;this.children.push(n);}}this._value=this.attrs.value??(this.tagName==='SELECT'?(this.querySelector('option')?.value||''):'');}
 get textContent(){return this._text??this.children.map(c=>typeof c==='string'?c:c.textContent).join('');}set textContent(t){this._text=String(t);}
 get innerText(){return this.textContent;}get value(){return this._value;}set value(v){this._value=v;}get type(){return this.attrs.type||'';}get id(){return this.attrs.id||'';}get name(){return this.attrs.name||'';}
 get href(){return this.attrs.href||'';}set href(v){this.attrs.href=String(v);}getAttribute(k){return this.attrs[k]??null;}click(){(this.doc.clicks??=[]).push({href:this.href,download:this.getAttribute('download'),pdf:this.dataset.copyPdf});}
 get descendants(){return this.children.filter(c=>typeof c!=='string').flatMap(c=>[c,...c.descendants]);}
 matches(sel){if(sel.includes(','))return sel.split(',').some(s=>this.matches(s.trim()));const checked=sel.includes(':checked');sel=sel.replace(':checked','');if(checked&&!this.checked)return false;const id=/^#([\w-]+)$/.exec(sel);if(id)return this.id===id[1];const cl=/^\.([\w-]+)$/.exec(sel);if(cl)return this.classList.contains(cl[1]);const attr=/^\[([\w-]+)(?:="([^"]*)")?\]$/.exec(sel);if(attr)return attr[1]in this.attrs&&(attr[2]===undefined||this.attrs[attr[1]]===attr[2]);return this.tagName===sel.toUpperCase();}
 querySelectorAll(s){return this.descendants.filter(n=>n.matches(s));}querySelector(s){return this.querySelectorAll(s)[0]||null;}closest(s){return this.matches(s)?this:this.parentElement?.closest(s)||null;}
 setAttribute(k,v){this.attrs[k]=String(v);}removeAttribute(k){delete this.attrs[k];}addEventListener(k,fn){(this.handlers[k]??=[]).push(fn);}emit(k,e={}){for(const f of this.handlers[k]||[])f({target:this,currentTarget:this,preventDefault(){},...e});}
 focus(){this.doc.activeElement=this;}scrollIntoView(){this.doc.scrolls++;}select(){this.doc.selected=this.value;}append(n){n.parentElement=this;this.children.push(n);}replaceChildren(...nodes){this.children=[];for(const n of nodes)this.append(n);if(this.tagName==='SELECT')this.value=nodes[0]?.value||'';}remove(){if(this.parentElement)this.parentElement.children=this.parentElement.children.filter(n=>n!==this);}
 checkValidity(){if('required'in this.attrs&&!String(this.value).trim())return false;if(this.attrs.type==='number'){const n=Number(this.value);return Number.isFinite(n)&&n>=Number(this.attrs.min)&&n<=Number(this.attrs.max);}return true;}
}
function criarRelogio(){
 let agora=0,id=0;const tarefas=new Map();
 return {agendar(fn,ms=0){tarefas.set(++id,{fn,quando:agora+ms});return id;},cancelar(id){tarefas.delete(id);},avancar(ms){const fim=agora+ms;for(;;){const proxima=[...tarefas].filter(([,t])=>t.quando<=fim).sort((a,b)=>a[1].quando-b[1].quando)[0];if(!proxima)break;agora=proxima[1].quando;tarefas.delete(proxima[0]);proxima[1].fn();}agora=fim;}};
}
function setup(file,{storage={},denied=false,hash=''}={}){
 const doc={scrolls:0,selected:null},documentHandlers={};const tree=new Node(fixtures[file],doc);Object.assign(doc,{querySelector:s=>tree.querySelector(s),querySelectorAll:s=>tree.querySelectorAll(s),getElementById:id=>tree.descendants.find(n=>n.id===id)||null,createElement:t=>new Node({tag:t,attrs:{},children:[]},doc),createRange:()=>({selectNodeContents(n){doc.range=n.textContent;}}),execCommand:()=>true,addEventListener:(k,fn)=>{(documentHandlers[k]??=[]).push(fn);}});doc.body=tree.querySelector('body');doc.activeElement=doc.body;doc.documentElement=tree.querySelector('html')||tree;doc.documentElement.clientWidth=360;
 // Valores iniciais nativos: textarea usa seu texto; select respeita option selected.
 for(const n of tree.descendants){if(n.tagName==='TEXTAREA')n.value=n.textContent;else if(n.tagName==='SELECT')n.value=n.querySelector('[selected]')?.value||n.value;}
 const handlers={},clips=[],selection={removeAllRanges(){},addRange(){}},relogio=criarRelogio();
 class FormDataSimulado { constructor(form){this.campos=form.descendants.filter(n=>n.name&&!n.disabled&&(['SELECT','TEXTAREA'].includes(n.tagName)||n.tagName==='INPUT')&&(!['radio','checkbox'].includes(n.attrs.type)||n.checked));} getAll(nome){return this.campos.filter(n=>n.name===nome).map(n=>n.value);} get(nome){return this.getAll(nome)[0]??null;} }
 const ctx={FormData:FormDataSimulado,document:doc,navigator:{clipboard:{async writeText(t){clips.push(t);}}},location:{hash},requestAnimationFrame:fn=>fn(),setTimeout:relogio.agendar,clearTimeout:relogio.cancelar,innerHeight:640,localStorage:{getItem(k){if(denied)throw Error('negado');return storage[k]??null;},setItem(k,v){if(denied)throw Error('negado');storage[k]=v;}},console,confirm:()=>true,getSelection:()=>selection,addEventListener:(k,fn)=>{(handlers[k]??=[]).push(fn);},print(){}};
 ctx.window=ctx;vm.createContext(ctx);vm.runInContext(fs.readFileSync(path.join(root,'assets/js/interatividade.js'),'utf8'),ctx);
 return {ctx,doc,clips,storage,avancar:relogio.avancar,event:(k,e={})=>(handlers[k]||[]).forEach(f=>f(e)),documentEvent:(k,e)=>(documentHandlers[k]||[]).forEach(f=>f(e)),get:id=>doc.getElementById(id)};
}
const resultados=[];async function test(nome,fn){try{await fn();resultados.push({nome,resultado:'passou'});}catch(e){resultados.push({nome,resultado:'falhou',erro:e.message});}}
(async()=>{
 await test('Planejamento restaurado: modalidade, faixa, data, facilitadores e cópia',async()=>{
  const t=setup('oficina.html');
  t.get('f-publico').value='Juventude';t.get('planejamento').emit('change');
  const faixa=t.get('f-faixa').value;assert(faixa);
  t.get('f-data').value='2027-05-20';t.get('f-facilitadores').value='Ana e Lucas';t.get('planejamento').emit('input');
  assert.equal(t.get('planejamento').querySelector('button'),null);
  assert.match(t.get('personalizado').textContent,/Não há arquivo de referência anexado/);
  t.get('plano-ref-sim').checked=true;t.get('plano-ref-nao').checked=false;t.get('planejamento').emit('change');
  assert.match(t.get('personalizado').textContent,/deseja anexar um arquivo de referência/);
  assert.match(t.get('personalizado').textContent,/É obrigatório que o arquivo esteja anexado e acessível/);
  assert.match(t.get('personalizado').textContent,/solicite o anexo e aguarde antes de elaborar/);
  assert.match(t.get('personalizado').textContent,/use seu conteúdo pertinente como base/);
  assert.match(t.get('personalizado').textContent,/Baixar cenário em PDF/);
  assert.match(t.get('personalizado').textContent,/Baixar cenário em PNG/);
  assert.match(t.get('personalizado').textContent,/HTML completo com o cenário diagramado/);
  t.get('plano-ref-sim').checked=false;t.get('plano-ref-nao').checked=true;t.get('planejamento').emit('change');
  assert.match(t.get('personalizado').textContent,/Não há arquivo de referência anexado/);
  const texto=t.get('personalizado').textContent;
  for(const esperado of ['EVANGELIZAÇÃO JUVENIL','Juventude','20/05/2027','Ana e Lucas',faixa])assert(texto.includes(esperado),esperado);
  assert(!/\{(?:modalidade|publico|data|facilitadores)\}/.test(texto));
  await t.ctx.copiar('personalizado');assert.equal(t.clips[0],texto);
  t.get('f-tema').value='';t.ctx.montar();assert.equal(t.doc.querySelector('[data-copy="personalizado"]').disabled,true);
  t.get('f-tema').value='Caridade';t.get('f-publico').value='Pais';t.get('f-data').value='';t.get('f-facilitadores').value='';t.ctx.montar();
  assert.match(t.get('personalizado').textContent,/EVANGELIZAÇÃO DOS PAIS/);assert.match(t.get('personalizado').textContent,/A definir/);
 });
 await test('Inicialização das páginas do projeto',()=>{for(const f of Object.keys(fixtures))setup(f);});
 await test('Logotipos: dica no foco, Escape e limites geométricos em telas estreitas',()=>{
  for(const largura of [320,360,768,1440]){
   const t=setup('guia-pratico.html'),a=t.doc.querySelector('[data-dica]'),d=t.get('dica-plataforma'),w=Math.min(280,largura-24),h=84;
   t.doc.documentElement.clientWidth=largura;t.ctx.innerHeight=640;
   d.getBoundingClientRect=()=>({width:w,height:h});
   for(const esquerda of [12,largura-104]){
    a.getBoundingClientRect=()=>({left:esquerda,width:92,top:540,bottom:624});a.focus();a.emit('focus');
    assert.equal(d.hidden,false);assert.equal(d.textContent,a.dataset.dica);assert.equal(a.attrs['aria-describedby'],'dica-plataforma');
    assert(parseFloat(d.style.left)>=12&&parseFloat(d.style.left)+w<=largura-12);
    assert(parseFloat(d.style.top)>=12&&parseFloat(d.style.top)+h<=628);
    t.documentEvent('keydown',{key:'Escape',target:a});assert.equal(d.hidden,true);assert.equal(a.attrs['aria-describedby'],undefined);
   }
   a.emit('mouseenter');assert.equal(d.hidden,false);t.event('scroll');assert.equal(d.hidden,true);
  }
 });
 await test('Oficina: acesso direto, intervalo, anterior/próxima e hashchange',()=>{const t=setup('oficina.html',{hash:'#modulo-4'});assert.equal(t.get('modulo-4').hidden,false);assert.equal(t.get('modulo-3').hidden,true);assert.equal(t.get('proxima').href,'#intervalo');t.ctx.location.hash='#intervalo';t.event('hashchange');assert.equal(t.get('intervalo').hidden,false);assert.equal(t.get('proxima').href,'#modulo-5');assert.equal(t.get('prog').value,5);t.ctx.location.hash='#modulo-8';t.event('hashchange');assert.equal(t.get('proxima').href,'exercicios-praticos.html');});
 await test('pageshow não força rolagem e preserva módulo',()=>{const t=setup('oficina.html',{hash:'#modulo-6'});t.event('pageshow');assert.equal(t.doc.scrolls,0);assert.equal(t.get('modulo-6').hidden,false);});
 await test('Trilhas: 16 destinos específicos, navegação nativa e cards acompanhando o módulo',()=>{
  for(const file of ['oficina.html','guia-pratico.html']){
   const t=setup(file),links=t.doc.querySelectorAll('.laboratorio-acesso--trilha');assert.equal(links.length,8);
   links.forEach((a,i)=>{
    const n=i+1;assert.equal(a.href,'exercicios-praticos.html#trilha-'+n);assert(t.get(a.getAttribute('aria-describedby')));let impedido=0;
    t.documentEvent('click',{target:a,preventDefault(){impedido++;}});assert.equal(impedido,0);
    if(file==='oficina.html'){
     t.ctx.location.hash='#modulo-'+n;t.event('hashchange');const modulo=t.get('modulo-'+n);assert.equal(modulo.hidden,false);assert.equal(a.closest('[data-etapa]'),modulo);
     assert.equal(a.parentElement.parentElement,modulo);assert.notEqual(a.parentElement,modulo.children[0]);
     assert.equal(t.doc.querySelectorAll('[data-etapa]').filter(e=>!e.hidden).length,1);const antes=t.ctx.location.hash;
     t.documentEvent('keydown',{target:a,key:'ArrowRight',preventDefault(){impedido++;}});assert.equal(t.ctx.location.hash,antes);assert.equal(impedido,0);
    }
   });
  }
 });
 await test('Formulário: personalização e bloqueio de duração inválida',()=>{const t=setup('oficina.html');t.get('f-tema').value='Amizade <script>';t.ctx.montar();assert.match(t.get('personalizado').textContent,/Amizade <script>/);t.get('f-tempo').value='-1';t.ctx.montar();assert.equal(t.doc.querySelector('[data-copy="personalizado"]').disabled,true);t.get('f-tempo').value='45';t.ctx.montar();assert.equal(t.doc.querySelector('[data-copy="personalizado"]').disabled,false);assert.match(t.get('personalizado').textContent,/duração: 45/i);});
 await test('Construtor: componentes e comando vazio',()=>{const t=setup('oficina.html');t.doc.querySelectorAll('.parte').forEach(e=>e.checked=false);t.ctx.compor();assert.equal(t.doc.querySelector('[data-copy="composto"]').disabled,true);t.doc.querySelector('.parte').checked=true;t.ctx.compor();assert.match(t.get('composto').textContent,/assistente pedagógico/);});
 await test('Projeto: exemplo HTML e composição automática inicial são idênticos',()=>{
  const t=setup('exercicios-praticos.html');function achar(n){if(typeof n==='string')return null;if(n.attrs.id==='projeto-prompt')return n;return n.children.map(achar).find(Boolean);}
  assert.equal(t.get('projeto-prompt').textContent,achar(fixtures['exercicios-praticos.html']).children.join(''));assert.equal(t.doc.querySelector('[data-copy="projeto-prompt"]').disabled,false);assert.equal(t.get('projeto-publico').value,'Crianças de 7 a 9 anos');assert.match(t.get('projeto-prompt').textContent,/Não trate a fonte como validada/);
 });
 await test('Projeto: dados, opções e complementos atualizam sem enviar ou persistir escolhas',async()=>{
  const storage={},t=setup('exercicios-praticos.html',{storage});t.get('projeto-subtema').value='Convivência <script>teste</script>';t.get('projeto-subtema').emit('input');t.get('projeto-duracao').value='90';t.get('projeto-duracao').emit('input');const select=t.get('projeto-atividade');select.value=select.querySelectorAll('option')[1].value;select.emit('change');const extra=t.doc.querySelector('[data-projeto-extra="audio"]');extra.checked=true;extra.emit('change');let p=t.get('projeto-prompt').textContent;assert.match(p,/Convivência <script>teste<\/script>/);assert.match(p,/exatamente 90 minutos/);assert.match(p,/Dinâmica de grupo cooperativa/);assert.match(p,/Roteiro de narração breve/);assert.match(p,/MOMENTO 1/);assert.match(p,/MOMENTO 2/);assert.match(p,/Ligação com a Doutrina Espírita/);assert.match(p,/Nunca apresente um link fictício/);
  extra.checked=false;extra.emit('change');assert.doesNotMatch(t.get('projeto-prompt').textContent,/Roteiro de narração breve/);await t.ctx.copiar('projeto-prompt');assert.equal(t.clips[0],t.get('projeto-prompt').textContent);assert.deepEqual(Object.keys(storage),['feap-oficina-2027-progresso-v1']);assert.equal(setup('exercicios-praticos.html',{storage}).get('projeto-duracao').value,'60');
 });
 await test('Projeto: duração inválida e campo obrigatório vazio bloqueiam a cópia',()=>{
  const t=setup('exercicios-praticos.html'),b=t.doc.querySelector('[data-copy="projeto-prompt"]');for(const valor of ['','-1','90.5','999']){t.get('projeto-duracao').value=valor;t.get('projeto-duracao').emit('input');assert.equal(b.disabled,true);assert.match(t.get('projeto-prompt').textContent,/\[Preencher: Duração/);}t.get('projeto-duracao').value='45';t.get('projeto-duracao').emit('input');t.get('projeto-tema').value=' ';t.get('projeto-tema').emit('input');assert.equal(b.disabled,true);t.get('projeto-tema').value='Caridade';t.get('projeto-tema').emit('input');assert.equal(b.disabled,false);
 });
 await test('Projeto: checklists registram declarações e mantêm pendências, sem certificar',()=>{
  const t=setup('exercicios-praticos.html'),etapa=t.doc.querySelector('[data-projeto-etapa="0"]'),etica=t.get('projeto-etica-0');etapa.checked=true;etapa.emit('change');etica.checked=true;etica.emit('change');const p=t.get('projeto-prompt').textContent;assert.match(p,/Etapas que o participante declarou concluídas:\n- Escolha tema e público/);assert.match(p,/Itens éticos que o participante declarou conferidos:\n- Conferi cada afirmação/);assert.match(p,/NÃO É CERTIFICAÇÃO/);assert.match(p,/Itens éticos ainda não declarados conferidos:\n- Diferenciei/);assert.equal(t.get('progresso-geral').value,0);etapa.checked=false;etapa.emit('change');assert.match(t.get('projeto-prompt').textContent,/Nenhuma etapa declarada concluída/);
 });
 await test('Questão 886: copia texto exato nas duas páginas e oferece seleção manual',async()=>{
  const esperado='Questão 886. Qual o verdadeiro sentido da palavra caridade, como a entendia Jesus?\n“Benevolência para com todos, indulgência para as imperfeições dos outros, perdão das ofensas.”';
  for(const [file,id] of [['oficina.html','m3-estudo-questao'],['materiais/referencias/questao-886.html','consulta-questao-886-texto']]){
   const t=setup(file),b=t.doc.querySelector(`[data-copy="${id}"]`);assert(b);assert.match(b.dataset.dica,/Copiar o texto da questão 886/);await t.ctx.copiar(id);assert.equal(t.clips[0],esperado);assert.match(t.get('status').textContent,/Texto da questão 886 copiado/);
   t.ctx.navigator.clipboard=null;t.doc.execCommand=()=>false;await t.ctx.copiar(id);assert.equal(t.doc.range,esperado);assert.equal(t.get(id).getAttribute('class'),null);assert.match(t.get('status').textContent,/selecionado/);
  }
 });
 await test('Cópia: Clipboard API recebe texto integral',async()=>{const t=setup('oficina.html');await t.ctx.copiar('m3-principal');assert.equal(t.clips[0],t.get('m3-principal').textContent);assert.match(t.get('status').textContent,/copiado/);});
 await test('Avisos: cópia desaparece em 5 segundos e nova cópia reinicia o prazo',async()=>{
  const t=setup('oficina.html');await t.ctx.copiar('m3-principal');t.avancar(4000);assert.match(t.get('status').textContent,/copiado/);await t.ctx.copiar('m3-principal');t.avancar(1000);assert.match(t.get('status').textContent,/copiado/);t.avancar(3999);assert.match(t.get('status').textContent,/copiado/);t.avancar(1);assert.equal(t.get('status').textContent,'');assert.equal(t.get('status').attrs.role,'status');
 });
 await test('Avisos: troca de página/âncora limpa e mensagens agendadas antigas não reaparecem',()=>{
  const t=setup('oficina.html'),quadros=[];t.ctx.requestAnimationFrame=fn=>quadros.push(fn);t.ctx.avisar('Primeiro aviso');t.ctx.avisar('Aviso atual');quadros.splice(0).forEach(fn=>fn());assert.equal(t.get('status').textContent,'Aviso atual');t.event('hashchange');assert.equal(t.get('status').textContent,'');t.ctx.avisar('Não reaparecer');t.event('pagehide');quadros.splice(0).forEach(fn=>fn());assert.equal(t.get('status').textContent,'');t.avancar(10000);assert.equal(t.get('status').textContent,'');
 });
 await test('Cópia: alternativa e seleção manual quando APIs falham',async()=>{const t=setup('oficina.html');t.ctx.navigator.clipboard=null;await t.ctx.copiar('m3-principal');assert.match(t.get('status').textContent,/copiado/);t.doc.execCommand=()=>false;await t.ctx.copiar('m3-principal');assert.equal(t.doc.range,t.get('m3-principal').textContent);assert.match(t.get('status').textContent,/selecionado/);});
 await test('Copiar imagens: PNGs completos e correspondentes a cada quadro',async()=>{
  const t=setup('oficina.html'),copias=[];t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard.write=async itens=>copias.push(itens);
  for(const nome of ['inicio','fim']){
   const b=t.doc.querySelector(`[data-copy-image="${nome}"]`);await t.ctx.copiarImagem(nome,b);
   const item=copias.at(-1)[0];assert.deepEqual(Object.keys(item.dados),['image/png']);const png=item.dados['image/png'];assert.equal(png.type,'image/png');assert.deepEqual(Buffer.from(await png.arrayBuffer()),fs.readFileSync(path.join(root,`assets/imagens/${nome}.png`)));
   assert.equal(b.disabled,false);assert.match(b.closest('.quadro-comparacao').querySelector('[data-image-status]').textContent,/Imagem copiada/);
  }
 });
 await test('Copiar imagens: API indisponível e permissão negada oferecem Salvar PNG',async()=>{
  const t=setup('guia-pratico.html'),b=t.doc.querySelector('[data-copy-image="inicio"]'),status=b.closest('.quadro-comparacao').querySelector('[data-image-status]');
  t.ctx.navigator.clipboard=null;await t.ctx.copiarImagem('inicio',b);assert.match(status.textContent,/Salvar PNG/);assert.doesNotMatch(status.textContent,/Imagem copiada/);
  t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard={write:async()=>{throw Error('permissão negada');}};
  await t.ctx.copiarImagem('inicio',b);assert.match(status.textContent,/bloqueou/);assert.match(status.textContent,/Salvar PNG/);assert.equal(b.disabled,false);assert.equal(b.attrs['aria-busy'],undefined);
 });
 await test('Avisos de imagem: duração por quadro, erro legível e processamento até concluir',async()=>{
  const t=setup('guia-pratico.html'),a=t.doc.querySelector('[data-copy-image="inicio"]'),b=t.doc.querySelector('[data-copy-image="fim"]'),sa=a.closest('.quadro-comparacao').querySelector('[data-image-status]'),sb=b.closest('.quadro-comparacao').querySelector('[data-image-status]');t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard.write=async()=>{};
  await t.ctx.copiarImagem('inicio',a);t.ctx.navigator.clipboard=null;await t.ctx.copiarImagem('fim',b);t.avancar(5000);assert.equal(sa.textContent,'');assert.match(sb.textContent,/Salvar PNG/);t.avancar(6999);assert.match(sb.textContent,/Salvar PNG/);t.avancar(1);assert.equal(sb.textContent,'');
  let concluir;t.ctx.navigator.clipboard={write:()=>new Promise(resolve=>{concluir=resolve;})};const pendente=t.ctx.copiarImagem('inicio',a);t.avancar(20000);assert.match(sa.textContent,/Copiando imagem/);assert.equal(a.disabled,true);concluir();await pendente;t.avancar(5000);assert.equal(sa.textContent,'');assert.equal(a.disabled,false);
  t.get('f-tempo').value='-1';t.ctx.montar();t.avancar(60000);assert.match(t.get('form-aviso').textContent,/Preencha/);
 });
 await test('PDF: ícones abrem nova aba e cópia mantém bytes originais na página de apoio',async()=>{
  for(const [file,total] of [['oficina.html',1],['guia-pratico.html',3],['materiais/referencias/questao-886.html',1]]){
   const t=setup(file),links=t.doc.querySelectorAll('.acao-pdf').filter(a=>a.href.endsWith('o-livro-dos-espiritos-questao-886.pdf'));assert.equal(links.length,total);let impedido=0,escritas=0;t.ctx.navigator.clipboard.write=async()=>escritas++;
   for(const a of links){assert.equal(a.getAttribute('target'),'_blank');assert.match(a.getAttribute('rel'),/noopener/);assert.match(a.getAttribute('rel'),/noreferrer/);assert.equal(a.getAttribute('download'),null);assert.equal(a.getAttribute('data-copy-pdf'),null);t.documentEvent('click',{target:a,preventDefault(){impedido++;}});}
   assert.equal(impedido,0);assert.equal(escritas,0);
  }
  for(const file of ['materiais/referencias/questao-886.html']){
   const t=setup(file),a=t.doc.querySelector('[data-copy-pdf]'),copias=[];let impedido=0;t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{static supports(tipo){return tipo==='application/pdf';}constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard.write=async itens=>copias.push(itens);
   await t.ctx.copiarPDF({preventDefault(){impedido++;}},a);assert.equal(impedido,1);assert.equal(copias.length,1);const item=copias[0][0];assert.deepEqual(Object.keys(item.dados),['application/pdf']);const pdf=item.dados['application/pdf'];assert.equal(pdf.type,'application/pdf');assert.deepEqual(Buffer.from(await pdf.arrayBuffer()),fs.readFileSync(path.join(root,'materiais/referencias/o-livro-dos-espiritos-questao-886.pdf')));
   assert.match(t.get('status').textContent,/Conteúdo PDF copiado/);assert.match(t.get('status').textContent,/depende/);assert.equal(a.getAttribute('aria-busy'),null);t.avancar(12000);assert.equal(t.get('status').textContent,'');
  }
 });
 await test('PDF: sem suporte mantém download nativo e não afirma cópia de arquivo',async()=>{
  const t=setup('materiais/referencias/questao-886.html'),a=t.doc.querySelector('[data-copy-pdf]');let impedido=0,escritas=0;const evento={preventDefault(){impedido++;}};
  t.ctx.navigator.clipboard.write=async()=>escritas++;await t.ctx.copiarPDF(evento,a);t.ctx.ClipboardItem=class{static supports(){return false;}};await t.ctx.copiarPDF(evento,a);t.ctx.navigator.clipboard=null;await t.ctx.copiarPDF(evento,a);
  assert.equal(impedido,0);assert.equal(escritas,0);assert(a.getAttribute('download').endsWith('.pdf'));assert.match(t.get('status').textContent,/não copia PDF como arquivo/);assert.match(t.get('status').textContent,/Adicionar fontes/);assert.doesNotMatch(t.get('status').textContent,/PDF copiado/);
 });
 await test('PDF: impede duplicação e oferece download ao negar a cópia',async()=>{
  const t=setup('materiais/referencias/questao-886.html'),a=t.doc.querySelector('[data-copy-pdf]');let rejeitar,escritas=0,impedido=0;t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{static supports(){return true;}constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard.write=()=>{escritas++;return new Promise((resolve,reject)=>{rejeitar=reject;});};const evento={preventDefault(){impedido++;}};
  const pendente=t.ctx.copiarPDF(evento,a);assert.equal(a.getAttribute('aria-busy'),'true');await t.ctx.copiarPDF(evento,a);assert.equal(escritas,1);assert.equal(impedido,2);t.avancar(20000);assert.match(t.get('status').textContent,/Copiando PDF/);rejeitar(Error('permissão negada'));await pendente;
  assert.equal(a.getAttribute('aria-busy'),null);assert.equal(a.getAttribute('aria-disabled'),null);assert.equal(t.doc.clicks.length,1);assert.equal(t.doc.clicks[0].href,a.href);assert.equal(t.doc.clicks[0].download,a.getAttribute('download'));assert.equal(t.doc.clicks[0].pdf,undefined);assert.match(t.get('status').textContent,/Não foi possível copiar/);assert.doesNotMatch(t.get('status').textContent,/PDF copiado/);t.avancar(12000);assert.equal(t.get('status').textContent,'');
  t.ctx.baixarPDF=()=>{throw Error('download bloqueado');};t.ctx.navigator.clipboard.write=async()=>{throw Error('cópia bloqueada');};await t.ctx.copiarPDF(evento,a);assert.equal(a.getAttribute('aria-busy'),null);assert.match(t.get('status').textContent,/links da página de apoio/);t.avancar(12000);assert.equal(t.get('status').textContent,'');
 });
 await test('Laboratório: conclusão, progresso por trilha e recarga',()=>{const storage={},t=setup('exercicios-praticos.html',{storage});const box=t.doc.querySelector('[data-completed="t1-e1"]');box.checked=true;box.emit('change');assert.equal(t.get('progresso-geral').value,1);assert.equal(t.get('progresso-t1').value,1);assert.deepEqual(JSON.parse(storage['feap-oficina-2027-progresso-v1']),['t1-e1']);const recarga=setup('exercicios-praticos.html',{storage});assert.equal(recarga.doc.querySelector('[data-completed="t1-e1"]').checked,true);});
 await test('Laboratório: armazenamento negado mantém uso na sessão',()=>{const t=setup('exercicios-praticos.html',{denied:true});const box=t.doc.querySelector('[data-completed="t8-e6"]');box.checked=true;box.emit('change');assert.equal(t.get('progresso-geral').value,1);assert.match(t.get('armazenamento-status').textContent,/somente nesta sessão/);});
 await test('Laboratório: filtros combinados, nenhum resultado e limpeza',()=>{const t=setup('exercicios-praticos.html');t.get('nivel').value='Avançado';t.get('nivel').emit('input');const vis=t.doc.querySelectorAll('.exercicio').filter(e=>!e.hidden);assert(vis.length>0&&vis.every(e=>e.dataset.nivel==='Avançado'));t.get('busca-exercicios').value='zzzzsemresultado';t.get('busca-exercicios').emit('input');assert.match(t.get('filtro-status').textContent,/Nenhum/);t.get('limpar-filtros').emit('click');assert.equal(t.doc.querySelectorAll('.exercicio').filter(e=>!e.hidden).length,54);});
 await test('Reinício pede confirmação: cancelar preserva, confirmar apaga somente progresso',()=>{const storage={outra:'preservar'},t=setup('exercicios-praticos.html',{storage});const box=t.doc.querySelector('[data-completed="t1-e1"]');box.checked=true;box.emit('change');t.ctx.confirm=()=>false;t.get('reiniciar').emit('click');assert.equal(t.get('progresso-geral').value,1);t.ctx.confirm=()=>true;t.get('reiniciar').emit('click');assert.equal(t.get('progresso-geral').value,0);assert.equal(storage.outra,'preservar');});
 await test('Impressão expande instruções e restaura estado',()=>{const t=setup('exercicios-praticos.html');const d=t.doc.querySelector('.instrucoes');assert.equal(d.open,false);t.event('beforeprint');assert.equal(d.open,true);t.event('afterprint');assert.equal(d.open,false);});
 const report={ambiente:'Node.js; DOM simulado; sem navegador ou área de transferência real',resultados};fs.writeFileSync(path.join(root,'validacao/interacoes.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));process.exitCode=resultados.some(r=>r.resultado==='falhou')?1:0;
})();
