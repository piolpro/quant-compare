# quant-compare

Compare GGUF quantization files by size, tensor mix, estimated memory and measured local inference results.

![CI](https://github.com/piolpro/quant-compare/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`quant-compare` helps choose a quantization using evidence instead of folklore. It compares file sizes, implied bits per weight and optional benchmark JSON outputs in a direct table.

## Features

- Infers quantization family from GGUF filenames
- Compares artifact size and estimated bits per weight
- Merges optional local benchmark throughput results
- Markdown and JSON output
- No machine-learning dependencies

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
quant-compare files model-q4_k_m.gguf model-q5_k_m.gguf model-q8_0.gguf
quant-compare compare --results q4.json q5.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
