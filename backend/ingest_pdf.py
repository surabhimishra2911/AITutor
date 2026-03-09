"""
PDF Ingestion Script for AI Tutor RAG System

This script processes textbook PDFs and ingests them into the ChromaDB vector database.
It extracts text, chunks it intelligently, and stores it with proper metadata.

Usage:
    python ingest_pdf.py --pdf path/to/textbook.pdf --board CBSE --grade 10 --subject Mathematics

Directory Structure:
    Place PDFs in: backend/textbooks/{board}/{grade}/{subject}/
    Example: backend/textbooks/CBSE/10/Mathematics/ncert_math_10.pdf
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List, Dict, Optional
import re

# PDF processing
try:
    from PyPDF2 import PdfReader
except ImportError:
    print("Installing PyPDF2...")
    os.system(f"{sys.executable} -m pip install PyPDF2")
    from PyPDF2 import PdfReader

# RAG system
from rag_service import BoardSpecificRAG


class PDFIngester:
    def __init__(self, rag_system: BoardSpecificRAG):
        self.rag = rag_system
        self.chunk_size = 1000  # characters per chunk
        self.chunk_overlap = 200  # overlap between chunks
        
    def extract_text_from_pdf(self, pdf_path: str) -> List[Dict]:
        """Extract text from PDF with page numbers"""
        print(f"Reading PDF: {pdf_path}")
        reader = PdfReader(pdf_path)
        
        pages_data = []
        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text()
            if text.strip():
                pages_data.append({
                    'page_number': page_num,
                    'text': text
                })
        
        print(f"Extracted {len(pages_data)} pages")
        return pages_data
    
    def detect_chapter(self, text: str) -> Optional[str]:
        """Try to detect chapter name from text"""
        # Common patterns for chapter headings
        patterns = [
            r'Chapter\s+\d+[:\s]+([A-Z][^\n]+)',
            r'CHAPTER\s+\d+[:\s]+([A-Z][^\n]+)',
            r'Unit\s+\d+[:\s]+([A-Z][^\n]+)',
            r'(\d+\.\s+[A-Z][^\n]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text[:500])  # Check first 500 chars
            if match:
                chapter_name = match.group(1).strip()
                # Clean up
                chapter_name = re.sub(r'\s+', ' ', chapter_name)
                if len(chapter_name) < 100:  # Reasonable chapter name length
                    return chapter_name
        
        return None
    
    def chunk_text(self, text: str, page_num: int) -> List[Dict]:
        """Split text into overlapping chunks"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk = text[start:end]
            
            # Try to break at sentence boundary
            if end < len(text):
                last_period = chunk.rfind('.')
                last_newline = chunk.rfind('\n')
                break_point = max(last_period, last_newline)
                
                if break_point > self.chunk_size * 0.5:  # At least 50% through
                    chunk = chunk[:break_point + 1]
                    end = start + break_point + 1
            
            if chunk.strip():
                chunks.append({
                    'text': chunk.strip(),
                    'page': page_num,
                    'char_start': start,
                    'char_end': end
                })
            
            start = end - self.chunk_overlap
        
        return chunks
    
    def ingest_pdf(self, pdf_path: str, board: str, grade: int, subject: str, 
                   chapter_name: Optional[str] = None):
        """
        Ingest a PDF into the RAG system
        
        Args:
            pdf_path: Path to the PDF file
            board: Education board (e.g., "CBSE", "Maharashtra")
            grade: Grade level (9-12)
            subject: Subject name (e.g., "Mathematics", "Physics")
            chapter_name: Optional chapter name (will auto-detect if not provided)
        """
        # Extract text from PDF
        pages_data = self.extract_text_from_pdf(pdf_path)
        
        if not pages_data:
            print("No text extracted from PDF!")
            return
        
        # Track current chapter
        current_chapter = chapter_name or "General"
        total_chunks = 0
        
        # Process each page
        for page_data in pages_data:
            page_num = page_data['page_number']
            text = page_data['text']
            
            # Try to detect chapter change
            detected_chapter = self.detect_chapter(text)
            if detected_chapter:
                current_chapter = detected_chapter
                print(f"Page {page_num}: Detected chapter '{current_chapter}'")
            
            # Chunk the page text
            chunks = self.chunk_text(text, page_num)
            
            # Ingest each chunk
            for i, chunk in enumerate(chunks):
                content_id = f"{board.lower()}_{grade}_{subject.lower()}_p{page_num}_c{i}"
                
                content_data = {
                    'content_id': content_id,
                    'grade': grade,
                    'subject': subject,
                    'chapter_name': current_chapter,
                    'topic': '',  # Could be enhanced with topic detection
                    'page_number': page_num,
                    'content_text': chunk['text']
                }
                
                try:
                    self.rag.ingest_content(board, content_data)
                    total_chunks += 1
                except Exception as e:
                    print(f"Error ingesting chunk {content_id}: {e}")
        
        print(f"\n✅ Successfully ingested {total_chunks} chunks from {pdf_path}")
        print(f"   Board: {board}, Grade: {grade}, Subject: {subject}")


def ingest_from_directory(directory: str, rag_system: BoardSpecificRAG):
    """
    Ingest all PDFs from a structured directory
    
    Expected structure: textbooks/{board}/{grade}/{subject}/*.pdf
    """
    ingester = PDFIngester(rag_system)
    textbooks_dir = Path(directory)
    
    if not textbooks_dir.exists():
        print(f"Directory not found: {directory}")
        return
    
    # Walk through the directory structure
    for board_dir in textbooks_dir.iterdir():
        if not board_dir.is_dir():
            continue
        
        board = board_dir.name
        
        for grade_dir in board_dir.iterdir():
            if not grade_dir.is_dir():
                continue
            
            try:
                grade = int(grade_dir.name)
            except ValueError:
                continue
            
            for subject_dir in grade_dir.iterdir():
                if not subject_dir.is_dir():
                    continue
                
                subject = subject_dir.name
                
                # Process all PDFs in this subject directory
                for pdf_file in subject_dir.glob("*.pdf"):
                    print(f"\n{'='*60}")
                    print(f"Processing: {pdf_file.name}")
                    print(f"{'='*60}")
                    
                    ingester.ingest_pdf(
                        str(pdf_file),
                        board=board,
                        grade=grade,
                        subject=subject
                    )


def main():
    parser = argparse.ArgumentParser(description='Ingest textbook PDFs into RAG system')
    parser.add_argument('--pdf', type=str, help='Path to a single PDF file')
    parser.add_argument('--board', type=str, help='Education board (e.g., CBSE, Maharashtra)')
    parser.add_argument('--grade', type=int, help='Grade level (9-12)')
    parser.add_argument('--subject', type=str, help='Subject name')
    parser.add_argument('--chapter', type=str, help='Chapter name (optional)')
    parser.add_argument('--directory', type=str, default='backend/textbooks',
                       help='Directory containing structured textbooks')
    parser.add_argument('--batch', action='store_true', 
                       help='Process all PDFs in directory structure')
    
    args = parser.parse_args()
    
    # Initialize RAG system
    print("Initializing RAG system...")
    rag_system = BoardSpecificRAG(persist_directory="./rag/db")
    
    if args.batch:
        # Batch process from directory
        print(f"\nBatch processing PDFs from: {args.directory}")
        ingest_from_directory(args.directory, rag_system)
    elif args.pdf:
        # Process single PDF
        if not all([args.board, args.grade, args.subject]):
            print("Error: --board, --grade, and --subject are required when using --pdf")
            sys.exit(1)
        
        ingester = PDFIngester(rag_system)
        ingester.ingest_pdf(
            args.pdf,
            board=args.board,
            grade=args.grade,
            subject=args.subject,
            chapter_name=args.chapter
        )
    else:
        print("Error: Either --pdf or --batch must be specified")
        parser.print_help()
        sys.exit(1)
    
    print("\n✨ Ingestion complete!")


if __name__ == "__main__":
    main()
