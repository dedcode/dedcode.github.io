# How an autoencoder works

A standalone, dependency-free 4 → 2 → 4 teaching demo with three steps and an image application:

1. **Architecture:** four 2×2 grayscale pixels, one hidden layer with two neurons, and four reconstructed outputs. The target is the input itself.
2. **Forward computation:** change pixels and step through hidden activations, output activations, and MSE. Select a neuron to inspect its input values, weights, products, bias, weighted sum, and sigmoid. All 16 connection weights are labeled in this step. The encoder weight matrix is 4×2 and decoder weight matrix is 2×4: rows are source/input neurons and columns are destination/output neurons, matching the internal arrays. Vectors are rows: z = sigmoid(x W_E + b_E) and reconstructed x = sigmoid(z W_D + b_D). The numerical forward computation displays the input row, weight matrix, bias row, resulting pre-activation sums, and the elementwise sigmoid output. Results appear only when the corresponding forward-pass stage is reached. The selected neuron also shows its expanded dot product. Selecting a neuron highlights its incoming connections and the corresponding matrix column. Matrix entries use square cells; the matrices retain their mathematically required rectangular dimensions. A forward pass never updates weights.
3. **Training:** actual full-batch gradient descent on four patterns (left, right, top, bottom). One step uses all four patterns and simultaneously updates 16 weights and 6 biases. Inspect the previous value, gradient, and new value of any parameter. Playback performs ten training steps per tick. Reset restores the exact initial network. Current-input previews may be custom inputs; the loss chart always reports mean loss on the four fixed training patterns.

Both hidden and output activations are sigmoid. The loss is the mean squared error over four pixels, averaged across four patterns for training. Learning rate 3; deterministic initialization seed 17. Numbers are rounded for display, while calculations use full precision. The three small-network teaching steps use no pretrained weights or external dataset. No server inference or browser libraries are required.

Open index.html directly or serve this directory with `python3 -m http.server`. Run `node verify.cjs` to check all 22 analytic gradients against finite differences, forward-pass immutability, simultaneous gradient updates, reset reproducibility, and actual learning on every pattern.

The earlier handwritten-digit/latent-space version remains in Git history. This version deliberately focuses on architecture, arithmetic, and training rather than latent-space exploration.

## Images panel

The fourth tab applies the same one-hidden-layer idea to UCI 8×8 handwritten digits: 64 → k → 64, with k = 2, 4, 8, or 16. Both activations are sigmoid. It shows original pixels, encoded values, reconstruction, absolute pixel error, and mean squared reconstruction loss. The four models are separately pretrained and do not share parameters with the toy training exercise.

`image-model.js` performs the row-vector forward pass; `images.js` controls the panel. The 58 KB `image-data.js` contains weights, 80 examples, validation metrics, and numeric reference cases. `node verify-images.cjs` checks all architectures, numerical parity with NumPy, 320 reconstructions, digit coverage, and the validation-error trend.

To reproduce the assets, install NumPy and run `python train-images.py path/to/uci-archive.zip`. Seed 29, 1,001 epochs, Adam, pixel MSE; 3,823 training images and 1,797 validation images from separate writers. Weight snapshots are selected using validation reconstruction error, so these are model-selection metrics, not independent test estimates. Digit labels are used only to organize examples, never to train the autoencoders.

Data: E. Alpaydin and C. Kaynak (1998), Optical Recognition of Handwritten Digits, UCI Machine Learning Repository, https://doi.org/10.24432/C50P49, CC BY 4.0. Pixel counts are scaled from 0–16 to 0–1. Gallery examples span a range of distances from the mean digit image, and do not form a benchmark.
