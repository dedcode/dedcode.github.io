"""Bundle untrained MNIST pixels: python prepare-mnist.py /path/to/mnist.npz.
Requires NumPy. No fitting is performed. MNIST, LeCun/Cortes, CC BY-SA 3.0.
"""
import base64,json,sys
from pathlib import Path
import numpy as np
rng=np.random.default_rng(44)
with np.load(sys.argv[1]) as d:
    def subset(split,count):
        images=d['x_'+split];labels=d['y_'+split]
        ids=np.concatenate([rng.choice(np.where(labels==k)[0],count,replace=False) for k in range(10)])
        return {'pixels':base64.b64encode(images[ids].astype('uint8').tobytes()).decode(),'labels':labels[ids].astype(int).tolist(),'sourceIndices':ids.tolist()}
    asset={'width':28,'height':28,'train':subset('train',50),'test':subset('test',5),'source':'https://keras.io/api/datasets/mnist/','seed':44}
Path(__file__).with_name('image-data.js').write_text('self.AUTOENCODER_IMAGE_DATA='+json.dumps(asset,separators=(',',':'))+';\n')
print('Bundled 500 training and 50 held-out 28×28 images; no weights.')
