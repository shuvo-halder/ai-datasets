<div align="center">
  <h1>🧠 AI Datasets</h1>
  <p>A collection of curated and high-quality datasets for training and fine-tuning AI models</p>
  
  [![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-Datasets-FFD21E)](https://huggingface.co/shuvo-halder)
  [![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)
</div>

---

## 📖 Introduction

Welcome to the **AI Datasets** repository. This repository contains carefully curated datasets designed for fine-tuning Large Language Models (LLMs) and building AI applications.

Each dataset is cleaned, formatted, and ready for use with popular frameworks like Hugging Face Transformers, Unsloth, and Axolotl.

## 📂 Available Datasets

| Dataset | Language | Size | Format | Hugging Face |
|---------|----------|------|--------|--------------|
| **Prompt Enhancer** | English | ~67.9k | Alpaca | [Link](https://huggingface.co/datasets/shuvo-halder/prompt-enhancer) |
| **Shikha Bengali Alpaca** | Bengali | ~267.8k | Alpaca | [Link](https://huggingface.co/datasets/shuvo-halder/Shikha-Bengali-Alpaca) |

> More datasets will be added soon.

## 🚀 How to Use

```python
from datasets import load_dataset

# Load any dataset
dataset = load_dataset("shuvo-halder/prompt-enhancer")
# or
dataset = load_dataset("shuvo-halder/Shikha-Bengali-Alpaca")

print(dataset["train"][0])
```

## 🤝 Contributing

Contributions are welcome! If you have high-quality datasets or improvements, feel free to open a Pull Request.

## 👨‍💻 Author

**Shuvo Halder**  
System Engineer | Cloud & DevOps Enthusiast | Open Source Contributor

- **GitHub:** [@shuvo-halder](https://github.com/shuvo-halder)
- **Hugging Face:** [@shuvo-halder](https://huggingface.co/shuvo-halder)
- **LinkedIn:** [Shuvo Halder](https://linkedin.com/in/shuvo-halder)

## 📜 License

This repository is licensed under the **Apache 2.0** License.

---

⭐ If you find this useful, consider starring the repository!
