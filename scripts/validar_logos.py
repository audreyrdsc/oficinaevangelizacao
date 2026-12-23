"""Confere acessos com ícones locais e descrições; não substitui teste visual."""
from pathlib import Path
from html.parser import HTMLParser
import json, xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
plataformas=json.loads((ROOT/'conteudos/plataformas.json').read_text(encoding='utf-8'))
por_url={p['url'].rstrip('/'):p for p in plataformas}

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.atual=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a':self.atual={'attrs':a,'imagens':[]};self.links.append(self.atual)
        elif tag=='img' and self.atual:self.atual['imagens'].append(a)
    def handle_endtag(self,tag):
        if tag=='a':self.atual=None

report={'tipo':'análise estática de HTML e SVG, sem navegador','paginas':{},'plataformas':len(plataformas),'erros':[]}
for p in plataformas:
    arquivo=ROOT/'assets/imagens/plataformas'/p['icone']
    try:
        if arquivo.suffix.lower()=='.svg':
            svg=ET.fromstring(arquivo.read_text(encoding='utf-8'))
            assert svg.tag.endswith('svg') and svg.get('viewBox'), 'SVG sem viewBox'
            for node in svg.iter():
                assert node.tag.split('}')[-1] not in ['script','foreignObject','image'], 'SVG com conteúdo ativo ou imagem externa'
                for k,v in node.attrib.items():
                    assert not k.lower().startswith('on'), 'Evento incorporado no SVG'
                    assert not(k.endswith('href') and not v.startswith('#')), 'Referência externa no SVG'
        elif arquivo.suffix.lower()=='.png':
            assert arquivo.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n', 'PNG inválido'
        else:
            raise ValueError('Formato de ícone não suportado')
    except Exception as e:report['erros'].append(f'{arquivo.name}: {e}')
for pagina in ROOT.glob('*.html'):
    parser=Links();parser.feed(pagina.read_text(encoding='utf-8'));total=0;nomes=set()
    for link in parser.links:
        a=link['attrs'];p=por_url.get(a.get('href','').rstrip('/'))
        if not p:continue
        if 'fonte-oficial' in a.get('class','').split():
            continue
        total+=1;nomes.add(p['nome'])
        try:
            assert 'plataforma-link' in a.get('class','').split(), 'Acesso sem ícone'
            assert a.get('target')=='_blank' and 'noopener' in a.get('rel',''), 'Abertura externa insegura'
            assert p['nome'] in a.get('aria-label','') and 'nova aba' in a.get('aria-label',''), 'Nome acessível incompleto'
            assert a.get('title')==a.get('data-dica') and p['descricao'] in a['title'], 'Descrição ausente'
            assert len(link['imagens'])==1 and link['imagens'][0]['src']=='assets/imagens/plataformas/'+p['icone'], 'Ícone incorreto'
            assert link['imagens'][0].get('alt')=='', 'Ícone deve evitar duplicar o nome acessível do link'
        except AssertionError as e:report['erros'].append(f'{pagina.name}: {p["nome"]}: {e}')
    report['paginas'][pagina.name]={'acessos_com_icone':total,'plataformas':sorted(nomes)}
assert all((ROOT/'assets/imagens/plataformas'/f).exists() for f in ['FONTES.json','LICENCA-LOBEHUB.txt','LICENCA-SVGL.txt'])
(ROOT/'validacao/logos.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(bool(report['erros']))
