# Sanskrit Document Retrieval-Augmented Generation (RAG) System

## Project Overview
This project implements an **end-to-end Retrieval-Augmented Generation (RAG) system**
for answering questions based on **Sanskrit documents**.

The system is designed to run **entirely on CPU**, making it suitable for
**low-resource environments (< 4 GB RAM)**.

---

## Objectives
- Ingest Sanskrit documents (.txt / .pdf)
- Preprocess and chunk the documents
- Index the text using vector embeddings
- Retrieve relevant context for a given query
- Generate answers using a CPU-based Large Language Model (LLM)

---

## System Architecture
1. Sanskrit documents are loaded from the `data/` directory  
2. Text is chunked into small segments  
3. Each chunk is converted into embeddings using a multilingual model  
4. FAISS is used for vector-based similarity search  
5. A quantized TinyLLaMA model generates answers using retrieved context  

---

## Folder Structure
RAG_Sanskrit_Yash/
├── app.py
├── ingest.py
├── requirements.txt
├── README.md
├── data/
│ └── sanskrit.txt
├── models/
└── vectorstore/


---

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
2. Download the LLM Model
Due to GitHub size limits, the LLM model is not included in the repository.

Download the following quantized CPU-friendly model:

tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf
From:
https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-GGUF

Place the downloaded file inside the models/ folder.

3. Build the Vector Index
python ingest.py
4. Run the RAG System
python app.py
Type exit to stop the program.

Hardware Requirements
CPU only

RAM: < 4 GB

No GPU required

Notes
If an answer is not found in the retrieved context, the system responds with:

सन्दर्भे उत्तरं न लभ्यते।
Conclusion
This project demonstrates a complete, modular, and CPU-optimized RAG pipeline
for Sanskrit document question answering.


⬆️⬆️⬆️  
**STOP COPYING HERE — AFTER THE LAST ```**

---

### 🔹 STEP 3 — PASTE (TO HERE ⬇️)

- Paste **everything you copied** into `README.md`
- Press **Ctrl + S** (Save)

---

## ✅ FINAL CHECK (IMPORTANT)

Your `README.md` should:
- Start with:
Sanskrit Document Retrieval-Augmented Generation (RAG) System
- End with:
for Sanskrit document question answering.


If yes → **perfect**.

---

## 🎯 That’s it. No more changes needed.

### 👉 Next step?
Reply with:
- **“README done”** → I’ll tell you **exactly how to upload to GitHub**
- Or ask if you want help with **report / interview explanation**

You’re doing great 👍