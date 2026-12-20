"""Monta folhas de contato das páginas já renderizadas. Requer Pillow."""
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1];v=ROOT/'validacao'
for prefix in ['oficina','guia','caderno']:
 files=sorted(v.glob(prefix+'-[0-9][0-9][0-9].png'))
 for start in range(0,len(files),12):
  batch=files[start:start+12];sheet=Image.new('RGB',(1600,3*590),'#dfe3eb')
  for k,f in enumerate(batch):
   im=Image.open(f).convert('RGB');im.thumbnail((390,555));x=(k%4)*400+(400-im.width)//2;y=(k//4)*590+24
   sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text(((k%4)*400+8,(k//4)*590+6),f.name,fill='black')
  sheet.save(v/f'{prefix}-contato-{start//12+1}.jpg',quality=94)
 print(prefix,len(files),'páginas em folhas de contato')
