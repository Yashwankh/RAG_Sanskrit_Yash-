import os
from sentence_transformers import SentenceTransformer
import faiss
from pypdf import PdfReader

DATA_FOLDER = "data"
VECTOR_FOLDER = "vectorstore"

print("Loading embedding model...")
model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

texts = []

# Read documents
for file in os.listdir(DATA_FOLDER):
    file_path = os.path.join(DATA_FOLDER, file)

    if file.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read().strip()
            if text:
                texts.append(text)

    elif file.endswith(".pdf"):
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                texts.append(page_text.strip())

if not texts:
    raise ValueError("❌ No text found in documents. Please check your files.")

print("Documents loaded.")

# Simple chunking
chunks = []
for text in texts:
    words = text.split()
    for i in range(0, len(words), 80):
        chunk = " ".join(words[i:i+80])
        if chunk.strip():
            chunks.append(chunk)

print(f"Total chunks created: {len(chunks)}")

if not chunks:
    raise ValueError("❌ No chunks created. Text may be empty or unreadable.")

# Create embeddings
embeddings = model.encode(chunks)

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

os.makedirs(VECTOR_FOLDER, exist_ok=True)
faiss.write_index(index, os.path.join(VECTOR_FOLDER, "index.faiss"))

# Save chunks
with open(os.path.join(VECTOR_FOLDER, "chunks.txt"), "w", encoding="utf-8") as f:
    for chunk in chunks:
        f.write(chunk + "\n")

print("✅ Vector index created successfully!")
