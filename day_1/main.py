# Day 1 – How ChatGPT Works (System Overview)

"""
This script demonstrates a very simplified flow of how an input
goes through tokenization, embeddings, and a dummy "attention" step
to produce an output.
"""

from sklearn.feature_extraction.text import CountVectorizer
import numpy as np

# Step 1 – Input
text = "Hello world, this is Day 1 of my LLM journey!"
print(f"Input: {text}")

# Step 2 – Tokenization
tokens = text.split()
print(f"Tokens: {tokens}")

# Step 3 – Embeddings (simple bag-of-words as placeholder)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(tokens)
embeddings = X.toarray()
print(f"Embeddings shape: {embeddings.shape}")

# Step 4 – Dummy Attention (normalize embeddings)
attention = embeddings / (np.linalg.norm(embeddings, axis=1, keepdims=True) + 1e-8)
print("Attention weights (simplified):")
print(attention)

# Step 5 – Output (toy prediction)
output = " ".join(tokens) + " 🤖"
print(f"Predicted Output: {output}")
