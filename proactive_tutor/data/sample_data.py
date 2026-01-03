"""
Sample data for testing and experimentation
Provides example datasets for biology concepts
"""

from typing import Dict, List, Any


def get_sample_concepts() -> List[Dict[str, Any]]:
    """
    Get sample biology concepts with prerequisites
    
    Returns:
        List of concept dictionaries
    """
    concepts = [
        {
            "name": "cell_structure",
            "prerequisites": [],
            "difficulty": 0.3,
            "description": "Basic understanding of cell components"
        },
        {
            "name": "chemistry_basics",
            "prerequisites": [],
            "difficulty": 0.3,
            "description": "Fundamental chemistry concepts"
        },
        {
            "name": "photosynthesis",
            "prerequisites": ["cell_structure", "chemistry_basics"],
            "difficulty": 0.6,
            "description": "Process by which plants convert light to energy"
        },
        {
            "name": "cellular_respiration",
            "prerequisites": ["cell_structure", "chemistry_basics"],
            "difficulty": 0.6,
            "description": "Process of converting glucose to ATP"
        },
        {
            "name": "metabolism",
            "prerequisites": ["photosynthesis", "cellular_respiration"],
            "difficulty": 0.8,
            "description": "Overall chemical processes in organisms"
        },
        {
            "name": "genetics_basics",
            "prerequisites": ["cell_structure"],
            "difficulty": 0.5,
            "description": "Basic principles of heredity"
        },
        {
            "name": "dna_structure",
            "prerequisites": ["genetics_basics", "chemistry_basics"],
            "difficulty": 0.7,
            "description": "Structure and function of DNA"
        },
        {
            "name": "protein_synthesis",
            "prerequisites": ["dna_structure"],
            "difficulty": 0.8,
            "description": "Process of creating proteins from DNA"
        },
    ]
    
    return concepts


def get_sample_student_data() -> Dict[str, Any]:
    """
    Get sample student profile data
    
    Returns:
        Dictionary with student information
    """
    return {
        "student_id": "student_001",
        "name": "Alex",
        "grade_level": 10,
        "learning_style": "visual",
        "initial_mastery": {
            "cell_structure": 0.4,
            "chemistry_basics": 0.3,
            "photosynthesis": 0.1,
            "cellular_respiration": 0.0,
            "metabolism": 0.0,
            "genetics_basics": 0.2,
            "dna_structure": 0.0,
            "protein_synthesis": 0.0,
        },
        "interests": ["biology", "environmental_science"],
        "goals": ["understand_photosynthesis", "prepare_for_exam"]
    }


def get_sample_interactions() -> List[Dict[str, Any]]:
    """
    Get sample interaction sequences for testing
    
    Returns:
        List of interaction events
    """
    return [
        {
            "student_id": "student_001",
            "action": "asked_question",
            "query": "What is photosynthesis?",
            "timestamp": "2024-01-01T10:00:00",
            "context": {"topic": "photosynthesis"}
        },
        {
            "student_id": "student_001",
            "action": "received_answer",
            "timestamp": "2024-01-01T10:00:30",
            "context": {"topic": "photosynthesis"}
        },
        {
            "student_id": "student_001",
            "action": "asked_followup",
            "query": "How does chlorophyll work?",
            "timestamp": "2024-01-01T10:02:00",
            "context": {"topic": "photosynthesis", "subtopic": "chlorophyll"}
        },
        {
            "student_id": "student_001",
            "action": "completed_exercise",
            "timestamp": "2024-01-01T10:10:00",
            "context": {"topic": "photosynthesis", "score": 0.7}
        },
    ]


if __name__ == "__main__":
    # Test the sample data
    concepts = get_sample_concepts()
    print(f"Sample concepts: {len(concepts)}")
    for concept in concepts:
        print(f"  - {concept['name']} (difficulty: {concept['difficulty']})")
    
    student = get_sample_student_data()
    print(f"\nSample student: {student['name']}")
    print(f"Interests: {student['interests']}")
