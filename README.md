# Groq RAG Implementation

A Retrieval-Augmented Generation (RAG) system built with Groq LLM, LangChain, and Streamlit.

## Features

- **Fast Inference**: Uses Groq's high-performance LLM inference
- **Document Loading**: Web-based document loading with LangChain
- **Vector Storage**: FAISS vector store for efficient similarity search
- **Embeddings**: Ollama embeddings for document vectorization
- **Interactive UI**: Streamlit-based web interface
- **Real-time Processing**: Live question answering with context retrieval

## Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Loader    │───▶│  Text Splitter  │───▶│  FAISS Vector   │
│                 │    │                 │    │     Store       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Query    │───▶│   Retriever     │◀───│  Ollama Embed   │
│                 │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                 │
                                 ▼
┌─────────────────┐    ┌─────────────────┐
│   Groq LLM      │◀───│  Document Chain │
│                 │    │                 │
└─────────────────┘    └─────────────────┘
```

## Setup

### Prerequisites

1. **Groq API Key**: Get your API key from [Groq Console](https://console.groq.com/)
2. **Ollama**: Install and run Ollama locally
3. **Python 3.8+**: Ensure Python is installed

### Installation

1. Clone the repository:
```bash
git clone https://github.com/asmi-saxena/rag-inferencing-engine.git
cd rag-inferencing-engine
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
# Create a .env file
echo "GROQ_API_KEY=your_groq_api_key_here" > .env
```

4. Download Ollama models:
```bash
ollama pull llama2
```

### Usage

1. Start the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser and navigate to `http://localhost:8501`

3. Enter your questions and get AI-powered responses with context retrieval

## Configuration

### Models

- **LLM**: `llama-3.1-8b-instant` (Groq)
- **Embeddings**: `llama2` (Ollama)
- **Vector Store**: FAISS

### Parameters

- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 200 characters
- **Document Source**: LangChain documentation

## API Reference

### Main Components

#### ChatGroq
```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=groq_api_key
)
```

#### OllamaEmbeddings
```python
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(model="llama2")
```

#### FAISS Vector Store
```python
from langchain_community.vectorstores import FAISS

vectorstore = FAISS.from_documents(documents, embeddings)
```

## Performance

- **Inference Speed**: Sub-second response times with Groq
- **Memory Usage**: Efficient FAISS indexing
- **Scalability**: Supports large document collections

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Acknowledgments

- [Groq](https://groq.com/) for high-performance LLM inference
- [LangChain](https://langchain.com/) for the RAG framework
- [Streamlit](https://streamlit.io/) for the web interface
- [Ollama](https://ollama.ai/) for local embeddings 