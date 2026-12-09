(function(root){
'use strict';
function dense(x,w,b){return b.map((bias,j)=>{let s=bias;for(let i=0;i<x.length;i++)s+=x[i]*w[i][j];return 1/(1+Math.exp(-s));});}
function forward(x,p){const h=dense(x,p[0],p[1]),y=dense(h,p[2],p[3]);return{h,y,loss:y.reduce((s,v,i)=>s+(v-x[i])**2,0)/x.length};}
const api={forward};if(typeof module!=='undefined')module.exports=api;else root.ImageAutoencoder=api;
})(typeof window!=='undefined'?window:this);
