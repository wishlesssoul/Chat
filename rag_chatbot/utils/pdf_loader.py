"""
PDF document loader and text extraction utility
"""
import os
from pathlib import Path
from typing import List, Tuple
import pdfplumber
from langchain_core.documents import Document


class PDFLoader:
    """Load and process PDF files into documents"""
    
    @staticmethod
    def load_pdf(pdf_path: str) -> List[Document]:
        """
        Load PDF file and extract text
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            List of Document objects with page-level content
        """
        documents = []
        
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    
                    if text.strip():
                        doc = Document(
                            page_content=text,
                            metadata={
                                "source": pdf_path,
                                "page": page_num,
                                "total_pages": len(pdf.pages)
                            }
                        )
                        documents.append(doc)
            
            print(f"Successfully loaded {len(documents)} pages from {pdf_path}")
            return documents
            
        except Exception as e:
            print(f"Error loading PDF {pdf_path}: {str(e)}")
            return []
    
    @staticmethod
    def load_multiple_pdfs(pdf_directory: str) -> List[Document]:
        """
        Load multiple PDF files from a directory
        
        Args:
            pdf_directory: Path to directory containing PDF files
            
        Returns:
            List of all Document objects from all PDFs
        """
        all_documents = []
        pdf_dir = Path(pdf_directory)
        
        if not pdf_dir.exists():
            print(f"Directory {pdf_directory} does not exist")
            return []
        
        pdf_files = list(pdf_dir.glob("*.pdf"))
        print(f"Found {len(pdf_files)} PDF files")
        
        for pdf_file in pdf_files:
            docs = PDFLoader.load_pdf(str(pdf_file))
            all_documents.extend(docs)
        
        return all_documents
    
    @staticmethod
    def get_pdf_info(pdf_path: str) -> dict:
        """
        Get information about a PDF file
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Dictionary with PDF metadata
        """
        try:
            with pdfplumber.open(pdf_path) as pdf:
                return {
                    "filename": os.path.basename(pdf_path),
                    "total_pages": len(pdf.pages),
                    "path": pdf_path
                }
        except Exception as e:
            print(f"Error reading PDF info: {str(e)}")
            return {}
