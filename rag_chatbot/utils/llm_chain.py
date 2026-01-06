"""
LLM chain and RAG implementation
"""
from typing import List, Optional
from langchain_core.documents import Document
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS


class RAGChain:
    """RAG (Retrieval-Augmented Generation) Chain using Ollama"""
    
    def __init__(self, model_name: str = "mistral", 
                 base_url: str = "http://localhost:11434",
                 temperature: float = 0.7,
                 timeout: int = 300):
        """
        Initialize RAG Chain
        
        Args:
            model_name: Name of the LLM model to use (e.g., 'mistral', 'llama2')
            base_url: Base URL for Ollama API
            temperature: Temperature for generation (0-1)
            timeout: Timeout in seconds for LLM queries (default 300s/5min)
        """
        self.model_name = model_name
        self.base_url = base_url
        self.temperature = temperature
        self.timeout = timeout
        self.llm = None
        self.vector_store = None
        self.retriever = None
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize the LLM"""
        try:
            self.llm = OllamaLLM(
                base_url=self.base_url,
                model=self.model_name,
                temperature=self.temperature
            )
            print(f"LLM initialized: {self.model_name}")
        except Exception as e:
            print(f"Error initializing LLM: {str(e)}")
            print(f"Make sure Ollama is running at {self.base_url}")
    
    def create_qa_chain(self, vector_store: FAISS):
        """
        Create a QA chain from a vector store
        
        Args:
            vector_store: FAISS vector store
            
        Returns:
            Self for chaining
        """
        if self.llm is None:
            raise ValueError("LLM not initialized")
        
        self.vector_store = vector_store
        self.retriever = vector_store.as_retriever(search_kwargs={"k": 4})
        print("QA chain created successfully")
        return self
    
    def query(self, question: str) -> dict:
        """
        Query the RAG chain
        
        Args:
            question: The question to answer
            
        Returns:
            Dictionary with answer and source documents
        """
        if self.retriever is None or self.llm is None:
            return {"error": "QA chain not initialized"}
        
        try:
            # Retrieve relevant documents
            docs = self.retriever.invoke(question)
            
            if not docs:
                return {"error": "No relevant documents found"}
            
            # Create context from retrieved documents
            context = "\n\n".join([f"[Source: {doc.metadata.get('source', 'Unknown')} - Page {doc.metadata.get('page', 'N/A')}]\n{doc.page_content}" for doc in docs])
            
            # Create prompt
            prompt_template = """Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context:
{context}

Question: {question}

Answer:"""
            
            prompt = prompt_template.format(context=context, question=question)
            
            # Generate answer
            answer = self.llm.invoke(prompt)
            
            if answer is None:
                return {"error": "Failed to generate answer from LLM"}
            
            return {
                "answer": answer,
                "sources": docs
            }
        except Exception as e:
            return {"error": f"Error querying: {str(e)}"}
    
    def check_model_availability(self) -> bool:
        """
        Check if the model is available in Ollama
        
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
                    print(f"✅ Model '{self.model_name}' is available")
                else:
                    print(f"❌ Model '{self.model_name}' not found")
                    if model_names:
                        print(f"   Available models: {', '.join(model_names)}")
                        print(f"   To pull '{self.model_name}', run: ollama pull {self.model_name}")
                    else:
                        print(f"   No models found. Run: ollama pull {self.model_name}")
                return is_available
            else:
                print(f"❌ Could not connect to Ollama at {self.base_url}")
                print(f"   Status code: {response.status_code}")
                return False
        except requests.exceptions.ConnectionError:
            print(f"❌ Failed to connect to Ollama at {self.base_url}")
            print(f"   Make sure Ollama is running:")
            print(f"   1. Download from https://ollama.ai")
            print(f"   2. Launch Ollama from Start Menu or run: ollama serve")
            print(f"   3. Pull a model: ollama pull mistral")
            return False
        except requests.exceptions.Timeout:
            print(f"❌ Connection to Ollama timed out at {self.base_url}")
            print(f"   Ollama may be busy or unresponsive")
            return False
        except Exception as e:
            print(f"❌ Error checking Ollama: {str(e)}")
            return False
