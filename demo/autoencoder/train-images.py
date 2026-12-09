"""Train one-hidden-layer digit autoencoders: pip install numpy; python train-images.py UCI.zip.
Data: https://doi.org/10.24432/C50P49 (CC BY 4.0). Labels are presentation-only.
"""
import io,json,sys,zipfile
from pathlib import Path
import numpy as np
base=Path(__file__).parent
with zipfile.ZipFile(sys.argv[1]) as archive:
    def read(name):
        key=next(k for k in archive.namelist() if k.endswith(name))
        return np.loadtxt(io.BytesIO(archive.read(key)),delimiter=',')
    train,valid=read('optdigits.tra'),read('optdigits.tes')
X=(train[:,:64]/16).astype('float32');V=(valid[:,:64]/16).astype('float32')
rng=np.random.default_rng(29)
def sigmoid(x): return 1/(1+np.exp(-np.clip(x,-30,30)))
def forward(x,p):
    h=sigmoid(x@p[0]+p[1]);y=sigmoid(h@p[2]+p[3]);return h,y
models={};metrics={}
for k in [2,4,8,16]:
    p=[rng.normal(0,.25,(64,k)).astype('float32'),np.zeros(k,dtype='float32'),rng.normal(0,.25,(k,64)).astype('float32'),np.zeros(64,dtype='float32')]
    m=[np.zeros_like(a) for a in p];v=[a.copy() for a in m];step=0;best=float('inf');best_p=None
    for epoch in range(1001):
        for batch in np.array_split(rng.permutation(len(X)),20):
            x=X[batch];h,y=forward(x,p);d2=2*(y-x)*y*(1-y)/(len(x)*64);d1=(d2@p[2].T)*h*(1-h)
            grads=[x.T@d1,d1.sum(0),h.T@d2,d2.sum(0)];step+=1
            for j,g in enumerate(grads):
                m[j]=.9*m[j]+.1*g;v[j]=.999*v[j]+.001*g*g
                rate=.006 if epoch<700 else .002
                p[j]-=rate*(m[j]/(1-.9**step))/(np.sqrt(v[j]/(1-.999**step))+1e-8)
        if epoch%20==0:
            error=float(np.mean((forward(V,p)[1]-V)**2))
            if error<best:best=error;best_p=[a.copy() for a in p]
            if epoch%200==0:print(k,epoch,round(error,6),flush=True)
    models[str(k)]=[a.astype('float64').round(6).tolist() for a in best_p]
    metrics[str(k)]=round(best,7)
samples=[]
for digit in range(10):
    ids=np.where(valid[:,64]==digit)[0]
    average=V[ids].mean(0);distance=((V[ids]-average)**2).mean(1)
    chosen=ids[np.argsort(distance)[np.linspace(5,len(ids)*.7,8).astype(int)]]
    for i in chosen:samples.append({'label':digit,'pixels':valid[i,:64].astype(int).tolist()})
ref_pixels=valid[0,:64].astype(int).tolist();reference={}
for k,weights in models.items():
    h,y=forward(V[:1],[np.asarray(a,dtype='float64') for a in weights]);reference[k]={'hidden':h[0].tolist(),'output':y[0].tolist()}
asset={'models':models,'samples':samples,'validationMSE':metrics,'reference':{'pixels':ref_pixels,'models':reference},'training':{'seed':29,'epochs':1001,'rows':len(X),'validationRows':len(V),'architecture':'64 → k → 64','activation':'sigmoid','loss':'mean squared pixel error','source':'https://doi.org/10.24432/C50P49'}}
(base/'image-data.js').write_text('window.AUTOENCODER_IMAGE_DATA='+json.dumps(asset,separators=(',',':'))+';\n')
print(metrics,flush=True)
