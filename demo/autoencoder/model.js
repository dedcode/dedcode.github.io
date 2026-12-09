(function(root){
'use strict';
function dense(input,weights,bias,activation){return bias.map((b,j)=>{let s=b;for(let i=0;i<input.length;i++)s+=input[i]*weights[i][j];return activation==='tanh'?Math.tanh(s):activation==='sigmoid'?1/(1+Math.exp(-s)):s;});}
function encode(pixels,model){return dense(dense(pixels,model[0],model[1],'tanh'),model[2],model[3]);}
function decode(z,model){return dense(dense(z,model[4],model[5],'tanh'),model[6],model[7],'sigmoid');}
function mse(a,b){return a.reduce((s,v,i)=>s+(v-b[i])**2,0)/a.length;}
function interpolate(a,b,t){return a.map((v,i)=>(1-t)*v+t*b[i]);}
const api={encode,decode,mse,interpolate};if(typeof module!=='undefined')module.exports=api;else root.AutoencoderModel=api;
})(typeof window!=='undefined'?window:this);
