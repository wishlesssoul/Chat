"""
Embeddings and vector store management
"""
import os
from typing import List
import numpy as np
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter


class VectorStoreManager:
    """Manage embeddings and vector storage using FAISS"""
    
    def __init__(self, model_name: str = "nomic-embed-text", 
                 base_url: str = "http://localhost:11434"):
        """
        Initialize the vector store manager
        
        Args:
            model_name: Name of the embedding model to use
            base_url: Base URL for Ollama API
        """
        self.model_name = model_name
        self.base_url = base_url
        self.embeddings = None
        self.vector_store = None
        self.vector_store_path = "faiss_index"
        self._initialize_embeddings()
    
    def _initialize_embeddings(self):
        """Initialize embeddings with error handling"""
        try:
            self.embeddings = OllamaEmbeddings(
                base_url=self.base_url,
                model=self.model_name
            )
            print(f"✅ Embeddings initialized: {self.model_name}")
        except Exception as e:
            print(f"⚠️ Embeddings initialization warning: {str(e)}")
            # Will be caught when actually creating embeddings
    
    def chunk_documents(self, documents: List[Document], 
                       chunk_size: int = 1000, 
                       chunk_overlap: int = 200) -> List[Document]:
        """
        Split documents into chunks
        
        Args:
            documents: List of Document objects
            chunk_size: Size of each chunk in characters
            chunk_overlap: Overlap between chunks
            
        Returns:
            List of chunked Document objects
        """
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = []
        for doc in documents:
            split_texts = text_splitter.split_text(doc.page_content)
            
            for i, text in enumerate(split_texts):
                chunk_doc = Document(
                    page_content=text,
                    metadata={
                        **doc.metadata,
                        "chunk": i
                    }
                )
                chunks.append(chunk_doc)
        
        print(f"Created {len(chunks)} chunks from {len(documents)} documents")
        return chunks
    
    def create_vector_store(self, documents: List[Document]) -> FAISS:
        """
        Create FAISS vector store from documents
        
        Args:
            documents: List of chunked Document objects
            
        Returns:
            FAISS vector store
        """
        print(f"Creating embeddings for {len(documents)} documents...")
        self.vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )
        print("Vector store created successfully")
        return self.vector_store
    
    def save_vector_store(self, path: str = None):
        """
        Save vector store to disk
        
        Args:
            path: Path to save the vector store
        """
        if self.vector_store is None:
            print("No vector store to save")
            return
        
        save_path = path or self.vector_store_path
        self.vector_store.save_local(save_path)
        print(f"Vector store saved to {save_path}")
    
    def load_vector_store(self, path: str = None) -> FAISS:
        """
        Load vector store from disk
        
        Args:
            path: Path to load the vector store from
            
        Returns:
            Loaded FAISS vector store or None if not found
        """
        load_path = path or self.vector_store_path
        
        if not os.path.exists(load_path):
            print(f"Vector store not found at {load_path}")
            return None
        
        try:
            self.vector_store = FAISS.load_local(
                load_path,
                self.embeddings,
                allow_dangerous_deserialization=True
            )
            print(f"Vector store loaded from {load_path}")
            return self.vector_store
        except Exception as e:
            print(f"Error loading vector store: {str(e)}")
            return None
    
    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """
        Perform similarity search on the vector store
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of similar Document objects
        """
        if self.vector_store is None:
            print("Vector store not initialized")
            return []
        
        return self.vector_store.similarity_search(query, k=k)
    
    def similarity_search_with_scores(self, query: str, k: int = 4) -> List[tuple]:
        """
        Perform similarity search with relevance scores
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of (Document, score) tuples
        """
        if self.vector_store is None:
            print("Vector store not initialized")
            return []
        
        return self.vector_store.similarity_search_with_score(query, k=k)
    
    def check_model_availability(self) -> bool:
        """
        Check if the embedding model is available in Ollama
        
        Returns:
            True if model is available, False otherwise
        """
        try:
            import requests
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get("models", [])
                model_names = [m["name"].split(":")[0] for m in models]
                is_available = self.model_name in model_names
                
                if is_available:
                    print(f"✅ Embedding model '{self.model_name}' is available")
                else:
                    print(f"❌ Embedding model '{self.model_name}' not found")
                    if model_names:
                        print(f"   Available models: {', '.join(model_names)}")
                    print(f"   To pull it, run: ollama pull {self.model_name}")
                
                return is_available
            else:
                print(f"❌ Could not check Ollama models (status: {response.status_code})")
                return False
        except requests.exceptions.ConnectionError:
            print(f"❌ Cannot connect to Ollama at {self.base_url}")
            return False
        except requests.exceptions.Timeout:
            print(f"❌ Ollama connection timed out")
            return False
        except Exception as e:
            print(f"❌ Error checking embedding model: {str(e)}")
            return False
