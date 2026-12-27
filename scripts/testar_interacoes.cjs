// Testes de unidade sobre DOM simulado. Não representam execução em Chrome.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'..'),fixtures=JSON.parse(fs.readFileSync(path.join(root,'validacao/dom-fixtures.json'),'utf8'));
class Node {
 constructor(raw,doc){this.tagName=raw.tag.toUpperCase();this.attrs={...raw.attrs};this.doc=doc;this.children=[];this.parentElement=null;this.handlers={};this.dataset={};for(const [k,v]of Object.entries(this.attrs))if(k.startsWith('data-'))this.dataset[k.slice(5).replace(/-([a-z])/g,(_,c)=>c.toUpperCase())]=v;this._text=null;this.hidden='hidden'in this.attrs;this.checked='checked'in this.attrs;this.open='open'in this.attrs;this.disabled=false;this.style={};this.classList={contains:c=>(this.attrs.class||'').split(/\s+/).includes(c),toggle:c=>{let a=(this.attrs.class||'').split(/\s+/).filter(Boolean);const v=!a.includes(c);a=v?[...a,c]:a.filter(x=>x!==c);this.attrs.class=a.join(' ');return v;}};for(const x of raw.children||[]){if(typeof x==='string')this.children.push(x);else{const n=new Node(x,doc);n.parentElement=this;this.children.push(n);}}this._value=this.attrs.value??(this.tagName==='SELECT'?(this.querySelector('option')?.value||''):'');}
 get textContent(){return this._text??this.children.map(c=>typeof c==='string'?c:c.textContent).join('');}set textContent(t){this._text=String(t);}
 get innerText(){return this.textContent;}get value(){return this._value;}set value(v){this._value=v;}get type(){return this.attrs.type||'';}set type(v){this.attrs.type=String(v);}get id(){return this.attrs.id||'';}get name(){return this.attrs.name||'';}
 get href(){return this.attrs.href||'';}set href(v){this.attrs.href=String(v);}getAttribute(k){return k in this.attrs?(this.attrs[k]??''):null;}click(){(this.doc.clicks??=[]).push({href:this.href,download:this.getAttribute('download'),pdf:this.dataset.copyPdf});}
 get descendants(){return this.children.filter(c=>typeof c!=='string').flatMap(c=>[c,...c.descendants]);}
 matches(sel){if(sel.includes(','))return sel.split(',').some(s=>this.matches(s.trim()));const checked=sel.includes(':checked');sel=sel.replace(':checked','');if(checked&&!this.checked)return false;const id=/^#([\w-]+)$/.exec(sel);if(id)return this.id===id[1];const cl=/^\.([\w-]+)$/.exec(sel);if(cl)return this.classList.contains(cl[1]);const attr=/^\[([\w-]+)(?:="([^"]*)")?\]$/.exec(sel);if(attr)return attr[1]in this.attrs&&(attr[2]===undefined||this.attrs[attr[1]]===attr[2]);return this.tagName===sel.toUpperCase();}
 querySelectorAll(s){return this.descendants.filter(n=>n.matches(s));}querySelector(s){return this.querySelectorAll(s)[0]||null;}closest(s){return this.matches(s)?this:this.parentElement?.closest(s)||null;}
 setAttribute(k,v){this.attrs[k]=String(v);}removeAttribute(k){delete this.attrs[k];}addEventListener(k,fn){(this.handlers[k]??=[]).push(fn);}emit(k,e={}){let result;for(const f of this.handlers[k]||[])result=f({target:this,currentTarget:this,preventDefault(){},...e});return result;}
 focus(){this.doc.activeElement=this;}scrollIntoView(){this.doc.scrolls++;}select(){this.doc.selected=this.value;}append(...nodes){for(const n of nodes){n.parentElement=this;this.children.push(n);}}replaceChildren(...nodes){this.children=[];for(const n of nodes)this.append(n);if(this.tagName==='SELECT')this.value=nodes[0]?.value||'';}remove(){if(this.parentElement)this.parentElement.children=this.parentElement.children.filter(n=>n!==this);}
 checkValidity(){if('required'in this.attrs&&!String(this.value).trim())return false;if(this.attrs.type==='number'){const n=Number(this.value);return Number.isFinite(n)&&n>=Number(this.attrs.min)&&n<=Number(this.attrs.max);}return true;}
 reset(){for(const n of this.descendants){if(n.tagName==='INPUT'){n.value=n.attrs.value||'';n.checked='checked'in n.attrs;}else if(n.tagName==='TEXTAREA')n.value=n.textContent;else if(n.tagName==='SELECT')n.value=n.querySelector('[selected]')?.value||n.querySelector('option')?.value||'';}}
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
 await test('Módulo 5: público por atividade, faixas, adequação e cópia independente',async()=>{
  const t=setup('oficina.html'),forms=t.doc.querySelectorAll('[data-publico-atividade]');
  assert.equal(forms.length,11);
  const inicialOutra=t.get('m5-dinamica').textContent;
  const cartaInicial=t.get('m5-carta').textContent;
  for(const form of forms){
   const id=form.dataset.publicoAtividade,prompt=t.get(id),publico=t.get(id+'-publico'),faixa=t.get(id+'-faixa');
   assert.equal(publico.value,'Infância');assert.match(faixa.value,/7 e 8 anos/);
   assert.doesNotMatch(prompt.textContent,/7 a 9 anos/);
   const formatos=prompt.textContent.slice(prompt.textContent.indexOf('Ao final, pergunte'));
   assert.match(formatos,/aguarde minha resposta/);
   publico.value='Juventude';form.emit('change');
   assert.match(faixa.value,/13 e 14 anos/);assert.equal(faixa.disabled,false);
   assert.match(prompt.textContent,/sem infantilização/);assert.doesNotMatch(prompt.textContent,/faixa etária: 7 e 8/);
   faixa.value=faixa.querySelectorAll('option')[2].value;form.emit('change');
   assert.match(prompt.textContent,/18 a 21 anos/);
   publico.value='Pais';form.emit('change');
   assert.equal(faixa.disabled,true);assert.equal(faixa.value,'');
   assert.equal(faixa.querySelector('option').textContent,'Não se aplica — público adulto');
   assert.match(prompt.textContent,/pais e responsáveis adultos/);
   assert.match(prompt.textContent,/sem culpabilizar famílias/);
   assert.doesNotMatch(prompt.textContent,/faixa etária: (?:7|13|18)/);
   assert.doesNotMatch(prompt.textContent,/12 crianças|rotule crianças/);
   assert.equal(prompt.textContent.slice(prompt.textContent.indexOf('Ao final, pergunte')),formatos);
   await t.ctx.copiar(id);assert.equal(t.clips.at(-1),prompt.textContent);
   publico.value='Infância';form.emit('change');
   assert.equal(faixa.disabled,false);assert.match(faixa.value,/0 a 2 anos/);
   assert.match(prompt.textContent,/Não exija leitura, escrita, regras complexas/);
   faixa.value=faixa.querySelectorAll('option')[4].value;form.emit('change');
   assert.doesNotMatch(prompt.textContent,/Para bebês e crianças pequenas/);
   if(id==='m5-historia')assert.equal(t.get('m5-dinamica').textContent,inicialOutra);
   if(id==='m5-historia-caminhos')assert.match(prompt.textContent,/aquarela ou cartoon/);
  }
  assert.equal(t.get('m5-carta').textContent,cartaInicial);
  assert.equal(setup('guia-pratico.html').doc.querySelectorAll('[data-publico-atividade]').length,0);
 });
 await test('Mapa das Virtudes: quantidade, públicos, regras e posição do tutorial',async()=>{
  const t=setup('oficina.html'),id='m5-mapa-virtudes';
  const form=t.get(id+'-publico-form'),publico=t.get(id+'-publico'),faixa=t.get(id+'-faixa'),quantidade=t.get(id+'-participantes'),prompt=t.get(id);
  assert.equal(quantidade.value,'12');
  assert.deepEqual(quantidade.querySelectorAll('option').map(n=>Number(n.value)),Array.from({length:16},(_,i)=>i+5));
  assert.equal(t.doc.querySelectorAll('select').filter(n=>n.id.endsWith('-participantes')&&n.id.startsWith('m5-')).length,1);
  const outro=t.get('m5-percurso-cooperativo').textContent;
  for(const publicoEscolhido of ['Infância','Juventude','Pais']){
   publico.value=publicoEscolhido;form.emit('change');
   for(const n of [5,12,20]){
    quantidade.value=String(n);form.emit('change');
    const texto=prompt.textContent;
    assert.ok(texto.includes('com '+n+' participantes.'));
    assert.equal(faixa.disabled,publicoEscolhido==='Pais');
    if(n!==12)assert.doesNotMatch(texto,/com 12 participantes\./);
    if(n===5)assert.match(texto,/Organização para 5 participantes: um único círculo/);
    if(n===12)assert.match(texto,/3 núcleos de apoio com 4, 4, 4 pessoas/);
    if(n===20)assert.match(texto,/5 núcleos de apoio com 4, 4, 4, 4, 4 pessoas/);
    assert.match(texto,/solicite apenas o livro e aguarde/);
    assert.match(texto,/Não prossiga com citações de memória/);
    assert.match(texto,/preservando|mesmas palavras, grafia/);
    assert.match(texto,/Não modernize a linguagem/);
    assert.match(texto,/16 cards, em oito pares/);
    assert.match(texto,/D4, Jardim do Encontro, Amor/);
    assert.match(texto,/Não use pontuação, corrida/);
    assert.match(texto,/ambos e aguarde minha resposta/);
    await t.ctx.copiar(id);assert.equal(t.clips.at(-1),texto);
   }
  }
  // Todas as quantidades intermediárias devem produzir núcleos de 3 ou 4 cuja soma seja exata.
  for(let n=9;n<=20;n++){
   quantidade.value=String(n);form.emit('change');
   const tamanhos=prompt.textContent.match(/núcleos de apoio com ([\d, ]+) pessoas/)[1].split(',').map(Number);
   assert.equal(tamanhos.reduce((a,b)=>a+b,0),n);assert.ok(tamanhos.every(x=>x===3||x===4));
  }
  assert.equal(t.get('m5-percurso-cooperativo').textContent,outro);
  const card=prompt.closest('details'),siblings=card.parentElement.children.filter(n=>typeof n!=='string'&&n.tagName==='DETAILS');
  const index=siblings.indexOf(card);
  assert.equal(siblings[index-1].querySelector('summary').textContent,'Jogo de percurso cooperativo');
  assert.equal(siblings[index+1].querySelector('summary').textContent,'Paisagem sonora de uma história');
  assert.equal(card.open,false);
  for(const name of ['ChatGPT','Gemini','Claude'])assert.equal(card.querySelector('[aria-label="'+name+' (abre em nova aba)"]').getAttribute('target'),'_blank');
  assert.equal(setup('guia-pratico.html').get(id),null);
 });
 await test('Papel de carta: Pais e retorno à Juventude preservam prompt e logo',async()=>{
  const t=setup('oficina.html'),form=t.get('carta-form');
  t.get('carta-publico').value='Pais';form.emit('change');
  assert.match(t.get('m5-carta').textContent,/Evangelização dos Pais/);
  assert.equal(t.get('carta-faixa').disabled,true);
  const logo=form.querySelectorAll('input').find(n=>n.name==='incluir_logo'&&n.value==='sim');
  const semLogo=form.querySelectorAll('input').find(n=>n.name==='incluir_logo'&&n.value==='nao');
  logo.checked=true;semLogo.checked=false;form.emit('change');
  assert.match(t.get('m5-carta').textContent,/Verifique se o arquivo da logo foi anexado/);
  assert.match(t.get('m5-carta').textContent,/ambos e aguarde minha resposta/);
  t.get('carta-publico').value='Juventude';form.emit('change');
  assert.equal(t.get('carta-faixa').disabled,false);
  assert.match(t.get('m5-carta').textContent,/13 e 14 anos/);
  await t.ctx.copiar('m5-carta');assert.equal(t.clips.at(-1),t.get('m5-carta').textContent);
 });
 await test('Ateliê: todos os tipos, limites e cópia de um material por vez',async()=>{
  const t=setup('oficina.html'),form=t.get('pm-form'),config=JSON.parse(t.get('pm-config').textContent);
  const p=nome=>t.get('pm-'+nome),b=t.doc.querySelector('[data-copy="pm-prompt"]');
  const bruto=new Node(fixtures['oficina.html'],{}).descendants.find(n=>n.id==='pm-prompt').textContent;
  assert.equal(p('prompt').textContent,bruto);
  const outro=t.get('m5-historia').textContent;
  for(const categoria of config.categorias){
   p('categoria').value=categoria.id;form.emit('change');
   assert.deepEqual(p('tipo').querySelectorAll('option').map(n=>n.value),categoria.tipos.map(n=>n.id));
   for(const tipo of categoria.tipos){
    p('tipo').value=tipo.id;form.emit('change');
    assert.equal(b.disabled,false,tipo.id);
    assert.ok(p('prompt').textContent.includes('Categoria: '+categoria.titulo+'. Tipo: '+tipo.titulo+'.'));
    for(const c of config.categorias)for(const item of c.tipos){
     assert.equal(p('detalhes-'+item.id).hidden,item.id!==tipo.id);
     for(const detalhe of item.campos)if(item.id!==tipo.id)assert.equal(p(item.id+'-'+detalhe.nome).disabled,true);
     if(item.id!==tipo.id)assert.ok(!p('prompt').textContent.includes(item.instrucao),tipo.id+' não deve conter '+item.id);
    }
    assert.ok(p('prompt').textContent.endsWith(config.encerramento));
    assert.equal(p('prompt').textContent.split(config.encerramento).length,2);
    for(const detalhe of tipo.campos.filter(c=>c.tipo==='number')){
     const input=p(tipo.id+'-'+detalhe.nome);
     for(const invalido of [detalhe.min-1,detalhe.max+1,detalhe.min+0.5]){
      input.value=String(invalido);form.emit('input');assert.equal(b.disabled,true,tipo.id+': '+detalhe.nome);
      assert.match(p('aviso').textContent,/número inteiro/);
     }
     for(const valido of [detalhe.min,detalhe.max]){input.value=String(valido);form.emit('input');assert.equal(b.disabled,false);}
     input.value=String(detalhe.valor);form.emit('input');
    }
    await t.ctx.copiar('pm-prompt');assert.equal(t.clips.at(-1),p('prompt').textContent);
   }
  }
  assert.equal(t.get('m5-historia').textContent,outro);
  const card=p('form').closest('details'),siblings=card.parentElement.children.filter(n=>typeof n!=='string');
  assert.equal(siblings[siblings.indexOf(card)-1].querySelector('summary').textContent,'Tutoriais e prompts complementares por finalidade');
  assert.equal(siblings[siblings.indexOf(card)+1].tagName,'ASIDE');
  assert.equal(setup('guia-pratico.html').get('pm-form'),null);
  assert.equal(setup('exercicios-praticos.html').get('pm-form'),null);
 });
 await test('Ateliê: públicos, campos condicionais, anexos e continuidade',async()=>{
  const storage={},t=setup('oficina.html',{storage}),form=t.get('pm-form'),p=nome=>t.get('pm-'+nome),b=t.doc.querySelector('[data-copy="pm-prompt"]');
  const mudar=(nome,valor)=>{p(nome).value=valor;form.emit('change');};
  mudar('publico','Pais');assert.equal(p('faixa').disabled,true);assert.match(p('prompt').textContent,/pais e responsáveis adultos/);
  mudar('publico','Juventude');assert.match(p('faixa').value,/13 e 14/);assert.match(p('prompt').textContent,/sem infantilização/);
  mudar('publico','Infância');assert.equal(p('faixa').disabled,false);assert.match(p('prompt').textContent,/Não exija leitura, escrita/);
  for(const n of [5,20]){mudar('participantes',String(n));assert.match(p('prompt').textContent,new RegExp('Participantes: '+n+'\\.'));}
  mudar('tema','Outro');assert.equal(p('tema-extra-grupo').hidden,false);assert.equal(b.disabled,true);
  mudar('tema-extra','Escuta');assert.equal(b.disabled,false);assert.match(p('prompt').textContent,/Tema: Escuta/);
  mudar('tema','Gratidão');assert.equal(p('tema-extra').disabled,true);assert.doesNotMatch(p('prompt').textContent,/Tema: Escuta/);
  mudar('cenario','Personalizado');assert.equal(b.disabled,true);mudar('cenario-extra','Praça com jardim');assert.equal(b.disabled,false);
  mudar('cenario','Casa');assert.equal(p('cenario-extra').disabled,true);assert.doesNotMatch(p('prompt').textContent,/Praça com jardim/);
  mudar('objetivo',' ');assert.equal(b.disabled,true);mudar('objetivo','Reconhecer atitudes de cuidado');assert.equal(b.disabled,false);
  p('continuidade').checked=false;form.emit('change');assert.doesNotMatch(p('prompt').textContent,/Preserve fisionomia/);
  p('continuidade').checked=true;form.emit('change');assert.match(p('prompt').textContent,/Preserve fisionomia/);
  mudar('estilo','Cartoon');assert.match(p('prompt').textContent,/Estilo único: Cartoon/);assert.doesNotMatch(p('prompt').textContent,/Estilo único: Aquarela/);
  mudar('conteudo','literal');assert.match(p('prompt').textContent,/Preserve exatamente palavras/);
  for(const nome of ['anexo-plano','anexo-imagem','anexo-logo'])p(nome).checked=true;
  form.emit('change');assert.match(p('prompt').textContent,/solicite apenas os arquivos necessários e aguarde/);assert.match(p('prompt').textContent,/logo original sem redesenhá-la/);
  mudar('categoria','mapa');assert.equal(p('tipo').value,'virtudes');assert.equal(p('conteudo').disabled,true);assert.equal(p('livro-link').hidden,false);
  assert.match(p('prompt').textContent,/edição de O Evangelho segundo o Espiritismo/);assert.match(p('prompt').textContent,/Formato: A3 horizontal e alternativa em duas folhas A4/);
  mudar('tipo','ideias');assert.equal(p('conteudo').disabled,false);assert.equal(p('conteudo').value,'literal');assert.equal(p('livro-link').hidden,true);
  mudar('conteudo','autoral');mudar('categoria','apresentacao');assert.equal(p('formato').disabled,true);assert.match(p('prompt').textContent,/Formato: 16:9/);
  mudar('categoria','papel');assert.equal(p('formato').disabled,false);
  p('carta-linhas').checked=false;form.emit('change');assert.equal(p('carta-quantidade_linhas').disabled,true);assert.doesNotMatch(p('prompt').textContent,/Quantidade de linhas: 25/);
  p('carta-quantidade_linhas').value='999';form.emit('input');assert.equal(b.disabled,false);
  p('carta-linhas').checked=true;form.emit('change');assert.equal(b.disabled,true);p('carta-quantidade_linhas').value='25';form.emit('change');assert.equal(b.disabled,false);
  mudar('tipo','atividade');assert.doesNotMatch(p('prompt').textContent,/Quantidade de linhas:/);
  mudar('categoria','historia');mudar('tipo','sonorizada');assert.equal(p('silencio-grupo').hidden,false);
  p('silencio').checked=true;form.emit('change');assert.match(p('prompt').textContent,/alternativa silenciosa com acompanhamento/);
  mudar('tipo','linear');assert.equal(p('silencio').disabled,true);assert.doesNotMatch(p('prompt').textContent,/alternativa silenciosa com acompanhamento/);
  mudar('observacoes','<script>texto de teste</script>');assert.ok(p('prompt').textContent.includes('<script>texto de teste</script>'));
  assert.deepEqual(storage,{});
 });
 await test('Ficha de personagem: cinco listas de 15 opções atualizam prompt e resumo',async()=>{
  const t=setup('oficina.html'),form=t.get('personagem-form');
  const card=t.doc.querySelector('.personagem-cartao');
  assert.equal(t.get('personagem-cartao-titulo').textContent,'Características do personagem');
  assert.equal(card.getAttribute('aria-labelledby'),'personagem-cartao-titulo');
  assert.equal(card.querySelector('.personagem-avatar').getAttribute('aria-hidden'),'true');
  assert.equal(card.querySelector('svg').getAttribute('focusable'),'false');
  assert.equal(t.get('personagem-resumo-nome').parentElement.classList.contains('personagem-nome'),true);
  assert.equal(card.querySelectorAll('dt').length,8);assert.equal(card.querySelectorAll('dd').length,8);
  const iniciais={aparencia:'Menina negra, cabelo cacheado preso',roupas:'Camiseta amarela, jardineira verde e tênis branco',cores:'Amarelo, verde e branco',estilo:'Desenho infantil',poses:'Observar, oferecer ajuda e conversar'};
  for(const nome of Object.keys(iniciais)){
   const select=t.get('personagem-'+nome),opcoes=select.querySelectorAll('option');
   assert.equal(select.tagName,'SELECT');assert.equal(opcoes.length,15);
   assert.equal(new Set(opcoes.map(n=>n.value)).size,15);assert.equal(select.value,iniciais[nome]);
   for(const opcao of opcoes){
    select.value=opcao.value;form.emit('change');
    assert.equal(t.get('personagem-resumo-'+nome).textContent,opcao.value);
    assert.ok(t.get('m6-personagem').textContent.includes(opcao.value));
   }
  }
  t.get('personagem-nome').value='Lia';t.get('personagem-idade').value='14 anos';t.get('personagem-detalhes').value='Óculos com armação azul';form.emit('input');
  assert.match(t.get('m6-personagem').textContent,/Nome: Lia; Idade: 14 anos/);
  assert.equal(t.get('personagem-resumo-detalhes').textContent,'Óculos com armação azul');
  // Ao reabrir a página, o navegador pode restaurar escolhas depois da inicialização.
  t.get('personagem-estilo').value='Aquarela suave';t.get('personagem-nome').value='Lucas';
  t.event('pageshow',{persisted:true});
  assert.equal(t.get('personagem-resumo-estilo').textContent,'Aquarela suave');
  assert.equal(t.get('personagem-resumo-nome').textContent,'Lucas');
  assert.match(t.get('m6-personagem').textContent,/Nome: Lucas/);
  t.get('personagem-nome').value='Personagem fictícia com nome longo para conferir a atualização completa';
  t.get('personagem-detalhes').value='';form.emit('input');
  assert.equal(t.get('personagem-resumo-nome').textContent,t.get('personagem-nome').value);
  assert.equal(t.get('personagem-resumo-detalhes').textContent,'Não informado');
  await t.ctx.copiar('m6-personagem');assert.equal(t.clips.at(-1),t.get('m6-personagem').textContent);
 });
 await test('Slides: referência em opções Sim e Não atualiza o prompt',()=>{
  const t=setup('oficina.html'),sim=t.get('apres-referencia'),nao=t.get('apres-referencia-nao'),form=t.get('apres-form');
  assert.equal(sim.type,'radio');assert.equal(nao.type,'radio');assert.equal(sim.name,nao.name);
  assert.equal(nao.checked,true);assert.equal(sim.checked,false);
  assert.doesNotMatch(t.get('m6-apresentacao').textContent,/O usuário deseja anexar/);
  sim.checked=true;nao.checked=false;form.emit('change');
  assert.match(t.get('m6-apresentacao').textContent,/O usuário deseja anexar um arquivo de referência/);
  sim.checked=false;nao.checked=true;form.emit('change');
  assert.doesNotMatch(t.get('m6-apresentacao').textContent,/O usuário deseja anexar/);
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
 await test('Trilhas: oito cards na oficina e navegação nativa',()=>{
  for(const file of ['oficina.html']){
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
 await test('Guia temático: seções, âncoras antigas e comparativo preservados',()=>{
  const t=setup('guia-pratico.html');
  for(const id of ['quando-usar','ferramentas','bons-pedidos','publicos','fidelidade-doutrinaria','etica-seguranca','erros-frequentes','fluxos','modelos','biblioteca','galeria','consulta-rapida','referencias',...Array.from({length:8},(_,i)=>'guia-'+(i+1))])assert(t.get(id),id);
  assert.equal(t.doc.querySelectorAll('.modulo-grupo').length,0);
  assert.equal(t.doc.querySelectorAll('.laboratorio-acesso--trilha').length,0);
  assert.equal(t.doc.querySelectorAll('.prompt-item').length,0);
  assert(t.get('biblioteca').querySelectorAll('a').some(a=>a.href==='biblioteca-prompts.html'));
  assert(t.get('galeria').querySelectorAll('a').some(a=>a.href==='galeria-exemplos.html'));
  assert.equal(t.get('etica-seguranca').querySelectorAll('.m8-lei').length,0);
  assert.equal(t.get('fidelidade-doutrinaria').querySelectorAll('.referencia-link').length,0);
  assert.equal(t.get('ferramentas').querySelector('thead').querySelectorAll('th').length,4);
  assert(t.get('ferramentas').querySelectorAll('.plataforma-link').length>=7);
 });
 await test('Biblioteca: busca e categoria combinadas, resultado vazio e cópia',async()=>{
  const t=setup('biblioteca-prompts.html'),busca=t.get('busca-prompts'),categoria=t.get('categoria-prompts');
  assert.equal(t.doc.querySelectorAll('.prompt-item').length,31);
  busca.value='papel de carta';busca.emit('input');assert(t.doc.querySelectorAll('.prompt-item').some(e=>!e.hidden));
  categoria.value='Vídeo';categoria.emit('change');assert(t.doc.querySelectorAll('.prompt-item').every(e=>e.hidden));assert.match(t.get('prompts-contagem').textContent,/Nenhum prompt/);
  busca.value='';busca.emit('input');assert.equal(t.doc.querySelectorAll('.prompt-item').filter(e=>!e.hidden).length,3);
  categoria.value='';categoria.emit('change');assert.equal(t.doc.querySelectorAll('.prompt-item').filter(e=>!e.hidden).length,31);
  await t.ctx.copiar('bib-pesquisa');assert.equal(t.clips[0],t.get('bib-pesquisa').textContent);
 });
 await test('Galeria: exemplos visuais, vídeo e ações de imagem',()=>{
  const t=setup('galeria-exemplos.html');
  assert.equal(t.get('galeria').querySelectorAll('details').length,4);
  assert.equal(t.get('galeria').querySelectorAll('video').length,1);
  assert.equal(t.get('galeria').querySelectorAll('[data-copy-image]').length,2);
 });
 await test('Módulo 8 da oficina: guia orientativo sem atividade nem checklist',()=>{
  const t=setup('oficina.html',{hash:'#modulo-8'}),m=t.get('modulo-8');
  assert.equal(m.hidden,false);assert.equal(m.querySelectorAll('.m8-secao').length,10);
  assert.equal(m.querySelectorAll('.m8-eixo').length,10);assert.equal(m.querySelectorAll('.m8-lei').length,9);
  assert.equal(m.querySelectorAll('.m8-dimensao').length,4);assert.equal(m.querySelectorAll('.m8-recurso').length,10);
  assert.equal(m.querySelector('.m8-fluxo').querySelectorAll('li').length,8);assert.equal(m.querySelectorAll('.facilitador').length,1);
  assert.equal(m.querySelectorAll('input,[data-copy],[data-checklist],.pratica').length,0);assert.equal(m.querySelectorAll('.laboratorio-acesso--trilha').length,1);assert.equal(m.querySelector('.laboratorio-acesso--trilha').href,'exercicios-praticos.html#trilha-8');
  assert.equal(t.get('proxima').href,'exercicios-praticos.html');
 });
 await test('Formulário: personalização e bloqueio de duração inválida',()=>{const t=setup('oficina.html');t.get('f-tema').value='Amizade <script>';t.ctx.montar();assert.match(t.get('personalizado').textContent,/Amizade <script>/);t.get('f-tempo').value='-1';t.ctx.montar();assert.equal(t.doc.querySelector('[data-copy="personalizado"]').disabled,true);t.get('f-tempo').value='45';t.ctx.montar();assert.equal(t.doc.querySelector('[data-copy="personalizado"]').disabled,false);assert.match(t.get('personalizado').textContent,/duração: 45/i);});
 await test('Construtor: componentes e comando vazio',()=>{const t=setup('oficina.html');t.doc.querySelectorAll('.parte').forEach(e=>e.checked=false);t.ctx.compor();assert.equal(t.doc.querySelector('[data-copy="composto"]').disabled,true);t.doc.querySelector('.parte').checked=true;t.ctx.compor();assert.match(t.get('composto').textContent,/assistente pedagógico/);});
 await test('Projeto Integrador: três modalidades e conclusão declarada atualizam XP uma vez',()=>{
  const storage={},t=setup('exercicios-praticos.html',{storage}),modos=t.doc.querySelectorAll('[name=\"modalidade-integrador\"]');
  assert.equal(modos.length,3);assert.equal(t.get('projeto-integrador').hidden,false);modos[1].checked=true;modos[1].emit('change');
  const concluido=t.get('integrador-concluido');concluido.checked=true;concluido.emit('change');assert.match(t.doc.querySelector('[data-stat=\"xp\"]').textContent,/100/);
  concluido.emit('change');assert.match(t.doc.querySelector('[data-stat=\"xp\"]').textContent,/100/);
  assert.equal(JSON.parse(storage['feap-oficina-2027-jornada-v3']).integrator.mode,modos[1].value);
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
  const t=setup('galeria-exemplos.html'),b=t.doc.querySelector('[data-copy-image="inicio"]'),status=b.closest('.quadro-comparacao').querySelector('[data-image-status]');
  t.ctx.navigator.clipboard=null;await t.ctx.copiarImagem('inicio',b);assert.match(status.textContent,/Salvar PNG/);assert.doesNotMatch(status.textContent,/Imagem copiada/);
  t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard={write:async()=>{throw Error('permissão negada');}};
  await t.ctx.copiarImagem('inicio',b);assert.match(status.textContent,/bloqueou/);assert.match(status.textContent,/Salvar PNG/);assert.equal(b.disabled,false);assert.equal(b.attrs['aria-busy'],undefined);
 });
 await test('Avisos de imagem: duração por quadro, erro legível e processamento até concluir',async()=>{
  const t=setup('galeria-exemplos.html'),a=t.doc.querySelector('[data-copy-image="inicio"]'),b=t.doc.querySelector('[data-copy-image="fim"]'),sa=a.closest('.quadro-comparacao').querySelector('[data-image-status]'),sb=b.closest('.quadro-comparacao').querySelector('[data-image-status]');t.ctx.Blob=Blob;t.ctx.atob=s=>Buffer.from(s,'base64').toString('binary');t.ctx.ClipboardItem=class{constructor(dados){this.dados=dados;}};t.ctx.navigator.clipboard.write=async()=>{};
  await t.ctx.copiarImagem('inicio',a);t.ctx.navigator.clipboard=null;await t.ctx.copiarImagem('fim',b);t.avancar(5000);assert.equal(sa.textContent,'');assert.match(sb.textContent,/Salvar PNG/);t.avancar(6999);assert.match(sb.textContent,/Salvar PNG/);t.avancar(1);assert.equal(sb.textContent,'');
  let concluir;t.ctx.navigator.clipboard={write:()=>new Promise(resolve=>{concluir=resolve;})};const pendente=t.ctx.copiarImagem('inicio',a);t.avancar(20000);assert.match(sa.textContent,/Copiando imagem/);assert.equal(a.disabled,true);concluir();await pendente;t.avancar(5000);assert.equal(sa.textContent,'');assert.equal(a.disabled,false);
  t.avancar(60000);
 });
 await test('PDF: ícones abrem nova aba e cópia mantém bytes originais na página de apoio',async()=>{
  for(const [file,total] of [['oficina.html',1],['biblioteca-prompts.html',1],['materiais/referencias/questao-886.html',1]]){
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
 await test('Laboratório: 32 missões, progresso local versionado e histórico legado separado',()=>{const storage={'feap-oficina-2027-progresso-v1':JSON.stringify(['t1-e1','t8-e6'])},t=setup('exercicios-praticos.html',{storage});assert.equal(t.doc.querySelectorAll('.missao').length,32);const box=t.doc.querySelector('[data-completed="t1-m1"]');box.checked=true;box.emit('change');assert.equal(t.get('progresso-geral').value,1);assert.equal(t.get('progresso-1').value,1);const state=JSON.parse(storage['feap-oficina-2027-jornada-v3']);assert.equal(state.version,3);assert.deepEqual(state.completed,['t1-m1']);assert.equal(t.doc.querySelectorAll('.missao').filter(m=>m.dataset.papel==='principal').length,16);assert.equal(t.doc.querySelectorAll('.missao').filter(m=>m.dataset.papel==='opcional').length,16);assert.equal(t.doc.querySelectorAll('.missao-etapa').length,96);assert.deepEqual(JSON.parse(storage['feap-oficina-2027-progresso-v1']),['t1-e1','t8-e6']);const recarga=setup('exercicios-praticos.html',{storage});assert.equal(recarga.doc.querySelector('[data-completed="t1-m1"]').checked,true);assert.match(recarga.get('legado-status').textContent,/2 registros antigos/);});
 await test('Laboratório: armazenamento negado mantém progresso apenas na sessão',()=>{const t=setup('exercicios-praticos.html',{denied:true});const box=t.doc.querySelector('[data-completed="t8-m4"]');box.checked=true;box.emit('change');assert.equal(t.get('progresso-geral').value,1);assert.match(t.get('armazenamento-status').textContent,/não estarão disponíveis após recarregar/);});
 await test('Laboratório: revisão documentada soma XP uma vez e exige justificativa de não aplicável',()=>{const storage={},t=setup('exercicios-praticos.html',{storage}),criterios=t.doc.querySelectorAll('[data-criterio]').filter(x=>x.dataset.missao==='t1-m1');assert(criterios.length>0);criterios.forEach(x=>{x.value='Conferido';x.emit('change');});const nota=t.get('nota-revisao-t1-m1');nota.value='Conferi o objetivo e os limites.';nota.emit('change');const botao=t.doc.querySelector('[data-review-register="t1-m1"]');botao.emit('click');assert.match(t.doc.querySelector('[data-stat="xp"]').textContent,/15/);botao.emit('click');assert.match(t.doc.querySelector('[data-stat="xp"]').textContent,/15/);});
 await test('Laboratório: filtros, ausência de resultado, limpeza e âncora direta',()=>{const t=setup('exercicios-praticos.html');t.get('nivel').value='Investigador';t.get('nivel').emit('input');const vis=t.doc.querySelectorAll('.missao').filter(e=>!e.hidden);assert(vis.length>0&&vis.every(e=>e.dataset.nivel==='Investigador'));t.get('busca-exercicios').value='zzzzsemresultado';t.get('busca-exercicios').emit('input');assert.match(t.get('filtro-status').textContent,/Nenhuma/);t.get('nivel').value='Investigador';t.ctx.location.hash='#t4-m1';t.event('hashchange');assert.equal(t.get('t4-m1').closest('.missao').hidden,false);t.get('limpar-filtros').emit('click');assert.equal(t.doc.querySelectorAll('.missao').filter(e=>!e.hidden).length,32);});
 await test('Laboratório: portfólio adiciona, edita e pede confirmação para excluir',()=>{const storage={},t=setup('exercicios-praticos.html',{storage});t.get('portfolio-nome').value='História revisada';t.get('portfolio-missao').value='t5-m1';t.get('portfolio-form').emit('submit');assert.equal(t.get('portfolio-registros').querySelectorAll('article').length,1);assert.equal(t.get('portfolio-nome').value,'');assert.equal(JSON.parse(storage['feap-oficina-2027-jornada-v3']).portfolio.length,1);const card=t.get('portfolio-registros').querySelector('article');card.querySelector('button').emit('click');assert.equal(t.get('portfolio-nome').value,'História revisada');card.querySelectorAll('button')[1].emit('click');assert.equal(t.get('portfolio-registros').querySelectorAll('article').length,0);});
 await test('Laboratório: importação valida e mescla portfólio, progresso e revisão com texto seguro',async()=>{const storage={},t=setup('exercicios-praticos.html',{storage}),input=t.get('portfolio-importar'),dados={schema:'feap-laboratorio-portfolio',version:2,state:{version:2,portfolio:[{id:'p1',name:'<img src=x>',mission:'t2-m2',type:'texto',description:'Exemplo'}],completed:['t2-m2','t9-m9'],reviews:{'t2-m2':{criteria:{'Objetivo atendido':'Conferido'},note:'Revisei fonte e público.',registered:true}},integrator:{mode:'essencial',completed:false},lastMission:'t2-m2'}};input.files=[{size:500,text:async()=>JSON.stringify(dados)}];await input.emit('change');assert.match(t.get('portfolio-status').textContent,/Importação concluída/);const state=JSON.parse(storage['feap-oficina-2027-jornada-v3']);assert.deepEqual(state.completed,['t2-m2']);assert.equal(state.portfolio[0].name,'<img src=x>');assert.equal(t.get('portfolio-registros').querySelector('article').querySelector('h3').textContent,'<img src=x>');assert.equal(state.reviews['t2-m2'].registered,true);assert.equal(state.integrator.mode,'essencial');input.files=[{size:10,text:async()=>'{ inválido'}];await input.emit('change');assert.match(t.get('portfolio-status').textContent,/Não foi possível importar/);});
 await test('Laboratório: impressão abre detalhes e os restaura',()=>{const t=setup('exercicios-praticos.html');const d=t.doc.querySelector('.missao-detalhes');assert.equal(d.open,false);t.event('beforeprint');assert.equal(d.open,true);t.event('afterprint');assert.equal(d.open,false);});
 const report={ambiente:'Node.js; DOM simulado; sem navegador ou área de transferência real',resultados};fs.writeFileSync(path.join(root,'validacao/interacoes.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));process.exitCode=resultados.some(r=>r.resultado==='falhou')?1:0;
})();
