<div align="center">
  <h1>🌟 Shikha-Bengali-Alpaca</h1>
  <p>A Large-Scale Bengali Instruction-Following Dataset for Fine-Tuning LLMs</p>
  
  [![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-Dataset-FFD21E)](https://huggingface.co/datasets/shuvo-halder/Shikha-Bengali-Alpaca)
  [![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)
  [![Examples](https://img.shields.io/badge/Examples-267%2C827-green)](https://huggingface.co/datasets/shuvo-halder/Shikha-Bengali-Alpaca)
</div>

---

## 📖 Overview

**Shikha-Bengali-Alpaca** (শিখা বাংলা আলপাকা) is a large-scale, high-quality Bengali instruction-tuning dataset.  
The word **"Shikha" (শিখা)** means *flame* or *learning*, symbolizing the spread of knowledge through AI in the Bengali language.

This upgraded version contains **267,827** carefully cleaned and deduplicated examples, making it one of the larger open Bengali instruction datasets available for fine-tuning LLMs.

## ✨ Key Features

- **267,827** high-quality instruction-response pairs
- Native Bengali context with proper syntax and semantics
- Standard **Alpaca format** (`instruction`, `input`, `output`)
- Cleaned, filtered, and deduplicated
- Ready for Supervised Fine-Tuning (SFT)
- Available on Hugging Face

## 📊 Dataset Statistics

| Split   | Examples |
|---------|----------|
| train   | 262,470  |
| test    | 5,357    |
| **Total**   | **267,827**  |

## 🚀 How to Use

### Installation

```bash
pip install datasets
```

### Load the Dataset

```python
from datasets import load_dataset

dataset = load_dataset("shuvo-halder/Shikha-Bengali-Alpaca")

# Print first example
print(dataset["train"][0])
```

## 📊 Dataset Structure

| Field        | Type   | Description                              |
|--------------|--------|------------------------------------------|
| `instruction` | string | The task or question in Bengali         |
| `input`       | string | Optional context (can be empty)         |
| `output`      | string | The expected response in Bengali        |

**Example:**

```json
{
  "instruction": "ক্লাউড কম্পিউটিং কী?",
  "input": "",
  "output": "ক্লাউড কম্পিউটিং হলো ইন্টারনেট ব্যবহার করে বিভিন্ন কম্পিউটিং পরিষেবা (যেমন সার্ভার, স্টোরেজ, ডাটাবেস, সফটওয়্যার) প্রদান করা।"
}
```

## 🎯 Intended Use Cases

- Fine-tuning LLMs (LLaMA, Mistral, Qwen, Gemma, etc.) for Bengali
- Building Bengali chatbots and conversational AI
- Instruction-following research in Bengali NLP
- Developing regional language AI applications

## 🤝 Contributing

Contributions are welcome! If you have high-quality Bengali instruction-output pairs, feel free to open a Pull Request.

## 👨‍💻 About the Author

**Shuvo Halder**  
*System Engineer | Cloud & SER Enthusiast | Open Source Contributor*

> *"Committed to evolution."*

- **GitHub:** [@shuvo-halder](https://github.com/shuvo-halder)
- **LinkedIn:** [Shuvo Halder](https://linkedin.com/in/shuvo-halder)
- **Hugging Face:** [@shuvo-halder](https://huggingface.co/shuvo-halder)

## 📜 License

This project is licensed under the **Apache 2.0** License.

---

**Dataset Link:** [https://huggingface.co/datasets/shuvo-halder/Shikha-Bengali-Alpaca](https://huggingface.co/datasets/shuvo-halder/Shikha-Bengali-Alpaca)
