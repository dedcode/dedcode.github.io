(function(root){
'use strict';
const patterns=[{name:'Left',x:[1,0,1,0]},{name:'Right',x:[0,1,0,1]},{name:'Top',x:[1,1,0,0]},{name:'Bottom',x:[0,0,1,1]}];
const sigmoid=t=>1/(1+Math.exp(-t));
function create(seed=17){let state=seed;const random=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return((state>>>0)/4294967296*2-1);};return{w1:Array.from({length:4},()=>Array.from({length:2},random)),b1:[0,0],w2:Array.from({length:2},()=>Array.from({length:4},random)),b2:[0,0,0,0]};}
function forward(p,x){const s1=p.b1.map((b,j)=>b+x.reduce((s,v,i)=>s+v*p.w1[i][j],0)),h=s1.map(sigmoid),s2=p.b2.map((b,j)=>b+h.reduce((s,v,i)=>s+v*p.w2[i][j],0)),y=s2.map(sigmoid),loss=y.reduce((s,v,i)=>s+(v-x[i])**2,0)/4;return{s1,h,s2,y,loss};}
function loss(p,data=patterns){return data.reduce((s,a)=>s+forward(p,a.x).loss,0)/data.length;}
function gradients(p,data=patterns){const g={w1:Array.from({length:4},()=>[0,0]),b1:[0,0],w2:Array.from({length:2},()=>[0,0,0,0]),b2:[0,0,0,0]};for(const {x}of data){const f=forward(p,x),d2=f.y.map((v,j)=>2*(v-x[j])/4*v*(1-v)),d1=f.h.map((v,i)=>d2.reduce((s,d,j)=>s+d*p.w2[i][j],0)*v*(1-v));for(let j=0;j<4;j++){g.b2[j]+=d2[j]/data.length;for(let i=0;i<2;i++)g.w2[i][j]+=f.h[i]*d2[j]/data.length;}for(let j=0;j<2;j++){g.b1[j]+=d1[j]/data.length;for(let i=0;i<4;i++)g.w1[i][j]+=x[i]*d1[j]/data.length;}}return g;}
function train(p,rate=3){const before=JSON.parse(JSON.stringify(p)),g=gradients(p);for(const key of ['w1','w2'])for(let i=0;i<p[key].length;i++)for(let j=0;j<p[key][i].length;j++)p[key][i][j]-=rate*g[key][i][j];for(const key of ['b1','b2'])for(let i=0;i<p[key].length;i++)p[key][i]-=rate*g[key][i];return{before,gradients:g,rate,loss:loss(p)};}
const api={patterns,create,forward,loss,gradients,train,sigmoid};if(typeof module!=='undefined')module.exports=api;else root.AutoencoderModel=api;
})(typeof window!=='undefined'?window:this);
