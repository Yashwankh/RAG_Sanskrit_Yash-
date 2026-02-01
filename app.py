import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from llama_cpp import Llama

# Paths
VECTOR_FOLDER = "vectorstore"
MODEL_PATH = os.path.join("models", os.listdir("models")[0])


# Load embedding model
print("Loading embedding model...")
embed_model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# Load FAISS index
print("Loading vector index...")
index = faiss.read_index(f"{VECTOR_FOLDER}/index.faiss")

# Load chunks
with open(f"{VECTOR_FOLDER}/chunks.txt", "r", encoding="utf-8") as f:
    chunks = f.readlines()

# Load LLM (CPU)
print("Loading LLM (CPU)...")
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=768,
    n_threads=2,
    verbose=False
)

def ask_question(query, top_k=2):
    # Embed query
    query_vec = embed_model.encode([query])
    
    # Search in FAISS
    distances, indices = index.search(np.array(query_vec), top_k)
    
    # Get relevant context
    context = ""
    for idx in indices[0]:
        context += chunks[idx][:500] + "\n"

    # Prompt (VERY IMPORTANT for small models)
    prompt = f"""
You are answering questions based ONLY on the given Sanskrit context.

Context:
{context}

Question:
{query}

Answer in simple Sanskrit.
If the answer is not present in the context, reply exactly:
सन्दर्भे उत्तरं न लभ्यते।
"""


    output = llm(prompt, max_tokens=120)
    return output["choices"][0]["text"]

# Interactive loop
print("\n🧠 Sanskrit RAG System Ready!")
print("Type your question (or type 'exit' to quit)\n")

while True:
    q = input("Question: ")
    if q.lower() == "exit":
        break
    answer = ask_question(q)
    print("\nAnswer:\n", answer)
    print("-" * 50)

