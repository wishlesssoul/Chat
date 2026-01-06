"""
CLI interface for RAG Chatbot
Allows running the chatbot from the command line
"""
import os
import sys
from pathlib import Path
from utils.pdf_loader import PDFLoader
from utils.embeddings import VectorStoreManager
from utils.llm_chain import RAGChain


def print_header():
    """Print application header"""
    print("\n" + "="*60)
    print("🤖 RAG CHATBOT - Command Line Interface")
    print("="*60 + "\n")


def setup_rag_system(pdf_path: str, llm_model: str = "mistral",
                    embedding_model: str = "nomic-embed-text",
                    ollama_url: str = "http://localhost:11434") -> tuple:
    """
    Set up the RAG system with PDF(s)
    
    Args:
        pdf_path: Path to PDF file or directory
        llm_model: Name of LLM model
        embedding_model: Name of embedding model
        ollama_url: Ollama API URL
        
    Returns:
        Tuple of (RAGChain, VectorStoreManager)
    """
    print(f"📄 Loading PDF(s) from: {pdf_path}")
    
    # Load PDFs
    pdf_path = Path(pdf_path)
    if pdf_path.is_file():
        documents = PDFLoader.load_pdf(str(pdf_path))
    elif pdf_path.is_dir():
        documents = PDFLoader.load_multiple_pdfs(str(pdf_path))
    else:
        print(f"❌ Invalid path: {pdf_path}")
        return None, None
    
    if not documents:
        print("❌ No documents loaded")
        return None, None
    
    print(f"✅ Loaded {len(documents)} pages\n")
    
    # Create vector store
    print(f"🔧 Creating vector store with '{embedding_model}' embeddings...")
    vs_manager = VectorStoreManager(
        model_name=embedding_model,
        base_url=ollama_url
    )
    
    chunks = vs_manager.chunk_documents(documents)
    vector_store = vs_manager.create_vector_store(chunks)
    print(f"✅ Vector store created with {len(chunks)} chunks\n")
    
    # Initialize RAG chain
    print(f"🤖 Initializing LLM '{llm_model}'...")
    rag_chain = RAGChain(
        model_name=llm_model,
        base_url=ollama_url,
        temperature=0.7
    )
    
    # Check model availability
    if not rag_chain.check_model_availability():
        print(f"\n❌ Model '{llm_model}' not found in Ollama")
        print(f"   Run: ollama pull {llm_model}")
        return None, None
    
    rag_chain.create_qa_chain(vector_store)
    print("✅ RAG chain initialized\n")
    
    return rag_chain, vs_manager


def interactive_chat(rag_chain: RAGChain):
    """
    Start interactive chat session
    
    Args:
        rag_chain: Initialized RAG chain
    """
    print("="*60)
    print("💬 Start asking questions (type 'exit' to quit)")
    print("="*60 + "\n")
    
    while True:
        try:
            question = input("You: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            if not question:
                continue
            
            print("\n🤔 Thinking...\n")
            result = rag_chain.query(question)
            
            if "error" not in result:
                print(f"Assistant: {result['answer']}\n")
                
                if result.get("sources"):
                    print("📚 Sources:")
                    for i, source in enumerate(result["sources"], 1):
                        metadata = source.metadata
                        print(f"  {i}. {metadata.get('source', 'Unknown')} - Page {metadata.get('page', 'N/A')}")
                    print()
            else:
                print(f"❌ Error: {result['error']}\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}\n")


def main():
    """Main function"""
    print_header()
    
    # Configuration
    pdf_path = input("Enter path to PDF file or directory: ").strip()
    if not pdf_path:
        print("❌ No path provided")
        sys.exit(1)
    
    print("\n⚙️  LLM Configuration:")
    llm_model = input("LLM Model (default: mistral): ").strip() or "mistral"
    
    print("\n⚙️  Embedding Configuration:")
    embedding_model = input("Embedding Model (default: nomic-embed-text): ").strip() or "nomic-embed-text"
    
    ollama_url = input("Ollama URL (default: http://localhost:11434): ").strip() or "http://localhost:11434"
    
    # Setup RAG system
    rag_chain, vs_manager = setup_rag_system(
        pdf_path=pdf_path,
        llm_model=llm_model,
        embedding_model=embedding_model,
        ollama_url=ollama_url
    )
    
    if rag_chain and vs_manager:
        # Option to save vector store
        save_choice = input("\n💾 Save vector store for future use? (y/n): ").lower()
        if save_choice == 'y':
            vs_manager.save_vector_store()
            print("✅ Vector store saved\n")
        
        # Start interactive chat
        interactive_chat(rag_chain)
    else:
        print("❌ Failed to setup RAG system")
        sys.exit(1)


if __name__ == "__main__":
    main()
