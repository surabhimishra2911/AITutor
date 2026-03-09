"""
Sample Content Generator for Testing RAG System

This script generates sample textbook content for testing purposes.
Use this to quickly populate the RAG system before obtaining actual PDFs.
"""

from rag_service import BoardSpecificRAG

# Sample content for Maharashtra Board Class 12 Physics
SAMPLE_CONTENT = {
    "Maharashtra_12_Physics": [
        {
            "chapter": "Rotational Dynamics",
            "page": 1,
            "content": """
Rotational Dynamics

1.1 Introduction to Rotational Motion
When a rigid body rotates about a fixed axis, every particle of the body moves in a circle. The center of each circle lies on the axis of rotation, and every particle moves through the same angle during a particular time interval.

1.2 Moment of Inertia
The moment of inertia (I) of a body about a given axis is defined as the sum of the products of the masses of all particles and the squares of their respective distances from the axis of rotation.

Mathematically: I = Σ(m_i × r_i²)

where m_i is the mass of the i-th particle and r_i is its perpendicular distance from the axis of rotation.

The SI unit of moment of inertia is kg⋅m².

1.3 Physical Significance
Moment of inertia plays the same role in rotational motion as mass does in linear motion. It is the measure of the resistance offered by a body to change in its rotational motion.
"""
        },
        {
            "chapter": "Rotational Dynamics",
            "page": 2,
            "content": """
1.4 Angular Momentum
Angular momentum (L) of a particle about a point is defined as the moment of its linear momentum about that point.

For a particle of mass m moving with velocity v at a perpendicular distance r from the axis:
L = r × p = r × mv

For a rigid body rotating about a fixed axis:
L = Iω

where I is the moment of inertia and ω is the angular velocity.

1.5 Conservation of Angular Momentum
When no external torque acts on a system, the total angular momentum of the system remains constant. This is the law of conservation of angular momentum.

Mathematically: If τ_ext = 0, then L = constant

This principle explains many phenomena such as:
- A spinning ice skater speeds up when pulling arms inward
- A diver's somersaults in mid-air
- The formation of galaxies
"""
        }
    ],
    "CBSE_10_Mathematics": [
        {
            "chapter": "Quadratic Equations",
            "page": 73,
            "content": """
Chapter 4: Quadratic Equations

4.1 Introduction
In earlier classes, you have studied linear equations in one and two variables. In this chapter, we will study quadratic equations.

A quadratic equation in the variable x is an equation of the form:
ax² + bx + c = 0

where a, b, c are real numbers and a ≠ 0.

4.2 Standard Form
The standard form of a quadratic equation is:
ax² + bx + c = 0, where a ≠ 0

Examples:
1. 2x² + 3x - 5 = 0 (Here a=2, b=3, c=-5)
2. x² - 4x + 4 = 0 (Here a=1, b=-4, c=4)
3. 3x² + 7x = 0 (Here a=3, b=7, c=0)

4.3 Roots of a Quadratic Equation
The values of the variable which satisfy the equation are called the roots or solutions of the quadratic equation.

A quadratic equation has at most two roots.
"""
        },
        {
            "chapter": "Quadratic Equations",
            "page": 74,
            "content": """
4.4 Methods of Solving Quadratic Equations

Method 1: Factorization
If the quadratic expression ax² + bx + c can be factorized into two linear factors, then the roots can be found by equating each factor to zero.

Example: Solve x² - 5x + 6 = 0
Solution: x² - 5x + 6 = (x - 2)(x - 3) = 0
Therefore, x - 2 = 0 or x - 3 = 0
Hence, x = 2 or x = 3

Method 2: Quadratic Formula
For any quadratic equation ax² + bx + c = 0, the roots are given by:

x = [-b ± √(b² - 4ac)] / 2a

This formula is derived by completing the square method.

4.5 Nature of Roots
The discriminant D = b² - 4ac determines the nature of roots:
- If D > 0: Two distinct real roots
- If D = 0: Two equal real roots (repeated root)
- If D < 0: No real roots (complex roots)
"""
        }
    ]
}


def populate_sample_content():
    """Populate RAG system with sample content for testing"""
    print("Initializing RAG system...")
    rag = BoardSpecificRAG(persist_directory="./rag/db")
    
    total_ingested = 0
    
    # Maharashtra Physics
    print("\nIngesting Maharashtra Board Class 12 Physics...")
    for i, content in enumerate(SAMPLE_CONTENT["Maharashtra_12_Physics"]):
        content_data = {
            'content_id': f"maharashtra_12_physics_sample_{i}",
            'grade': 12,
            'subject': 'Physics',
            'chapter_name': content['chapter'],
            'topic': '',
            'page_number': content['page'],
            'content_text': content['content']
        }
        rag.ingest_content("Maharashtra", content_data)
        total_ingested += 1
    
    # CBSE Mathematics
    print("Ingesting CBSE Class 10 Mathematics...")
    for i, content in enumerate(SAMPLE_CONTENT["CBSE_10_Mathematics"]):
        content_data = {
            'content_id': f"cbse_10_math_sample_{i}",
            'grade': 10,
            'subject': 'Mathematics',
            'chapter_name': content['chapter'],
            'topic': '',
            'page_number': content['page'],
            'content_text': content['content']
        }
        rag.ingest_content("CBSE", content_data)
        total_ingested += 1
    
    print(f"\n✅ Successfully ingested {total_ingested} sample content chunks!")
    print("\nYou can now test the AI tutor with:")
    print("1. Maharashtra Board, Class 12, Physics - Ask about 'Rotational Dynamics'")
    print("2. CBSE, Class 10, Mathematics - Ask about 'Quadratic Equations'")


if __name__ == "__main__":
    populate_sample_content()
