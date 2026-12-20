const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const source = fs.readFileSync('assets/js/interatividade.js', 'utf8');
const block = source.slice(source.indexOf('// Personalização do papel de carta'), source.indexOf('// Personalização local da ilustração'));
const html = fs.readFileSync('oficina.html', 'utf8');
const original = html.match(/<pre class="prompt" id="m5-carta">([\s\S]*?)<\/pre>/)[1];
const state = { publico: 'Infância', quantidade: '1', tema: 'Amizade', paisagem: 'Jardim florido', estilo: 'Aquarela editorial', incluir_logo: 'nao', naturais: ['Flores'], personagens: [] };
const events = {};
const form = { addEventListener: (name, fn) => { events[name] = fn; } };
const prompt = { textContent: original.replace(/\r\n/g, '\n') };
class FormDataFake { get(name) { return state[name]; } getAll(name) { return state[name] || []; } }
vm.runInNewContext(block, { document: { querySelector: s => s === '#carta-form' ? form : prompt }, FormData: FormDataFake, Number });
assert(prompt.textContent.includes('1 versão de papel de carta'));
assert(prompt.textContent.includes('da Infância'));
assert(prompt.textContent.includes('Não inclua logotipos'));
Object.assign(state, { publico: 'Juventude', quantidade: '3', tema: 'Natureza', paisagem: 'Floresta', estilo: 'Minimalista', incluir_logo: 'sim', naturais: ['Flores', 'Árvores'], personagens: ['Pessoas'] });
events.change();
for (const expected of ['3 versões de papel de carta', 'da Juventude', 'Natureza', 'Floresta', 'Flores, Árvores', 'Pessoas', 'estilo minimalista', 'arquivo da logo foi anexado']) assert(prompt.textContent.includes(expected), expected);
state.publico = 'Pais'; state.incluir_logo = 'nao'; events.change();
assert(prompt.textContent.includes('dos Pais'));
assert(!prompt.textContent.includes('arquivo da logo foi anexado'));
assert(html.includes('data-copy="m5-carta"'));
console.log('Papel de carta: personalização e opções verificadas.');

