"""
🧩 Build Your Own LLM – Day 1: How ChatGPT Works (Interactive Demo)

This mini demo walks you through the simplified steps of how ChatGPT
processes text — from input to output — in a way that’s easy to follow.

It’s NOT a full LLM, but a teaching tool to visualize:
1. Tokenization
2. Embeddings (numerical meaning)
3. "Attention" (finding important words)
4. Output prediction (next-word idea)

Run this file, follow the printed output, and experiment with your own text!
"""

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

# -------------------------------------------------------------
# STEP 0 – Welcome Message
# -------------------------------------------------------------
print("\n🤖 Welcome to Day 1 – How ChatGPT Works (Simplified Flow)")
print("----------------------------------------------------------")
user_input = input("📝 Type a short sentence to analyze (or press Enter for default): ").strip()
if not user_input:
    user_input = "AI models learn from data to generate text."
print(f"\nYour Input: \"{user_input}\"\n")

# -------------------------------------------------------------
# STEP 1 – Tokenization
# -------------------------------------------------------------
print("🔹 STEP 1: TOKENIZATION")
tokens = user_input.split()
print(f"Tokens found ({len(tokens)}): {tokens}")
print("Think of tokens as 'Lego blocks' ChatGPT uses to build understanding.\n")

# -------------------------------------------------------------
# STEP 2 – Embeddings (Numeric Meaning)
# -------------------------------------------------------------
print("🔹 STEP 2: EMBEDDINGS (Numeric Meaning)")
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(tokens)
embedding_matrix = X.toarray()

print("Each token converted to a simple numeric vector:")
for word, vec in zip(vectorizer.get_feature_names_out(), embedding_matrix):
    print(f"  {word:<15} -> {vec}")

print("\nThese numbers represent word meanings in a simplified space.\n")

# -------------------------------------------------------------
# STEP 3 – Attention (Focus on Important Tokens)
# -------------------------------------------------------------
print("🔹 STEP 3: ATTENTION (Focus Mechanism)")
# Normalize embeddings to simulate attention weights
attention_weights = embedding_matrix / (np.linalg.norm(embedding_matrix, axis=1, keepdims=True) + 1e-8)

print("Normalized attention weights (how much focus each token gets):")
for i, token in enumerate(tokens):
    print(f"  {token:<15} -> {np.round(attention_weights[i], 3)}")
print("ChatGPT uses this idea to decide *which words matter most*.\n")

# -------------------------------------------------------------
# STEP 4 – Output (Predicted Response)
# -------------------------------------------------------------
print("🔹 STEP 4: OUTPUT (Prediction)")
fake_prediction = " ".join(tokens) + " ..."
print(f"Model might predict the next few words after your input, e.g.:")
print(f"💬 \"{fake_prediction}\"")
print("\n(Real GPT models predict token-by-token using probabilities.)")

# -------------------------------------------------------------
# END SUMMARY
# -------------------------------------------------------------
print("\n✅ Summary:")
print("1️⃣ Your text was split into tokens (the building blocks).")
print("2️⃣ Each token became a vector of numbers (its meaning).")
print("3️⃣ Attention showed which words were most relevant.")
print("4️⃣ Finally, a response was predicted step-by-step.\n")

print("💡 Try different inputs (short vs long sentences) to see how token counts change!")
print("----------------------------------------------------------")
print("End of Day 1 Demo 🚀")
