// Run with node verify.cjs. No dependencies.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path'),M=require('./model.js');
const context={window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'data.js'),'utf8'),context);
const D=context.window.AUTOENCODER_DATA,x=Array.from(D.reference.pixels,v=>v/16),z=M.encode(x,D.models['2']),y=M.decode(z,D.models['2']);
assert.ok(Math.max(...z.map((v,i)=>Math.abs(v-D.reference.z[i])))<1e-5,'Python/JS encoder parity');
assert.ok(Math.max(...y.map((v,i)=>Math.abs(v-D.reference.reconstruction[i])))<1e-5,'Python/JS decoder parity');
for(const [k,model]of Object.entries(D.models))for(const sample of D.samples){const pixels=Array.from(sample.pixels,v=>v/16),code=M.encode(pixels,model),output=M.decode(code,model);assert.equal(code.length,Number(k));assert.equal(output.length,64);assert.ok(output.every(v=>Number.isFinite(v)&&v>=0&&v<=1));}
for(const sample of D.samples){const actual=M.encode(Array.from(sample.pixels,v=>v/16),D.models['2']);assert.ok(Math.max(...actual.map((v,i)=>Math.abs(v-sample.z[i])))<2e-5,'Gallery/map coordinates match encoder');}
assert.deepEqual(M.interpolate([0,2],[4,6],.5),[2,4]);
assert.deepEqual(M.interpolate([0,2],[4,6],0),[0,2]);
assert.deepEqual(M.interpolate([0,2],[4,6],1),[4,6]);
assert.ok(D.metrics['16'].validationMSE<D.metrics['8'].validationMSE&&D.metrics['8'].validationMSE<D.metrics['4'].validationMSE&&D.metrics['4'].validationMSE<D.metrics['2'].validationMSE,'Validation capacity comparison');
console.log('Passed: Python/JS parity, 320 sample/model combinations, latent alignment, interpolation endpoints, and validation capacity trend.');
