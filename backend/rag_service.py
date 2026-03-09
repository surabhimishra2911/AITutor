import chromadb
from chromadb.utils import embedding_functions
import os

class BoardSpecificRAG:
    def __init__(self, persist_directory="./rag/db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        # Use OpenAI for embeddings as requested
        # Note: This requires OPENAI_API_KEY in the environment
        # Support Gemini embeddings if key is present
        google_api_key = os.environ.get("GOOGLE_API_KEY")
        
        if google_api_key:
            # Note: ChromaDB's Google embedding function uses the deprecated library.
            # We are sticking to local default embeddings for stability for now.
             self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
             print("INFO: Using local DefaultEmbeddingFunction for RAG (Gemini embeddings paused).")
        else:
            # Defaulting to local embeddings to avoid quota issues or if no key
            self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
            print("INFO: Using local DefaultEmbeddingFunction for RAG.")
        
        # Create separate collections for each board
        self.collections = {
            "CBSE": self.client.get_or_create_collection(
                name="cbse_content",
                embedding_function=self.embedding_fn
            ),
            "ICSE": self.client.get_or_create_collection(
                name="icse_content",
                embedding_function=self.embedding_fn
            ),
            "Maharashtra": self.client.get_or_create_collection(
                name="maharashtra_content",
                embedding_function=self.embedding_fn
            ),
            "UP_Board": self.client.get_or_create_collection(
                name="up_board_content",
                embedding_function=self.embedding_fn
            )
        }
    
    def ingest_content(self, board, content_data):
        """Add content to board-specific collection"""
        if board not in self.collections:
             # Map "Maharashtra Board" to "Maharashtra" if needed
             if "Maharashtra" in board: board = "Maharashtra"
             elif "UP" in board: board = "UP_Board"
             else: raise ValueError(f"Unsupported board: {board}")
            
        collection = self.collections[board]
        
        collection.add(
            documents=[content_data["content_text"]],
            metadatas=[{
                "grade": content_data["grade"],
                "subject": content_data["subject"],
                "chapter": content_data["chapter_name"],
                "topic": content_data.get("topic", ""),
                "page": content_data.get("page_number", content_data.get("page_start", 0))
            }],
            ids=[content_data["content_id"]]
        )
        print(f"Ingested {content_data['content_id']} into {board} collection.")
    
    def retrieve_content(self, query, board, grade, subject):
        """Retrieve content based on student's board, grade, and subject"""
        if board not in self.collections:
             if "Maharashtra" in board: board = "Maharashtra"
             elif "UP" in board: board = "UP_Board"
             else: return None
            
        collection = self.collections[board]
        
        results = collection.query(
            query_texts=[query],
            n_results=5,
            where={
                "$and": [
                    {"grade": grade},
                    {"subject": subject}
                ]
            }
        )
        
        return results

if __name__ == "__main__":
    # Quick test
    rag = BoardSpecificRAG()
    test_content = {
        "content_id": "cbse_10_math_ch4_p73",
        "grade": 10,
        "subject": "Mathematics",
        "chapter_name": "Quadratic Equations",
        "topic": "Nature of Roots",
        "page_number": 73,
        "content_text": "The discriminant D = b^2 - 4ac determines the nature of roots. If D > 0, roots are real and distinct."
    }
    rag.ingest_content("CBSE", test_content)
    
    results = rag.retrieve_content("What happens if D is positive?", "CBSE", 10, "Mathematics")
    print("Search Results:", results)
