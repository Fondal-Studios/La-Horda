from pathlib import Path
from PIL import Image
import hashlib, json
ROOT=Path(__file__).resolve().parent
INPUTS={
 'aurelia_alt1': ROOT.parent/'animation-source-vitral-36-v2.png',
 'aurelia_alt2': ROOT.parent/'animation-source-catedral-36-v2.png',
}
ROWS=['walk_down','walk_side','walk_up','attack_down','attack_side','attack_up','cast','ultimate','death']
manifest={'schema':1,'columns':4,'rows':9,'sets':{}}
for skin,src in INPUTS.items():
 im=Image.open(src).convert('RGBA')
 widths=[im.width//4 + (1 if i < im.width%4 else 0) for i in range(4)]
 heights=[im.height//9 + (1 if i < im.height%9 else 0) for i in range(9)]
 xs=[0]
 for w in widths: xs.append(xs[-1]+w)
 ys=[0]
 for h in heights: ys.append(ys[-1]+h)
 out=ROOT/'cells'/skin; out.mkdir(parents=True,exist_ok=True)
 items=[]
 recon=Image.new('RGBA',im.size,(0,0,0,0))
 for row,name in enumerate(ROWS):
  for col in range(4):
   idx=row*4+col
   box=(xs[col],ys[row],xs[col+1],ys[row+1])
   cell=im.crop(box)
   fn=f'{idx:02d}-{name}-{col}.png'; p=out/fn; cell.save(p,optimize=False)
   recon.paste(cell,(xs[col],ys[row]))
   a=cell.getchannel('A').histogram()
   items.append({'index':idx,'set':name,'phase':col,'file':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'alpha':{'transparent':a[0],'partial':sum(a[1:255]),'opaque':a[255]}})
 assert recon.tobytes()==im.tobytes()
 manifest['sets'][skin]={'source':src.name,'sourceSha256':hashlib.sha256(src.read_bytes()).hexdigest(),'sourceSize':list(im.size),'columnWidths':widths,'rowHeights':heights,'reconstructionExactRGBA':True,'cells':items}
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'skins':len(manifest['sets']),'cells':sum(len(x['cells']) for x in manifest['sets'].values()),'reconstructionExactRGBA':all(x['reconstructionExactRGBA'] for x in manifest['sets'].values())}))
