# 🧠 Build Your Own LLM – Day 1: How ChatGPT Works

Welcome to **Day 1** of my 30-day journey into building an LLM from scratch!  
This repository will evolve daily with **new learnings, code, and resources**, designed to make advanced AI concepts easy, visual, and practical.

---

## 📖 Today’s Topic: System Overview – How ChatGPT Works

When you type something into ChatGPT, here’s what happens:

1. **Input (Your Text)**  
   Your sentence is split into smaller chunks called *tokens*.

2. **Tokenization**  
   Words and sub-words are converted into tokens (numerical IDs).

3. **Embeddings**  
   Tokens are turned into dense vectors (mathematical representations of meaning).

4. **Attention Mechanism**  
   The model looks at relationships between tokens to figure out context.

5. **Output (Prediction)**  
   The model predicts the most likely next word step by step.

✨ This flow transforms raw text → meaning → intelligent response.

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/llm-journey.git
cd llm-journey/day1_chatgpt_flow
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the example

```bash
python main.py
```

---

## 🖼️ Visual Overview

Here’s the high-level process we’re exploring today:

```
User Input → Tokenization → Embeddings → Attention → Output
```

*(See assets/ for diagrams)*

---

## 📊 Example Run

```bash
Input: "Hello World"
Tokens: ['Hello', 'World']
Embeddings shape: (2, 8)
Predicted Output: "Hello World!"
```

---

## 📚 Resources

* [📝 Attention is All You Need](https://arxiv.org/abs/1706.03762)
* [📖 The Illustrated Transformer](http://jalammar.github.io/illustrated-transformer/)
* [🔗 Hugging Face Tokenizers](https://huggingface.co/docs/tokenizers/index)

---

## 🔜 Up Next (Day 2)

**Tokenization** – Learn how GPT “reads” text & build a custom tokenizer 🧩

---

## 🤝 Contribute

Got ideas or improvements? Open an issue or PR — let’s learn together!

---

👉 This script is **super simplified** so beginners can “see the flow” without diving deep into PyTorch yet. (On Day 6–8, when you introduce Transformers, you’ll replace this with real attention).

---
