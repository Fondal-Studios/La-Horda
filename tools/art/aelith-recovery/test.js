'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const {createCanvas,loadImage}=require('@napi-rs/canvas');
const R=require('./runtime');
async function fixture(){const old=R.baseline(),image=await loadImage(path.join(R.ROOT,old.src)),candidate=createCanvas(448,1120),g=candidate.getContext('2d');g.drawImage(image,0,0);for(let i=0;i<4;i++){g.fillStyle=['red','green','blue','yellow'][i];g.fillRect(i*112+40,1040,32,60);}const meta=structuredClone(old.meta);meta.sets.cast_up=[36,37,38,39];return {old,image,candidate,meta};}
test('finite runtime cast selects four appended cells then idle; fixture is not generated art',async()=>{const f=await fixture(),h=R.harness(f.candidate,f.meta);assert.deepEqual(R.sequence(h),[36,37,38,39,8]);assert.deepEqual(R.pixels(f.candidate,448,1008),R.pixels(f.image));});
test('non-up casts and explicit skin routing preserve originals',async()=>{const f=await fixture(),h=R.harness(f.candidate,f.meta),old=R.harness(f.image,f.old.meta);for(const dir of [{fx:0,fy:1},{fx:1,fy:0},{fx:-1,fy:0}])assert.deepEqual(R.sequence(h,dir),R.sequence(old,dir));h.sandbox.CHAMP_PACK.fixture_skin=h.pack(f.image,f.old.meta);assert.deepEqual(R.sequence(h,{testSkin:{packs:{aelith:'fixture_skin'}}}),[24,25,26,27,8]);h.sandbox.CHAMP_PACK.fixture_skin.ready=false;assert.deepEqual(R.sequence(h,{testSkin:{packs:{aelith:'fixture_skin'}}}),[36,37,38,39,8]);});
test('ultimate and missing cast marker do not select appended cast cells',async()=>{const f=await fixture(),h=R.harness(f.candidate,f.meta),old=R.harness(f.image,f.old.meta);assert.deepEqual(R.sequence(h,{portCastState:'ultimate'}),R.sequence(old,{portCastState:'ultimate'}));assert.notEqual(h.draw(R.hero({_packCastUntil:0}),0).cell,36);});
test('finite host marker establishes local expiry and permits recast',async()=>{const f=await fixture(),h=R.harness(f.candidate,f.meta),actor=R.hero();assert.equal(h.draw(actor,10000).cell,36);assert.equal(actor._pcuLocal,10420);actor.attackAnim=105;assert.equal(h.draw(actor,10315).cell,39);actor.attackAnim=0;assert.equal(h.draw(actor,10420).cell,8);actor.attackAnim=420;actor._packCastUntil++;assert.equal(h.draw(actor,10500).cell,36);assert.equal(actor._pcuLocal,10920);});
test('missing renderer function and traversal fail closed',()=>{assert.throws(()=>R.extract('','drawChampPack'));assert.throws(()=>R.inside(R.ROOT,'/etc/passwd'));});
test('actual installed candidate preserves original pixels, exact registry and provenance',async()=>{const result=await R.verify();assert.equal(result.original36PixelExact,true);assert.equal(result.approved,false);assert.equal(result.browserTest,false);});
test('candidate verifier rejects tampered source/candidate/registry and unrelated clip edits',async()=>{const os=require('node:os'),root=fs.mkdtempSync(path.join(os.tmpdir(),'aelith-gate-')),m=JSON.parse(fs.readFileSync(path.join(R.ROOT,'art-source/aelith-recovery-20261102/manifest.json')));try{for(const rel of ['js/champions/ascension/art.js',m.source.path,m.reference.path,m.candidate.path]){const dst=path.join(root,rel);fs.mkdirSync(path.dirname(dst),{recursive:true});fs.copyFileSync(path.join(R.ROOT,rel),dst);}const target=path.join(root,'art-source/aelith-recovery-20261102/manifest.json');fs.mkdirSync(path.dirname(target),{recursive:true});for(const change of [x=>x.source.sha256='0'.repeat(64),x=>x.candidate.sha256='0'.repeat(64),x=>x.registry.sha256='0'.repeat(64),x=>x.originalLiteral+=' ',x=>x.candidate.meta.sets.cast_down=[36],x=>x.source.path='/etc/passwd']){const altered=structuredClone(m);change(altered);fs.writeFileSync(target,JSON.stringify(altered));await assert.rejects(R.verify(root));}}finally{fs.rmSync(root,{recursive:true,force:true});}});
test('contact sheet freezes each frame instead of aliasing mutable render canvas',async()=>{const os=require('node:os'),out=fs.mkdtempSync(path.join(os.tmpdir(),'aelith-capture-'));try{await R.capture(out);const contact=await loadImage(path.join(out,'contact.png'));for(const [row,label] of [[0,'original'],[1,'candidate']])for(let i=0;i<7;i++){const cell=createCanvas(320,320);cell.getContext('2d').drawImage(contact,i*320,row*320,320,320,0,0,320,320);assert.deepEqual(R.pixels(cell),R.pixels(await loadImage(path.join(out,label+'-'+i+'.png'))));}}finally{fs.rmSync(out,{recursive:true,force:true});}});

test('asset readiness polls timers when diagnostic game RAF is paused',async()=>{
 const {waitForAssets}=require('./browser');const seen=[];
 const page={waitForFunction:async(fn,arg,options)=>{seen.push(options);assert.equal(options.polling,50);assert.equal(options.timeout,120000);},evaluate:async()=>{}};
 await waitForAssets(page);assert.equal(seen.length,2);
});

test('mip diagnostic uses a real downsample scale rather than flag-only coverage',()=>{
 const {RENDER_SETTINGS}=require('./browser');const effectiveScale=drawScale=>26*2.7*(drawScale/2)/70;
 assert.ok(effectiveScale(RENDER_SETTINGS.mip.drawScale)<0.7);
 assert.ok(effectiveScale(RENDER_SETTINGS.normal.drawScale)>=0.7);
 assert.equal(RENDER_SETTINGS.glow.drawScale,2);assert.equal(RENDER_SETTINGS.skin.drawScale,2);
});
