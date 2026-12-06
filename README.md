# ShakespeareLLM

A character-level language model built from scratch using Python and PyTorch, based on the principles of transformer-based language models.

The project explores the fundamental architecture behind GPT models, from tokenization and embeddings to self-attention and transformer blocks.

## Overview

ShakespeareLLM is an educational implementation of a small GPT-style language model trained on Shakespeare's writings.

The objective is to understand how language models process text, learn statistical patterns, and generate new sequences through neural networks.

## Technical Stack

- **Language:** Python
- **Deep Learning:** PyTorch
- **Numerical Computing:** NumPy
- **Dataset:** Shakespeare's Complete Works
- **Architecture:** Transformer / GPT

## Core Concepts

- Character-level tokenization
- Vocabulary construction
- Encoder and decoder concepts
- Token embeddings
- Positional embeddings
- Self-attention mechanisms
- Multi-head attention
- Feed-forward neural networks
- Residual connections
- Layer normalization
- Autoregressive text generation
- Model training and optimization

## Project Structure

```text
ShakespeareLLM/
│
├── input.txt
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

The structure will evolve as additional model components are implemented.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/yashsahare05/shakespeareLLM.git
cd shakespeareLLM
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install torch numpy matplotlib
```

### 4. Run the project

```bash
python main.py
```

Ensure that `input.txt` is present in the project directory.

## Development Roadmap

- [x] Load and process Shakespeare dataset
- [x] Extract unique characters
- [x] Construct vocabulary
- [ ] Implement character-level encoder and decoder
- [ ] Implement training and validation datasets
- [ ] Build a Bigram Language Model
- [ ] Implement self-attention
- [ ] Implement multi-head attention
- [ ] Build transformer blocks
- [ ] Train a GPT-style model
- [ ] Generate Shakespeare-style text
- [ ] Evaluate model performance

## Learning Resources

- [Let's build GPT from scratch — Andrej Karpathy](https://www.youtube.com/watch?v=kCc8FmEb1nY)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)

## Hardware

Initial development and experimentation are performed on a CPU-based system. Larger experiments may require GPU acceleration.

## Objective

Build a functional understanding of transformer-based language models by implementing their core components from scratch.

---

**Author:** Yash Sahare

**GitHub:** [@yashsahare05](https://github.com/yashsahare05)

**Project:** ShakespeareLLM