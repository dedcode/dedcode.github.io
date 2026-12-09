// Run: node verify.cjs. No dependencies.
const assert=require('node:assert/strict'),M=require('./model.js');
const p=M.create(),g=M.gradients(p),eps=1e-5;
for(const key of ['w1','w2','b1','b2']){
 const positions=key[0]==='w'?p[key].flatMap((row,i)=>row.map((_,j)=>[i,j])):p[key].map((_,i)=>[i]);
 for(const pos of positions){const [i,j]=pos,original=j===undefined?p[key][i]:p[key][i][j];const set=v=>{if(j===undefined)p[key][i]=v;else p[key][i][j]=v;};set(original+eps);const plus=M.loss(p);set(original-eps);const minus=M.loss(p);set(original);const actual=j===undefined?g[key][i]:g[key][i][j];assert.ok(Math.abs((plus-minus)/(2*eps)-actual)<1e-8,`Gradient ${key}[${pos}]`);}
}
const snapshot=JSON.stringify(p),r=M.forward(p,M.patterns[0].x);assert.equal(JSON.stringify(p),snapshot,'Forward computation must not change weights');assert.equal(r.h.length,2);assert.equal(r.y.length,4);assert.ok(r.h.concat(r.y).every(v=>v>0&&v<1));
const before=M.loss(p),update=M.train(p);assert.equal(JSON.stringify(update.before),snapshot);assert.ok(update.loss<before);assert.ok(Math.abs(p.w1[0][0]-(update.before.w1[0][0]-3*update.gradients.w1[0][0]))<1e-12);
for(let i=0;i<999;i++)M.train(p);assert.ok(M.loss(p)<.003,'Small network learns all four patterns');for(const a of M.patterns)assert.ok(M.forward(p,a.x).loss<.004);
assert.deepEqual(M.create(),M.create(),'Reproducible reset');console.log('Passed: all 22 gradients, fixed forward-pass weights, exact update equation, reproducible reset, and four-pattern training.');
