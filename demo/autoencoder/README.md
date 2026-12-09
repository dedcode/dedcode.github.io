# Autoencoder Explorer

Static GitHub Pages demo: serve this directory with `python3 -m http.server`, or open `index.html` directly. No browser libraries, API keys, server inference, or build step are required. The bundled weights and examples load as ordinary scripts.

## Lessons

- **Compression:** choose a held-out handwritten digit or draw one; switch between bottlenecks of 2, 4, 8, and 16 real numbers. Compare the input, actual neural-network reconstruction, absolute pixel error, and MSE. Each size is independently trained, so per-image errors need not be monotonic. Counts compare representational dimensions, not storage bytes.
- **Latent space:** the actual output of the 2-dimensional encoder, with 600 validation samples. Drag/click the map or edit coordinates to decode any point. Interpolate between two encoded images. Map labels are used for display only. This is an ordinary autoencoder, not a VAE; empty regions need not produce meaningful digits.

## Model and reproducibility

Four dense neural autoencoders: 64 → 48 (tanh) → k (linear) → 48 (tanh) → 64 (sigmoid). Unsupervised pixel MSE, Adam, seed 73. Train on the original 3,823-image UCI training partition. Select weights by reconstruction error on the original 1,797-image validation partition (different writers). The gallery and latent map use that validation partition; reported validation error is model-selection error, not an independent test estimate. No digit labels are passed into gradient updates.

Download the UCI archive and run `python train.py path/to/archive.zip` with NumPy installed. `train.py` writes `data.js` and `metrics.json`. `model.js` implements the same forward pass in plain JavaScript. The asset includes a numerical reference case for parity checks.

Dataset: E. Alpaydin and C. Kaynak, *Optical Recognition of Handwritten Digits*, UCI Machine Learning Repository, https://doi.org/10.24432/C50P49, CC BY 4.0. Pixel counts (0–16) are normalized to [0,1]. Gallery samples are selected from a range of 2D-model reconstruction errors; they are not a representative benchmark. The 8×8 canvas is intentionally pixelated to expose the 64 input values.

Verification: `node verify.cjs` checks Python/JavaScript numerical agreement, all gallery/model combinations, interpolation endpoints, and the validation-error trend.
