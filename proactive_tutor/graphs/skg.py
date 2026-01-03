"""
Student Knowledge Graph (SKG)
Tracks concepts and mastery levels for each student
INDEPENDENT MODULE - Can be swapped with different implementations
"""

import networkx as nx
from typing import Dict, List, Optional, Set
from datetime import datetime


class StudentKnowledgeGraph:
    """
    Represents student's knowledge state
    Nodes: Concepts
    Edges: Prerequisites and relationships
    Node attributes: mastery_level, last_updated, attempts
    """
    
    def __init__(self):
        """Initialize empty knowledge graph"""
        self.graph = nx.DiGraph()
        self.student_data: Dict[str, nx.DiGraph] = {}  # student_id -> personal graph
    
    def add_concept(self, concept: str, prerequisites: Optional[List[str]] = None):
        """
        Add a concept to the knowledge graph
        
        Args:
            concept: Concept name
            prerequisites: List of prerequisite concepts
        """
        if not self.graph.has_node(concept):
            self.graph.add_node(concept, 
                              description="",
                              difficulty=0.5)
        
        # Add prerequisite edges
        if prerequisites:
            for prereq in prerequisites:
                if not self.graph.has_node(prereq):
                    self.add_concept(prereq)
                self.graph.add_edge(prereq, concept, relationship="prerequisite")
    
    def initialize_student(self, student_id: str):
        """
        Initialize knowledge graph for a new student
        
        Args:
            student_id: Student identifier
        """
        if student_id not in self.student_data:
            # Create personal copy of knowledge graph
            student_graph = self.graph.copy()
            
            # Initialize mastery levels to 0
            for node in student_graph.nodes():
                student_graph.nodes[node]['mastery_level'] = 0.0
                student_graph.nodes[node]['attempts'] = 0
                student_graph.nodes[node]['last_updated'] = None
            
            self.student_data[student_id] = student_graph
    
    def update_concept_mastery(self, student_id: str, concept: str, 
                              mastery_change: float) -> bool:
        """
        Update student's mastery level for a concept
        
        Args:
            student_id: Student identifier
            concept: Concept name
            mastery_change: Change in mastery (-1.0 to 1.0)
            
        Returns:
            Success status
        """
        if student_id not in self.student_data:
            self.initialize_student(student_id)
        
        student_graph = self.student_data[student_id]
        
        if not student_graph.has_node(concept):
            return False
        
        # Update mastery level (clamped between 0 and 1)
        current_mastery = student_graph.nodes[concept].get('mastery_level', 0.0)
        new_mastery = max(0.0, min(1.0, current_mastery + mastery_change))
        
        student_graph.nodes[concept]['mastery_level'] = new_mastery
        student_graph.nodes[concept]['attempts'] += 1
        student_graph.nodes[concept]['last_updated'] = datetime.now().isoformat()
        
        return True
    
    def set_mastery_level(self, student_id: str, concept: str, 
                         mastery_level: float) -> bool:
        """
        Set absolute mastery level for a concept
        
        Args:
            student_id: Student identifier
            concept: Concept name
            mastery_level: Mastery level (0.0 to 1.0)
            
        Returns:
            Success status
        """
        if student_id not in self.student_data:
            self.initialize_student(student_id)
        
        student_graph = self.student_data[student_id]
        
        if not student_graph.has_node(concept):
            return False
        
        student_graph.nodes[concept]['mastery_level'] = max(0.0, min(1.0, mastery_level))
        student_graph.nodes[concept]['last_updated'] = datetime.now().isoformat()
        
        return True
    
    def get_mastery_level(self, student_id: str, concept: str) -> Optional[float]:
        """
        Get student's mastery level for a concept
        
        Args:
            student_id: Student identifier
            concept: Concept name
            
        Returns:
            Mastery level or None if not found
        """
        if student_id not in self.student_data:
            return None
        
        student_graph = self.student_data[student_id]
        
        if not student_graph.has_node(concept):
            return None
        
        return student_graph.nodes[concept].get('mastery_level', 0.0)
    
    def get_weak_concepts(self, student_id: str, threshold: float = 0.5) -> List[str]:
        """
        Get concepts where student has low mastery
        
        Args:
            student_id: Student identifier
            threshold: Mastery threshold
            
        Returns:
            List of concept names
        """
        if student_id not in self.student_data:
            return []
        
        student_graph = self.student_data[student_id]
        weak_concepts = []
        
        for node in student_graph.nodes():
            mastery = student_graph.nodes[node].get('mastery_level', 0.0)
            if mastery < threshold:
                weak_concepts.append(node)
        
        return weak_concepts
    
    def get_mastered_concepts(self, student_id: str, threshold: float = 0.7) -> List[str]:
        """
        Get concepts where student has high mastery
        
        Args:
            student_id: Student identifier
            threshold: Mastery threshold
            
        Returns:
            List of concept names
        """
        if student_id not in self.student_data:
            return []
        
        student_graph = self.student_data[student_id]
        mastered = []
        
        for node in student_graph.nodes():
            mastery = student_graph.nodes[node].get('mastery_level', 0.0)
            if mastery >= threshold:
                mastered.append(node)
        
        return mastered
    
    def get_average_mastery(self, student_id: str) -> float:
        """
        Calculate average mastery across all concepts
        
        Args:
            student_id: Student identifier
            
        Returns:
            Average mastery level
        """
        if student_id not in self.student_data:
            return 0.0
        
        student_graph = self.student_data[student_id]
        
        if student_graph.number_of_nodes() == 0:
            return 0.0
        
        total_mastery = sum(
            student_graph.nodes[node].get('mastery_level', 0.0)
            for node in student_graph.nodes()
        )
        
        return total_mastery / student_graph.number_of_nodes()
    
    def get_next_concepts(self, student_id: str) -> List[str]:
        """
        Get recommended next concepts based on prerequisites
        
        Args:
            student_id: Student identifier
            
        Returns:
            List of recommended concepts
        """
        if student_id not in self.student_data:
            return []
        
        student_graph = self.student_data[student_id]
        recommendations = []
        
        for node in student_graph.nodes():
            # Check if concept is not yet mastered
            mastery = student_graph.nodes[node].get('mastery_level', 0.0)
            if mastery < 0.7:
                # Check if all prerequisites are mastered
                prerequisites = list(student_graph.predecessors(node))
                prereqs_mastered = all(
                    student_graph.nodes[prereq].get('mastery_level', 0.0) >= 0.7
                    for prereq in prerequisites
                )
                
                if prereqs_mastered:
                    recommendations.append(node)
        
        return recommendations


if __name__ == "__main__":
    # Simple test
    skg = StudentKnowledgeGraph()
    
    # Add concepts
    skg.add_concept("photosynthesis", prerequisites=["cell_structure", "chemistry_basics"])
    skg.add_concept("cell_structure")
    skg.add_concept("chemistry_basics")
    
    # Initialize student
    skg.initialize_student("student_001")
    
    # Update mastery
    skg.update_concept_mastery("student_001", "chemistry_basics", 0.8)
    skg.update_concept_mastery("student_001", "cell_structure", 0.7)
    
    # Get recommendations
    next_concepts = skg.get_next_concepts("student_001")
    print(f"Recommended next concepts: {next_concepts}")
    
    avg_mastery = skg.get_average_mastery("student_001")
    print(f"Average mastery: {avg_mastery:.2f}")
