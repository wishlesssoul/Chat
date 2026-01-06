"""
Streamlit web interface for RAG Chatbot
"""
import os
import streamlit as st
from pathlib import Path
from utils.pdf_loader import PDFLoader
from utils.embeddings import VectorStoreManager
from utils.llm_chain import RAGChain


# Page configuration
st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    body {
        margin: 0;
        padding: 0;
    }
    .main {
        padding: 1rem;
        max-width: 100%;
    }
    .stContainer {
        width: 100%;
    }
    .stTextInput {
        width: 100%;
    }
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.5rem;
        color: #000000;
        display: block;
        animation: slideIn 0.3s ease-in-out;
    }
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
        color: #000000;
    }
    .assistant-message {
        background-color: #f5f5f5;
        border-left: 4px solid #4caf50;
        color: #000000;
    }
    .source-document {
        background-color: #fff9c4;
        padding: 0.5rem;
        margin: 0.5rem 0;
        border-left: 4px solid #fbc02d;
        font-size: 0.9rem;
    }
    .upload-section {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 1rem;
        border: 2px dashed #4caf50;
        text-align: center;
    }
    .ready-section {
        background-color: #e8f5e9;
        padding: 1.5rem;
        border-radius: 1rem;
        border-left: 4px solid #4caf50;
        margin: 1rem 0;
    }
    .processing-section {
        background-color: #fff3e0;
        padding: 1.5rem;
        border-radius: 1rem;
        border-left: 4px solid #ff9800;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "pdf_loaded" not in st.session_state:
    st.session_state.pdf_loaded = False
if "processing" not in st.session_state:
    st.session_state.processing = False
if "pdf_info" not in st.session_state:
    st.session_state.pdf_info = None
if "llm_model" not in st.session_state:
    st.session_state.llm_model = "mistral"
if "embedding_model" not in st.session_state:
    st.session_state.embedding_model = "nomic-embed-text"
if "ollama_url" not in st.session_state:
    st.session_state.ollama_url = "http://localhost:11434"
if "temperature" not in st.session_state:
    st.session_state.temperature = 0.7
if "chunk_size" not in st.session_state:
    st.session_state.chunk_size = 1000
if "chunk_overlap" not in st.session_state:
    st.session_state.chunk_overlap = 200
if "last_processed_input" not in st.session_state:
    st.session_state.last_processed_input = None
if "timeout" not in st.session_state:
    st.session_state.timeout = 300  # 5 minutes default


def show_sidebar_config():
    """Show configuration in sidebar"""
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # LLM Model Selection
        st.subheader("LLM Settings")
        models = ["mistral", "llama2", "neural-chat", "orca-mini", "dolphin-mixtral"]
        try:
            idx = models.index(st.session_state.llm_model)
        except ValueError:
            idx = 0
        st.session_state.llm_model = st.selectbox(
            "Select LLM Model",
            models,
            index=idx,
            help="Make sure the model is installed in Ollama"
        )
        
        st.session_state.ollama_url = st.text_input(
            "Ollama URL",
            value=st.session_state.ollama_url,
            help="Base URL for Ollama API"
        )
        
        st.session_state.temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=st.session_state.temperature,
            help="Higher values = more creative, lower values = more focused"
        )
        
        st.session_state.timeout = st.slider(
            "Query Timeout (seconds)",
            min_value=30,
            max_value=900,
            value=st.session_state.timeout,
            step=30,
            help="Maximum time to wait for LLM response (30s-15min)"
        )
        
        # Embedding Settings
        st.subheader("Embeddings")
        embeddings = ["nomic-embed-text", "all-minilm", "neural-embed"]
        try:
            emb_idx = embeddings.index(st.session_state.embedding_model)
        except ValueError:
            emb_idx = 0
        st.session_state.embedding_model = st.selectbox(
            "Embedding Model",
            embeddings,
            index=emb_idx,
            help="Model for creating embeddings"
        )
        
        st.session_state.chunk_size = st.slider(
            "Chunk Size",
            min_value=500,
            max_value=2000,
            value=st.session_state.chunk_size,
            step=100,
            help="Characters per text chunk"
        )
        
        st.session_state.chunk_overlap = st.slider(
            "Chunk Overlap",
            min_value=0,
            max_value=500,
            value=st.session_state.chunk_overlap,
            step=50,
            help="Overlap between chunks for context"
        )
        
        # Vector Store Management
        st.divider()
        st.subheader("💾 Vector Store")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Load Store", use_container_width=True):
                try:
                    vs_manager = VectorStoreManager(
                        model_name=st.session_state.embedding_model,
                        base_url=st.session_state.ollama_url
                    )
                    vector_store = vs_manager.load_vector_store()
                    
                    if vector_store is None:
                        st.error("❌ Vector store not found. Please process a PDF first.")
                    else:
                        st.session_state.vector_store = vector_store
                        
                        st.session_state.rag_chain = RAGChain(
                            model_name=st.session_state.llm_model,
                            base_url=st.session_state.ollama_url,
                            temperature=st.session_state.temperature,
                            timeout=st.session_state.timeout
                        )
                        st.session_state.rag_chain.create_qa_chain(st.session_state.vector_store)
                        st.session_state.pdf_loaded = True
                        st.success("✅ Vector store loaded!")
                        st.rerun()
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        
        with col2:
            if st.button("💾 Save Store", use_container_width=True) and st.session_state.vector_store:
                try:
                    st.session_state.vector_store.save_local("faiss_index")
                    st.success("✅ Saved!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")


def process_pdf_upload(uploaded_files):
    """Process uploaded PDF files"""
    if not uploaded_files:
        return
    
    st.session_state.processing = True
    
    progress_container = st.container()
    status_container = st.container()
    
    with progress_container:
        progress_bar = st.progress(0, text="Initializing...")
    
    try:
        # Step 1: Save files
        with progress_container:
            progress_bar.progress(10, text="Saving PDF files...")
        
        data_dir = Path("data")
        data_dir.mkdir(exist_ok=True)
        
        file_info = []
        for uploaded_file in uploaded_files:
            file_path = data_dir / uploaded_file.name
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            file_info.append({
                "name": uploaded_file.name,
                "size": uploaded_file.size,
                "path": str(file_path)
            })
        
        # Step 2: Load PDFs
        with progress_container:
            progress_bar.progress(30, text="Loading PDF content...")
        
        all_documents = []
        for file_data in file_info:
            docs = PDFLoader.load_pdf(file_data["path"])
            all_documents.extend(docs)
        
        if not all_documents:
            st.error("❌ No text content found in PDFs")
            st.session_state.processing = False
            return
        
        # Step 3: Create vector store
        with progress_container:
            progress_bar.progress(50, text="Creating embeddings (this may take a moment)...")
        
        vs_manager = VectorStoreManager(
            model_name=st.session_state.embedding_model,
            base_url=st.session_state.ollama_url
        )
        
        # Check if embedding model is available
        if not vs_manager.check_model_availability():
            st.error(f"❌ Embedding model '{st.session_state.embedding_model}' not found in Ollama")
            st.warning(f"""
            **Missing Embedding Model**
            
            You need to download the embedding model first. Open PowerShell and run:
            ```
            ollama pull {st.session_state.embedding_model}
            ```
            
            **Alternative embedding models:**
            - `nomic-embed-text` (recommended, default)
            - `all-minilm` (smaller, faster)
            - `neural-embed` (alternative)
            
            After downloading, come back and try uploading again.
            """)
            st.session_state.processing = False
            return
        
        chunks = vs_manager.chunk_documents(
            all_documents,
            chunk_size=st.session_state.chunk_size,
            chunk_overlap=st.session_state.chunk_overlap
        )
        
        with progress_container:
            progress_bar.progress(75, text="Building vector index...")
        
        try:
            st.session_state.vector_store = vs_manager.create_vector_store(chunks)
        except Exception as e:
            error_str = str(e)
            st.error(f"❌ Failed to create embeddings: {error_str}")
            
            if "not found" in error_str.lower() or "404" in error_str:
                st.warning(f"""
                **Embedding Model Not Found**
                
                The model '{st.session_state.embedding_model}' is not available. Pull it with:
                ```
                ollama pull {st.session_state.embedding_model}
                ```
                
                Then try uploading again.
                """)
            
            st.session_state.processing = False
            return
        
        # Step 4: Initialize RAG chain
        with progress_container:
            progress_bar.progress(90, text="Initializing AI model...")
        
        st.session_state.rag_chain = RAGChain(
            model_name=st.session_state.llm_model,
            base_url=st.session_state.ollama_url,
            temperature=st.session_state.temperature,
            timeout=st.session_state.timeout
        )
        
        # Check model availability
        if not st.session_state.rag_chain.check_model_availability():
            st.error(f"❌ Model '{st.session_state.llm_model}' not available in Ollama")
            st.info(f"Pull the model using: `ollama pull {st.session_state.llm_model}`")
            st.session_state.processing = False
            return
        
        st.session_state.rag_chain.create_qa_chain(st.session_state.vector_store)
        
        with progress_container:
            progress_bar.progress(100, text="✅ Processing complete!")
        
        # Store PDF info
        st.session_state.pdf_info = {
            "files": [f["name"] for f in file_info],
            "total_pages": len(all_documents),
            "chunks": len(chunks)
        }
        
        st.session_state.pdf_loaded = True
        st.session_state.processing = False
        st.rerun()
        
    except Exception as e:
        error_msg = str(e)
        st.error(f"❌ Error processing PDFs: {error_msg}")
        
        # Provide helpful troubleshooting
        if "Failed to connect" in error_msg or "Connection" in error_msg:
            st.warning("""
            **Ollama Connection Issue**
            
            It looks like Ollama is not running. Here's how to fix it:
            
            1. **Download Ollama** from https://ollama.ai
            2. **Install and Launch** Ollama from your Start Menu
            3. **Pull a model** by opening PowerShell and running:
               ```
               ollama pull mistral
               ```
            4. **Keep Ollama running** - it should stay in your system tray
            5. **Return to this app** and try uploading again
            
            **Current settings:**
            - Ollama URL: `{}`
            - LLM Model: `{}`
            - Embedding Model: `{}`
            """.format(st.session_state.ollama_url, st.session_state.llm_model, st.session_state.embedding_model))
        
        st.session_state.processing = False


def main():
    st.title("🤖 RAG Chatbot")
    st.markdown("*Intelligent Q&A powered by your PDF documents*")
    
    # Show sidebar configuration
    show_sidebar_config()
    
    # Create two columns: Upload section and Chat section
    col_upload, col_chat = st.columns([1, 2])
    
    # ============= LEFT COLUMN: PDF UPLOAD =============
    with col_upload:
        st.subheader("📄 PDF Upload")
        
        st.markdown("""
        <div class="upload-section">
        <p>Select one or more PDF files to start asking questions</p>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_files = st.file_uploader(
            "Choose PDF file(s)",
            type=["pdf"],
            accept_multiple_files=True,
            label_visibility="collapsed"
        )
        
        if uploaded_files:
            st.info(f"📁 Selected {len(uploaded_files)} file(s)")
            if st.button("⚡ Process PDFs", use_container_width=True):
                process_pdf_upload(uploaded_files)
        
        # Show loaded document info
        if st.session_state.pdf_loaded and st.session_state.pdf_info:
            st.divider()
            st.markdown(
                f"""
                <div class="ready-section">
                <h4>✅ Documents Loaded</h4>
                <p><small><b>Files:</b> {', '.join(st.session_state.pdf_info['files'])}</small></p>
                <p><small><b>Pages:</b> {st.session_state.pdf_info['total_pages']}</small></p>
                <p><small><b>Chunks:</b> {st.session_state.pdf_info['chunks']}</small></p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            if st.button("📤 Upload New PDF", use_container_width=True):
                st.session_state.pdf_loaded = False
                st.session_state.chat_history = []
                st.session_state.last_processed_input = None
                st.rerun()
    
    # ============= RIGHT COLUMN: CHAT WINDOW =============
    with col_chat:
        st.subheader("💬 Chat Window")
        
        if not st.session_state.pdf_loaded:
            st.info("👈 Please upload a PDF first to start chatting")
        else:
            # Display chat history
            if st.session_state.chat_history:
                chat_container = st.container(border=True)
                with chat_container:
                    for message in st.session_state.chat_history:
                        if message["role"] == "user":
                            st.markdown(f"""
                            <div class="chat-message user-message">
                            <b>You:</b><br>{message['content']}
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                            <div class="chat-message assistant-message">
                            <b>Assistant:</b><br>{message['content']}
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Show sources
                            if "sources" in message and message["sources"]:
                                with st.expander("📚 Sources"):
                                    for i, source in enumerate(message["sources"], 1):
                                        metadata = source.metadata
                                        st.markdown(f"""
                                        <div class="source-document">
                                        <small><b>{metadata.get('source', 'Unknown')}</b> (Page {metadata.get('page', 'N/A')})</small><br>
                                        <small><i>{source.page_content[:100]}...</i></small>
                                        </div>
                                        """, unsafe_allow_html=True)
            else:
                st.info("Start a conversation by asking a question below")
            
            # Chat input
            st.divider()
            
            user_input = st.text_input(
                "Your question:",
                placeholder="What would you like to know?"
            )
            
            # Process new input only once
            if user_input and user_input != st.session_state.last_processed_input:
                st.session_state.last_processed_input = user_input
                
                # Add user message to history
                st.session_state.chat_history.append({
                    "role": "user",
                    "content": user_input
                })
                
                # Get response
                with st.spinner("🤔 Thinking..."):
                    result = st.session_state.rag_chain.query(user_input)
                
                # Add assistant response
                if result and "error" not in result:
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": result["answer"],
                        "sources": result.get("sources", [])
                    })
                else:
                    error_msg = result.get("error", "Unknown error") if result else "No response received"
                    st.error(f"Error: {error_msg}")
                
                st.rerun()
            
            # Clear history button
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.chat_history = []
                st.session_state.last_processed_input = None
                st.rerun()


if __name__ == "__main__":
    main()
