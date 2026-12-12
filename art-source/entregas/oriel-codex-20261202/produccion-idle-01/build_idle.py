#!/usr/bin/env python3
from PIL import Image, ImageDraw
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[3]
SETS={'oriel':(ROOT/'sources/oriel-before.png',PROJECT/'assets/sprites/champions/oriel/atlas.png'),'oriel_alt1':(ROOT/'sources/oriel_alt1-before.png',PROJECT/'assets/sprites/champions/oriel/skins/oriel_alt1/atlas.png'),'oriel_alt2':(ROOT/'sources/oriel_alt2-before.png',PROJECT/'assets/sprites/champions/oriel/skins/oriel_alt2/atlas.png')}
W=H=112
REGIONS={0:[(12,64,27,91),(82,64,97,91)],4:[(14,64,30,91)],8:[(14,64,30,91),(82,64,98,91)]}
SHIFTS={36:(0,[-1,1]),37:(0,[1,-1]),38:(4,[-1]),39:(4,[1]),40:(8,[-1,1]),41:(8,[1,-1])}
def frame(im,n):
 x=(n%4)*W;y=(n//4)*H;return im.crop((x,y,x+W,y+H))
def variant(src,regions,dys):
 out=src.copy()
 for box,dy in zip(regions,dys):
  patch=src.crop(box);out.paste((0,0,0,0),box);out.alpha_composite(patch,(box[0],box[1]+dy))
 return out
report={'schema':1,'reference':'assets/ui/codex/champions/oriel.png','method':'integer translation of detached authored fracture rings; no resampling/filter','sets':{}}
for name,(inp,outp) in SETS.items():
 im=Image.open(inp).convert('RGBA');assert im.size==(448,1008)
 out=Image.new('RGBA',(448,1232));out.paste(im,(0,0))
 for dest,(source,dys) in SHIFTS.items(): out.alpha_composite(variant(frame(im,source),REGIONS[source],dys),((dest%4)*W,(dest//4)*H))
 outp.parent.mkdir(parents=True,exist_ok=True);out.save(outp,optimize=True)
 assert set(out.getchannel('A').getdata())<={0,255}
 for i in range(36):assert frame(out,i).tobytes()==frame(im,i).tobytes()
 ids=[0,36,37,4,38,39,8,40,41]; hashes=[hashlib.sha256(frame(out,i).tobytes()).hexdigest() for i in ids]
 assert all(len(set(hashes[i:i+3]))==3 for i in (0,3,6))
 report['sets'][name]={'inputSha256':hashlib.sha256(inp.read_bytes()).hexdigest(),'outputSha256':hashlib.sha256(outp.read_bytes()).hexdigest(),'size':list(out.size),'alpha':[0,255],'preservedCells':'0-35 exact RGBA','idleCells':ids,'idlePoseSha256':hashes}
(ROOT/'BUILD_RESULT.json').write_text(json.dumps(report,indent=2)+'\n')
# review sheet
sheet=Image.new('RGBA',(9*128,3*144),(24,20,27,255));d=ImageDraw.Draw(sheet)
for row,(name,(_,outp)) in enumerate(SETS.items()):
 im=Image.open(outp).convert('RGBA');d.text((6,row*144+4),name,fill=(255,240,220,255))
 for col,i in enumerate([0,36,37,4,38,39,8,40,41]):sheet.alpha_composite(frame(im,i),(col*128+8,row*144+24))
sheet.save(ROOT/'review-idle-cycle.png',optimize=True)
