# How an autoencoder works

A standalone, dependency-free 4 → 2 → 4 teaching demo with three steps:

1. **Architecture:** four 2×2 grayscale pixels, one hidden layer with two neurons, and four reconstructed outputs. The target is the input itself.
2. **Forward computation:** change pixels and step through hidden activations, output activations, and MSE. Select a neuron to inspect its input values, weights, products, bias, weighted sum, and sigmoid. All 16 connection weights are labeled in this step. The encoder weight matrix is 4×2 and decoder weight matrix is 2×4: rows are source/input neurons and columns are destination/output neurons, matching the internal arrays. Vectors are rows: z = sigmoid(x W_E + b_E) and reconstructed x = sigmoid(z W_D + b_D). The numerical forward computation displays the input row, weight matrix, bias row, resulting pre-activation sums, and the elementwise sigmoid output. Results appear only when the corresponding forward-pass stage is reached. The selected neuron also shows its expanded dot product. Selecting a neuron highlights its incoming connections and the corresponding matrix column. Matrix entries use square cells; the matrices retain their mathematically required rectangular dimensions. A forward pass never updates weights.
3. **Training:** actual full-batch gradient descent on four patterns (left, right, top, bottom). One step uses all four patterns and simultaneously updates 16 weights and 6 biases. Inspect the previous value, gradient, and new value of any parameter. Playback performs ten training steps per tick. Reset restores the exact initial network. Current-input previews may be custom inputs; the loss chart always reports mean loss on the four fixed training patterns.

Both hidden and output activations are sigmoid. The loss is the mean squared error over four pixels, averaged across four patterns for training. Learning rate 3; deterministic initialization seed 17. Numbers are rounded for display, while calculations use full precision. No pretrained weights, datasets, server, or external libraries are used.

Open index.html directly or serve this directory with `python3 -m http.server`. Run `node verify.cjs` to check all 22 analytic gradients against finite differences, forward-pass immutability, simultaneous gradient updates, reset reproducibility, and actual learning on every pattern.

The earlier handwritten-digit/latent-space version remains in Git history. This version deliberately focuses on architecture, arithmetic, and training rather than latent-space exploration.
