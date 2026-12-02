#!/usr/bin/env python3
from PIL import Image
from pathlib import Path
import hashlib, json
ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[3]
W=H=112
sets={
 'oriel':(ROOT/'sources/oriel-before.png',PROJECT/'assets/sprites/champions/oriel/atlas.png'),
 'oriel_alt1':(ROOT/'sources/oriel_alt1-before.png',PROJECT/'assets/sprites/champions/oriel/skins/oriel_alt1/atlas.png'),
 'oriel_alt2':(ROOT/'sources/oriel_alt2-before.png',PROJECT/'assets/sprites/champions/oriel/skins/oriel_alt2/atlas.png')}
refs={36:0,37:0,38:4,39:4,40:8,41:8}
regions={0:[(12,63,27,92),(82,63,97,92)],4:[(14,63,30,92)],8:[(14,63,30,92),(82,63,98,92)]}
def frame(im,n):
 return im.crop(((n%4)*W,(n//4)*H,(n%4+1)*W,(n//4+1)*H))
def inside(x,y,boxes): return any(a<=x<c and b<=y<d for a,b,c,d in boxes)
out={'schema':1,'result':'PASS','sets':{}}
for name,(before_path,after_path) in sets.items():
 before=Image.open(before_path).convert('RGBA'); after=Image.open(after_path).convert('RGBA')
 assert before.size==(448,1008) and after.size==(448,1232)
 assert set(after.getchannel('A').getdata())=={0,255}
 preserved=[]
 for i in range(36):
  ok=frame(before,i).tobytes()==frame(after,i).tobytes(); assert ok; preserved.append(ok)
 checks=[]
 for dst,src in refs.items():
  a=frame(before,src); b=frame(after,dst)
  changed=[]
  for y in range(H):
   for x in range(W):
    if a.getpixel((x,y))!=b.getpixel((x,y)): changed.append((x,y))
  assert changed and all(inside(x,y,regions[src]) for x,y in changed)
  alpha=b.getchannel('A')
  edge=sum(1 for x in range(W) for y in (0,H-1) if alpha.getpixel((x,y)))+sum(1 for y in range(1,H-1) for x in (0,W-1) if alpha.getpixel((x,y)))
  assert edge==0
  checks.append({'destination':dst,'source':src,'changedPixels':len(changed),'changedOnlyInsideRingRegions':True,'opaqueEdgePixels':0,'rgbaSha256':hashlib.sha256(b.tobytes()).hexdigest()})
 out['sets'][name]={'preservedCells0To35':all(preserved),'binaryAlpha':True,'newFrames':checks}
(ROOT/'VERIFY_RESULT.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
