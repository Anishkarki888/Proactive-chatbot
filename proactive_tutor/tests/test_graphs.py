"""
Unit tests for graph modules (SKG, IBG, PAG)
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from graphs.skg import StudentKnowledgeGraph
from graphs.ibg import InteractionBehaviorGraph
from graphs.pag import PedagogicalActionGraph, ActionType


class TestStudentKnowledgeGraph:
    """Tests for Student Knowledge Graph"""
    
    def test_add_concept(self):
        """Test adding concepts to SKG"""
        skg = StudentKnowledgeGraph()
        skg.add_concept("photosynthesis", prerequisites=["cell_structure"])
        
        assert skg.graph.has_node("photosynthesis")
        assert skg.graph.has_node("cell_structure")
        assert skg.graph.has_edge("cell_structure", "photosynthesis")
    
    def test_initialize_student(self):
        """Test student initialization"""
        skg = StudentKnowledgeGraph()
        skg.add_concept("photosynthesis")
        skg.initialize_student("student_001")
        
        assert "student_001" in skg.student_data
        mastery = skg.get_mastery_level("student_001", "photosynthesis")
        assert mastery == 0.0
    
    def test_update_mastery(self):
        """Test mastery level updates"""
        skg = StudentKnowledgeGraph()
        skg.add_concept("photosynthesis")
        skg.initialize_student("student_001")
        
        skg.update_concept_mastery("student_001", "photosynthesis", 0.5)
        mastery = skg.get_mastery_level("student_001", "photosynthesis")
        
        assert mastery == 0.5
    
    def test_get_weak_concepts(self):
        """Test identifying weak concepts"""
        skg = StudentKnowledgeGraph()
        skg.add_concept("concept_a")
        skg.add_concept("concept_b")
        skg.initialize_student("student_001")
        
        skg.set_mastery_level("student_001", "concept_a", 0.3)
        skg.set_mastery_level("student_001", "concept_b", 0.8)
        
        weak = skg.get_weak_concepts("student_001", threshold=0.5)
        
        assert "concept_a" in weak
        assert "concept_b" not in weak


class TestInteractionBehaviorGraph:
    """Tests for Interaction Behavior Graph"""
    
    def test_add_interaction(self):
        """Test adding interactions"""
        ibg = InteractionBehaviorGraph()
        node_id = ibg.add_interaction("student_001", "asked_question")
        
        assert "student_001" in ibg.student_graphs
        assert ibg.student_graphs["student_001"].has_node(node_id)
    
    def test_interaction_history(self):
        """Test retrieving interaction history"""
        ibg = InteractionBehaviorGraph()
        ibg.add_interaction("student_001", "action_1")
        ibg.add_interaction("student_001", "action_2")
        ibg.add_interaction("student_001", "action_3")
        
        history = ibg.get_interaction_history("student_001")
        
        assert len(history) == 3
        assert history[0]["action"] == "action_1"
        assert history[2]["action"] == "action_3"
    
    def test_interaction_frequency(self):
        """Test interaction frequency counting"""
        ibg = InteractionBehaviorGraph()
        ibg.add_interaction("student_001", "asked_question")
        ibg.add_interaction("student_001", "asked_question")
        ibg.add_interaction("student_001", "completed_exercise")
        
        freq = ibg.get_interaction_frequency("student_001")
        
        assert freq["asked_question"] == 2
        assert freq["completed_exercise"] == 1


class TestPedagogicalActionGraph:
    """Tests for Pedagogical Action Graph"""
    
    def test_initialization(self):
        """Test PAG initialization"""
        pag = PedagogicalActionGraph()
        
        # Check that action nodes exist
        assert pag.graph.has_node(ActionType.PROVIDING_INFO.value)
        assert pag.graph.has_node(ActionType.EMOTIONAL_SUPPORT.value)
    
    def test_get_actions_by_category(self):
        """Test filtering actions by category"""
        pag = PedagogicalActionGraph()
        
        initiative_actions = pag.get_action_by_category("initiative")
        
        assert len(initiative_actions) > 0
        assert ActionType.PROVIDING_INFO.value in initiative_actions
    
    def test_record_action_usage(self):
        """Test recording action usage"""
        pag = PedagogicalActionGraph()
        
        pag.record_action_usage(ActionType.PROVIDING_INFO.value, effectiveness=0.8)
        pag.record_action_usage(ActionType.PROVIDING_INFO.value, effectiveness=0.9)
        
        assert pag.action_usage[ActionType.PROVIDING_INFO.value] == 2
        
        # Check effectiveness update
        node_data = pag.graph.nodes[ActionType.PROVIDING_INFO.value]
        assert node_data["effectiveness"] == 0.85  # Average of 0.8 and 0.9
    
    def test_get_most_effective_actions(self):
        """Test getting most effective actions"""
        pag = PedagogicalActionGraph()
        
        pag.record_action_usage(ActionType.PROVIDING_INFO.value, effectiveness=0.9)
        pag.record_action_usage(ActionType.EMOTIONAL_SUPPORT.value, effectiveness=0.7)
        
        effective = pag.get_most_effective_actions(top_k=2)
        
        assert len(effective) == 2
        assert effective[0][0] == ActionType.PROVIDING_INFO.value  # Most effective


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
