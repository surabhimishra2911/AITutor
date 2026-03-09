import chromadb
from chromadb.utils import embedding_functions
import os

class BoardSpecificRAG:
    def __init__(self, persist_directory="./rag/db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        # Using a mock or default embedding function for now, 
        # as GoogleGenerativeAIEmbeddingFunction requires an API key.
        # In a real scenario, this would be initialized with an appsettings key.
        self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
        
        # Ensure collections exist for each board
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
            raise ValueError(f"Unsupported board: {board}")
            
        collection = self.collections[board]
        
        collection.add(
            documents=[content_data["content_text"]],
            metadatas=[{
                "grade": content_data["grade"],
                "subject": content_data["subject"],
                "chapter": content_data["chapter_name"],
                "topic": content_data["topic"],
                "page": content_data["page_number"]
            }],
            ids=[content_data["content_id"]]
        )
        print(f"Ingested {content_data['content_id']} into {board} collection.")
    
    def retrieve_content(self, query, board, grade, subject):
        """Retrieve content based on student's board, grade, and subject"""
        if board not in self.collections:
            return None
            
        collection = self.collections[board]
        
        results = collection.query(
            query_texts=[query],
            n_results=3,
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
