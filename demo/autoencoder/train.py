"""Reproduce browser models: pip install numpy; python train.py /path/to/uci.zip.
Dataset: https://doi.org/10.24432/C50P49 (CC BY 4.0).
Only pixels enter training; digit labels are used for gallery/map presentation.
"""
import json, sys, zipfile, io
from pathlib import Path
import numpy as np
BASE = Path(__file__).parent
rng = np.random.default_rng(73)
with zipfile.ZipFile(sys.argv[1]) as archive:
    def read(name):
        key = next(k for k in archive.namelist() if k.endswith(name))
        return np.loadtxt(io.BytesIO(archive.read(key)), delimiter=',')
    train, valid = read('optdigits.tra'), read('optdigits.tes')
X, V = (train[:, :64]/16).astype('float32'), (valid[:, :64]/16).astype('float32')
labels = valid[:, 64].astype(int)

def forward(x, p):
    h = np.tanh(x@p[0]+p[1]); z=h@p[2]+p[3]
    d=np.tanh(z@p[4]+p[5]); y=1/(1+np.exp(-np.clip(d@p[6]+p[7],-30,30)))
    return h,z,d,y
models={}; metrics={}
for k in [2,4,8,16]:
    sizes=[64,48,k,48,64]
    p=[]
    for a,b in zip(sizes[:-1],sizes[1:]):
        p.extend([rng.normal(0,np.sqrt(2/(a+b)),(a,b)).astype('float32'),np.zeros(b,dtype='float32')])
    m=[np.zeros_like(a) for a in p]; v=[a.copy() for a in m]
    best=float('inf'); best_p=None; step=0
    for epoch in range(601):
        for batch in np.array_split(rng.permutation(len(X)),16):
            x=X[batch]; h,z,d,y=forward(x,p)
            dy=2*(y-x)*y*(1-y)/(len(x)*64)
            gd=d.T@dy; bd=dy.sum(0)
            dd=(dy@p[6].T)*(1-d*d)
            gz=z.T@dd; bz=dd.sum(0)
            dz=dd@p[4].T
            gh=h.T@dz; bh=dz.sum(0)
            dh=(dz@p[2].T)*(1-h*h)
            gx=x.T@dh; bx=dh.sum(0)
            grads=[gx,bx,gh,bh,gz,bz,gd,bd]; step+=1
            for j,g in enumerate(grads):
                if j%2==0: g=g+1e-6*p[j]
                m[j]=.9*m[j]+.1*g; v[j]=.999*v[j]+.001*g*g
                rate=.003 if epoch<400 else .001
                p[j]-=rate*(m[j]/(1-.9**step))/(np.sqrt(v[j]/(1-.999**step))+1e-8)
        if epoch%10==0:
            loss=float(np.mean((forward(V,p)[3]-V)**2))
            if loss<best: best=loss;best_p=[a.copy() for a in p]
            if epoch%100==0: print(k,epoch,round(loss,6),flush=True)
    p=best_p; metrics[str(k)]={'validationMSE':round(best,7),'architecture':sizes}
    models[str(k)]=[np.round(a,6).tolist() for a in p]
# Presentation-only labels: no class labels were used above.
p2=[np.array(a,dtype='float32') for a in models['2']]
_,encoded,_,reconstructed=forward(V,p2)
error=((reconstructed-V)**2).mean(1)
samples=[]; map_points=[]
for digit in range(10):
    ids=np.where(labels==digit)[0]
    ordered=ids[np.argsort(error[ids])]
    for j in np.linspace(.15,.8,8):
        idx=int(ordered[round(j*(len(ordered)-1))])
        samples.append({'label':digit,'pixels':valid[idx,:64].astype(int).tolist(),'z':np.round(encoded[idx],5).tolist()})
    for idx in ids[np.linspace(0,len(ids)-1,60).astype(int)]:
        map_points.append({'label':digit,'z':np.round(encoded[idx],5).tolist()})
# JS reference case for export parity verification.
ref=forward(V[:1],p2)
asset={'models':models,'metrics':metrics,'samples':samples,'mapPoints':map_points,
       'reference':{'pixels':valid[0,:64].astype(int).tolist(),'z':ref[1][0].tolist(),'reconstruction':ref[3][0].tolist()},
       'training':{'rows':len(X),'validationRows':len(V),'seed':73,'epochs':601,'loss':'mean squared pixel error','source':'https://doi.org/10.24432/C50P49'}}
(BASE/'data.js').write_text('window.AUTOENCODER_DATA='+json.dumps(asset,separators=(',',':'))+';\n')
(BASE/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
print(metrics,flush=True)
