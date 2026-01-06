"""
Example usage of the RAG Chatbot
Demonstrates how to use the RAG system programmatically
"""
from pathlib import Path
from utils.pdf_loader import PDFLoader
from utils.embeddings import VectorStoreManager
from utils.llm_chain import RAGChain


def example_basic_usage():
    """Basic usage example"""
    print("\n" + "="*60)
    print("Example 1: Basic RAG Chatbot Usage")
    print("="*60 + "\n")
    
    # 1. Load a PDF
    pdf_path = "data/sample.pdf"  # Replace with your PDF path
    
    if not Path(pdf_path).exists():
        print(f"⚠️  PDF file not found at {pdf_path}")
        print("Please add a PDF file to the 'data' directory first")
        return
    
    print(f"📄 Loading PDF: {pdf_path}")
    documents = PDFLoader.load_pdf(pdf_path)
    print(f"✅ Loaded {len(documents)} pages\n")
    
    # 2. Create embeddings and vector store
    print("🔧 Creating vector store...")
    vs_manager = VectorStoreManager(model_name="nomic-embed-text")
    
    chunks = vs_manager.chunk_documents(documents, chunk_size=1000)
    vector_store = vs_manager.create_vector_store(chunks)
    print(f"✅ Created {len(chunks)} chunks\n")
    
    # 3. Initialize RAG chain
    print("🤖 Initializing RAG chain...")
    rag_chain = RAGChain(model_name="mistral", temperature=0.7)
    
    # Check if model is available
    if not rag_chain.check_model_availability():
        print("❌ Mistral model not found. Pull it with: ollama pull mistral")
        return
    
    rag_chain.create_qa_chain(vector_store)
    print("✅ RAG chain ready\n")
    
    # 4. Ask questions
    questions = [
        "What are the main topics covered?",
        "Summarize the key points",
        "What is the purpose of this document?"
    ]
    
    for question in questions:
        print(f"Q: {question}")
        result = rag_chain.query(question)
        
        if "error" not in result:
            print(f"A: {result['answer']}\n")
            
            if result.get("sources"):
                print("Sources:")
                for source in result["sources"]:
                    print(f"  - {source.metadata['source']} (Page {source.metadata['page']})")
            print()
        else:
            print(f"Error: {result['error']}\n")


def example_multiple_pdfs():
    """Example with multiple PDFs"""
    print("\n" + "="*60)
    print("Example 2: Multiple PDF Processing")
    print("="*60 + "\n")
    
    # Load multiple PDFs from directory
    pdf_dir = "data"
    
    print(f"📄 Loading PDFs from: {pdf_dir}")
    documents = PDFLoader.load_multiple_pdfs(pdf_dir)
    
    if not documents:
        print("⚠️  No PDFs found in directory")
        return
    
    print(f"✅ Loaded {len(documents)} pages from multiple PDFs\n")
    
    # Create and save vector store
    print("🔧 Creating and saving vector store...")
    vs_manager = VectorStoreManager()
    
    chunks = vs_manager.chunk_documents(documents)
    vector_store = vs_manager.create_vector_store(chunks)
    
    # Save for later use
    vs_manager.save_vector_store("my_documents_store")
    print("✅ Vector store saved\n")


def example_load_saved_store():
    """Example loading a previously saved vector store"""
    print("\n" + "="*60)
    print("Example 3: Loading Saved Vector Store")
    print("="*60 + "\n")
    
    print("💾 Loading saved vector store...")
    vs_manager = VectorStoreManager()
    vector_store = vs_manager.load_vector_store("my_documents_store")
    
    if vector_store is None:
        print("⚠️  Vector store not found")
        return
    
    print("✅ Vector store loaded\n")
    
    # Use the loaded store
    rag_chain = RAGChain(model_name="mistral")
    rag_chain.create_qa_chain(vector_store)
    
    question = "What is the document about?"
    print(f"Q: {question}")
    result = rag_chain.query(question)
    
    if "error" not in result:
        print(f"A: {result['answer']}")
    else:
        print(f"Error: {result['error']}")


def example_custom_chunking():
    """Example with custom chunking parameters"""
    print("\n" + "="*60)
    print("Example 4: Custom Chunking Parameters")
    print("="*60 + "\n")
    
    pdf_path = "data/sample.pdf"
    
    if not Path(pdf_path).exists():
        print(f"⚠️  PDF file not found at {pdf_path}")
        return
    
    # Load document
    documents = PDFLoader.load_pdf(pdf_path)
    
    # Create vector store with custom chunking
    vs_manager = VectorStoreManager()
    
    print("Chunking with custom parameters:")
    print("  - Chunk size: 500 characters")
    print("  - Chunk overlap: 100 characters\n")
    
    chunks = vs_manager.chunk_documents(
        documents,
        chunk_size=500,      # Smaller chunks for more precise retrieval
        chunk_overlap=100    # Less overlap
    )
    
    vector_store = vs_manager.create_vector_store(chunks)
    
    # Test search
    test_query = "main topic"
    similar_docs = vs_manager.similarity_search(test_query, k=3)
    
    print(f"\nTop 3 similar chunks for '{test_query}':")
    for i, doc in enumerate(similar_docs, 1):
        print(f"  {i}. {doc.page_content[:100]}...")


def example_similarity_search():
    """Example of using similarity search directly"""
    print("\n" + "="*60)
    print("Example 5: Similarity Search")
    print("="*60 + "\n")
    
    pdf_path = "data/sample.pdf"
    
    if not Path(pdf_path).exists():
        print(f"⚠️  PDF file not found at {pdf_path}")
        return
    
    # Load and process
    documents = PDFLoader.load_pdf(pdf_path)
    vs_manager = VectorStoreManager()
    
    chunks = vs_manager.chunk_documents(documents)
    vector_store = vs_manager.create_vector_store(chunks)
    
    # Perform similarity searches
    queries = ["main concept", "important details", "summary"]
    
    for query in queries:
        print(f"\n🔍 Searching for: '{query}'")
        results = vs_manager.similarity_search_with_scores(query, k=2)
        
        for i, (doc, score) in enumerate(results, 1):
            print(f"  {i}. Score: {score:.4f}")
            print(f"     {doc.page_content[:80]}...")


if __name__ == "__main__":
    print("\n🎓 RAG Chatbot Examples")
    print("Choose an example to run:\n")
    print("1. Basic usage (Load PDF → Create embeddings → Ask questions)")
    print("2. Multiple PDF processing")
    print("3. Load saved vector store")
    print("4. Custom chunking parameters")
    print("5. Similarity search demonstration")
    print("0. Exit\n")
    
    choice = input("Enter choice (0-5): ").strip()
    
    if choice == "1":
        example_basic_usage()
    elif choice == "2":
        example_multiple_pdfs()
    elif choice == "3":
        example_load_saved_store()
    elif choice == "4":
        example_custom_chunking()
    elif choice == "5":
        example_similarity_search()
    elif choice != "0":
        print("Invalid choice")
