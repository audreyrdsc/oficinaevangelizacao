"""Conversão local de imagens para incorporar nos PDFs; requer Pillow."""
from pathlib import Path
from PIL import Image
import json
ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'validacao/pdf-assets';out.mkdir(parents=True,exist_ok=True)
dimensoes={}
for nome in ['logo','inicio','fim','capa']:
 origem=ROOT/('assets/imagens/imagem_capa.jpeg' if nome=='capa' else f'assets/imagens/{nome}.png')
 im=Image.open(origem).convert('RGBA');dimensoes[nome]=list(im.size)
 fundo=Image.new('RGB',im.size,'white');fundo.paste(im,mask=im.getchannel('A'))
 fundo.save(out/f'{nome}.jpg',quality=94)
(out/'dimensoes.json').write_text(json.dumps(dimensoes),encoding='utf-8')
print('Imagens locais convertidas para incorporação nos PDFs.')
