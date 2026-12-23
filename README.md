# Semester RAG Study Assistant

A local, AI-powered study assistant that uses Retrieval-Augmented Generation (RAG) to answer students' questions from university lecture materials.

This project is being developed step by step as a practical exploration of RAG systems using Python and locally running AI models.

> **Current milestone:** The prototype has been tested using one chapter of the Distributed Software Systems (SEng4305) course. The long-term goal is to support the full semester course, including all its chapters.

## Project Overview

Students often need to search through lengthy lecture documents to find explanations and prepare for examinations. This project explores how a RAG system can make that process easier.

Instead of asking an AI model to answer entirely from its general knowledge, the system retrieves relevant passages from the supplied lecture material and uses those passages as context for generating an answer.

The current implementation demonstrates this process with one PDF chapter.

## Current Features

- Extract text from PDF lecture materials.
- Split extracted text into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store document chunks and embeddings in ChromaDB.
- Retrieve relevant passages using semantic search.
- Rerank retrieved passages using a cross-encoder.
- Generate answers using a locally running Llama model through Ollama.
- Display source document names and page numbers.

## How It Works

The project has two main processes.

### 1. Document Ingestion

The lecture PDF is processed and stored in the vector database.

```text
Lecture PDF
    |
    v
PDF Text Extraction (PyPDF)
    |
    v
Text Chunking
    |
    v
Embedding Generation
    |
    v
ChromaDB Vector Database
```

### 2. Question Answering

When a student asks a question, the system searches the stored lecture material and generates an answer.

```text
Student Question
    |
    v
Generate Question Embedding
    |
    v
ChromaDB Semantic Search
    |
    v
Retrieve Top 10 Candidates
    |
    v
Cross-Encoder Reranking
    |
    v
Select Top 3 Relevant Chunks
    |
    v
Build RAG Prompt
    |
    v
Llama 3.2 3B through Ollama
    |
    v
Generated Answer + Source Pages
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Persistent vector database |
| BAAI/bge-reranker-base | Passage reranking |
| Ollama | Local LLM runtime |
| Llama 3.2 3B | Answer generation |
| PyCharm | Development environment |

## Project Structure

The project is organized into separate modules for the main RAG components.

```text
RAG/
│
├── data/
│   └── raw/
│       └── distributed_chapter_1.pdf
│
├── chroma_db/
│
├── src/
│   ├── document_loader/
│   │   └── pdf_loader.py
│   │
│   ├── chunking/
│   │   └── chunker.py
│   │
│   ├── embeddings/
│   │   └── embedding_generator.py
│   │
│   ├── vector_store/
│   │   └── chroma_store.py
│   │
│   ├── retrieval/
│   │   └── reranker.py
│   │
│   ├── llm/
│   │   ├── ollama_client.py
│   │   └── prompt_builder.py
│   │
│   └── main.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

*The structure above describes the intended organization; adjust filenames if your actual project differs.*

## Requirements

- Python 3.12 or later (the project has been tested with Python 3.14.4).
- PyCharm or another Python IDE.
- Ollama installed and running.
- At least 8 GB RAM recommended; more memory can improve the experience.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/semester-rag-study-assistant.git
cd semester-rag-study-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the local LLM

```bash
ollama pull llama3.2:3b
```

### 5. Start Ollama

```bash
ollama serve
```

If Ollama is already running as a background service, you do not need to start it again.

### 6. Add your lecture PDF

Place your permitted lecture PDF in:

```text
data/raw/
```

Update the PDF path in the application if necessary.

### 7. Run the application

```bash
python src/main.py
```

Follow the terminal prompt and enter a question about the lecture chapter.

## Current Limitations

This is an educational prototype, not a finished semester study application.

- Currently tested with one lecture chapter.
- PDF text extraction has not yet been extended with OCR for scanned documents.
- Chunking and retrieval strategies can be improved.
- Reranking does not guarantee perfect relevance.
- Generated answers can still contain unsupported information.
- Source page display is based on retrieved passages; claim-level citation verification is not yet implemented.
- Document ingestion and question answering have not yet been fully separated into independent workflows.
- No graphical user interface has been implemented yet.

## Future Development Roadmap

The project will be developed incrementally.

- [x] Python project setup
- [x] PDF text extraction
- [x] Text chunking
- [x] Embedding generation
- [x] ChromaDB vector storage
- [x] Semantic retrieval
- [x] Cross-encoder reranking
- [x] Local LLM integration with Ollama
- [x] Basic RAG prompt and answer generation
- [ ] Improve chunking and retrieval quality
- [ ] Support multiple lecture chapters
- [ ] Support the full semester course
- [ ] Add hybrid search
- [ ] Add RAG evaluation
- [ ] Improve source citations and answer verification
- [ ] Build a Streamlit user interface
- [ ] Add study features such as summaries and exam questions

## Learning Objectives

Through this project, I aim to understand and implement:

- Retrieval-Augmented Generation architecture.
- Text embeddings and semantic similarity.
- Vector databases and information retrieval.
- Cross-encoder reranking.
- Local Large Language Models.
- Prompt engineering and context management.
- RAG evaluation and retrieval optimization.

## Project Philosophy

The system is being implemented using Python without initially relying on high-level frameworks such as LangChain or LlamaIndex.

The goal is to understand how each RAG component works internally before introducing frameworks that can simplify development.

## License

This project is intended for educational and learning purposes. A license can be added when the repository's sharing and reuse terms are decided.