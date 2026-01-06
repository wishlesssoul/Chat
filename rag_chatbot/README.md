# RAG Chatbot Application

A Retrieval-Augmented Generation (RAG) chatbot that connects to open-source LLMs and answers questions based on PDF documents.

## Features

✨ **Key Features:**
- 📄 PDF document loading and processing
- 🔍 Semantic search using embeddings
- 🤖 Integration with Ollama (open-source LLMs)
- 💬 Interactive chat interface
- 📊 Support for multiple PDF documents
- 💾 Vector store persistence
- 🎯 Configurable chunk sizes and overlaps
- 🌐 Web-based and CLI interfaces

## Prerequisites

- **Python 3.8+**
- **Ollama** - Download from [ollama.ai](https://ollama.ai)
- A model pulled in Ollama (e.g., mistral, llama2)

### Install Ollama and Models

```bash
# Download Ollama from https://ollama.ai

# After installation, pull a model
ollama pull mistral
# or
ollama pull llama2
ollama pull neural-chat
```

## Installation

### 1. Clone or navigate to the project directory

```bash
cd c:\Users\mahtw\AI\Chatbot\rag_chatbot
```

### 2. Create a virtual environment (optional but recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Option 1: Web Interface (Streamlit)

```bash
streamlit run app.py
```

This will open a web browser with an interactive chat interface.

**Features:**
- Upload PDF files directly
- Configure LLM and embedding models
- Adjust temperature and chunk settings
- Save/load vector stores
- View chat history with source citations

### Option 2: Command Line Interface

```bash
python cli.py
```

Follow the prompts to:
1. Specify PDF file or directory path
2. Choose LLM model
3. Choose embedding model
4. Start an interactive chat session

## Configuration

### LLM Models

Popular models available in Ollama:

| Model | Size | Speed | Quality |
|-------|------|-------|---------|
| mistral | 7B | ⚡⚡⚡ | ⭐⭐⭐⭐ |
| neural-chat | 7B | ⚡⚡⚡ | ⭐⭐⭐⭐ |
| llama2 | 7B | ⚡⚡⭐ | ⭐⭐⭐⭐ |
| dolphin-mixtral | 8x7B | ⚡⭐ | ⭐⭐⭐⭐⭐ |
| orca-mini | 3B | ⚡⚡⚡ | ⭐⭐⭐ |

To pull a model:
```bash
ollama pull <model-name>
```

### Embedding Models

- `nomic-embed-text` - Default, good quality embeddings
- `all-minilm` - Lighter weight
- `neural-embed` - Alternative option

### Environment Variables

Create a `.env` file in the project root (optional):

```env
OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=mistral
EMBEDDING_MODEL=nomic-embed-text
```

## Project Structure

```
rag_chatbot/
├── app.py                 # Streamlit web application
├── cli.py                 # Command-line interface
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── data/                 # Directory for PDF files
│   └── sample.pdf
├── faiss_index/          # Vector store (auto-created)
├── utils/
│   ├── __init__.py
│   ├── pdf_loader.py     # PDF processing
│   ├── embeddings.py     # Vector store management
│   └── llm_chain.py      # RAG chain implementation
```

## How It Works

### 1. **PDF Loading**
- Documents are loaded using pdfplumber
- Text is extracted from each page
- Metadata is preserved for source citations

### 2. **Text Chunking**
- Documents are split into overlapping chunks
- Default: 1000 characters with 200 character overlap
- Configurable via UI or CLI

### 3. **Embeddings**
- Text chunks are converted to vector embeddings
- Uses Ollama embedding models
- Vectors are stored in FAISS for efficient search

### 4. **Retrieval**
- User queries are embedded
- Similarity search finds relevant chunks (top-4)
- Retrieved chunks serve as context

### 5. **Generation**
- Context + query sent to LLM
- Model generates answer based on provided context
- Original sources are returned with the answer

## Troubleshooting

### "Model not found" Error

Make sure Ollama is running and the model is pulled:
```bash
ollama pull mistral
```

### "Connection refused" Error

Ensure Ollama is running:
```bash
ollama serve
```

Or if using Ollama GUI, check that it's running.

### PDF Not Processing

- Ensure PDF has extractable text (not image-based)
- Check PDF file size and permissions
- Try a different PDF if issues persist

### Slow Generation

- Use a smaller model (mistral, neural-chat)
- Increase temperature (less computation)
- Check available RAM (at least 4GB recommended)

## Advanced Usage

### Save and Load Vector Stores

```python
from utils.embeddings import VectorStoreManager

# Save
vs_manager = VectorStoreManager()
vs_manager.save_vector_store("my_vector_store")

# Load
vs_manager.load_vector_store("my_vector_store")
```

### Custom Prompts

Edit the prompt template in `utils/llm_chain.py`:

```python
prompt_template = """Your custom prompt here
Context:
{context}

Question: {question}

Answer: """
```

### Programmatic Usage

```python
from utils.pdf_loader import PDFLoader
from utils.embeddings import VectorStoreManager
from utils.llm_chain import RAGChain

# Load PDFs
docs = PDFLoader.load_pdf("document.pdf")

# Create vector store
vs_manager = VectorStoreManager()
chunks = vs_manager.chunk_documents(docs)
vector_store = vs_manager.create_vector_store(chunks)

# Create RAG chain
rag_chain = RAGChain(model_name="mistral")
rag_chain.create_qa_chain(vector_store)

# Query
result = rag_chain.query("What is this about?")
print(result["answer"])
```

## Performance Tips

1. **Use the right model size**
   - 3B models: Fast, low memory
   - 7B models: Balanced (recommended)
   - 13B+ models: Better quality, more memory

2. **Optimize chunk sizes**
   - Smaller chunks (500-800): More precise retrieval
   - Larger chunks (1500-2000): Better context retention

3. **Batch Processing**
   - Process multiple PDFs at once
   - Save vector store for reuse

4. **Hardware**
   - GPU acceleration significantly improves speed
   - Minimum: 4GB RAM
   - Recommended: 8GB+ RAM, GPU support

## Limitations

- Response quality depends on PDF content and query specificity
- Context window is limited (typically 2048-4096 tokens)
- Works best with text-based PDFs
- Requires Ollama to be running locally

## Future Enhancements

- [ ] Multi-modal support (images in PDFs)
- [ ] Advanced search filters
- [ ] Custom prompt templates UI
- [ ] Multi-language support
- [ ] Export conversation history
- [ ] Web-based PDF upload
- [ ] Docker containerization

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please check:
1. [Ollama Documentation](https://github.com/ollama/ollama)
2. [LangChain Documentation](https://python.langchain.com)
3. [Streamlit Documentation](https://docs.streamlit.io)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Made with ❤️ for the open-source community**
