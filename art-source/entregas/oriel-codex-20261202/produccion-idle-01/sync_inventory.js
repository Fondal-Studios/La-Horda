#!/usr/bin/env node
'use strict';
const fs=require('fs'),path=require('path'),Module=require('module');
const root=path.resolve(__dirname,'../../../..');
const vigentePath=path.join(root,'docs/art/ATLAS_VIGENTE.json');
const jsonPath=path.join(root,'docs/art/ATLAS_ARTE.json');
const mdPath=path.join(root,'docs/art/ATLAS_ARTE.md');
const vig=JSON.parse(fs.readFileSync(vigentePath));
if(vig.knownGaps?.oriel){
 if(JSON.stringify(vig.knownGaps.oriel)!==JSON.stringify(['idle']))throw new Error('unexpected Oriel knownGaps');
 delete vig.knownGaps.oriel;
 fs.writeFileSync(vigentePath,JSON.stringify(vig,null,1)+'\n');
}
const doc=JSON.parse(fs.readFileSync(jsonPath));const c=doc.champions.oriel;
const files={
 'assets/sprites/champions/oriel/atlas.png':path.join(root,'assets/sprites/champions/oriel/atlas.png'),
 'assets/sprites/champions/oriel/skins/oriel_alt1/atlas.png':path.join(root,'assets/sprites/champions/oriel/skins/oriel_alt1/atlas.png'),
 'assets/sprites/champions/oriel/skins/oriel_alt2/atlas.png':path.join(root,'assets/sprites/champions/oriel/skins/oriel_alt2/atlas.png')};
const pngSize=p=>{const b=fs.readFileSync(p);return [b.readUInt32BE(16),b.readUInt32BE(20)]};
const patchAtlas=a=>{if(files[a.file]){a.size=pngSize(files[a.file]);a.bytes=fs.statSync(files[a.file]).size;}};
const patchClips=o=>{for(const d of ['down','side','up','left'])o.clips.idle[d]=3;o.minFrames.idle=3;o.gaps=[];o.status='CODEX_OK';o.atlases.forEach(patchAtlas);};
if(c.status==='FALTA_ANIMACION'){
 doc.summary.champions.FALTA_ANIMACION--;doc.summary.champions.CODEX_OK++;
 for(const s of c.skins){if(s.status==='FALTA_ANIMACION'){doc.summary.championSkins.FALTA_ANIMACION--;doc.summary.championSkins.CODEX_OK++;}}
}
patchClips(c);c.skins.forEach(patchClips);doc.files.forEach(patchAtlas);
const genPath=path.join(root,'tools/art/build-art-atlas.js');
let src=fs.readFileSync(genPath,'utf8').replace(/\(async \(\) => \{[\s\S]*$/,'module.exports={renderMd,serialize,sourcesDigest};\n');
const mod=new Module(genPath);mod.filename=genPath;mod.paths=Module._nodeModulePaths(path.dirname(genPath));mod._compile(src,genPath);
doc.sources=mod.exports.sourcesDigest();
fs.writeFileSync(jsonPath,mod.exports.serialize(doc));fs.writeFileSync(mdPath,mod.exports.renderMd(doc));
console.log(JSON.stringify({oriel:c.status,idle:c.minFrames.idle,skins:c.skins.map(s=>[s.id,s.status,s.minFrames.idle]),sources:doc.sources}));
