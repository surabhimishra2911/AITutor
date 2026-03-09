import sys
import json
from BoardSpecificRAG import BoardSpecificRAG

class ContentRouter:
    def __init__(self):
        self.rag_system = BoardSpecificRAG()
    
    def get_board_specific_prompt(self, query, board, grade, subject, current_chapter):
        """
        Routes query to correct board-specific content and returns the prompt
        """
        # 1. Retrieve relevant content from correct board
        results = self.rag_system.retrieve_content(
            query=query,
            board=board,
            grade=grade,
            subject=subject
        )
        
        content_text = ""
        source_info = "Official Textbook"
        
        if results and results['documents'] and len(results['documents'][0]) > 0:
            content_text = results['documents'][0][0]
            metadata = results['metadatas'][0][0]
            source_info = f"{metadata['chapter']}, Page {metadata['page']}"
        else:
            content_text = "No specific textbook content found for this topic."

        # 2. Construct board-aware prompt
        prompt = f"""
You are an expert tutor for {board} Board, Grade {grade}, {subject}.

IMPORTANT CONTEXT:
- The student is following {board} Board curriculum.
- Currently studying: {current_chapter}

OFFICIAL {board} TEXTBOOK CONTENT:
{content_text}

Source: {source_info}

STUDENT'S QUESTION:
{query}

INSTRUCTIONS:
1. Answer using ONLY the {board} curriculum content provided above (or general board knowledge if content is sparse).
2. Use {board}-specific terminology and notation.
3. Mention the page number or chapter from the textbook if available.
4. If the question is outside {board} Grade {grade} syllabus, clearly state this.

Answer:
"""
        return prompt

if __name__ == "__main__":
    if len(sys.argv) < 7:
        print(json.dumps({"error": "Missing arguments"}))
        sys.exit(1)
        
    query = sys.argv[1]
    board = sys.argv[2]
    grade = int(sys.argv[3])
    subject = sys.argv[4]
    chapter = sys.argv[5]
    api_key = sys.argv[6]
    
    router = ContentRouter()
    prompt = router.get_board_specific_prompt(query, board, grade, subject, chapter)
    
    reply = prompt # Default to prompt if MOCK
    
    if api_key != "MOCK":
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            reply = response.choices[0].message.content
        except Exception as e:
            reply = f"[AI Error] {str(e)}"

    print(json.dumps({
        "prompt": prompt,
        "reply": reply
    }))
