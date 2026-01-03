"""
Unit tests for action selector
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.action_selector import ActionSelector, ActionCategory


class TestActionSelector:
    """Tests for Pedagogical Action Selector"""
    
    def test_initialization(self):
        """Test action selector initialization"""
        selector = ActionSelector()
        
        assert selector.action_catalog is not None
        assert len(selector.action_catalog) > 0
    
    def test_select_anticipation_action(self):
        """Test action selection for anticipation"""
        selector = ActionSelector()
        
        student_state = {
            "knowledge_state": {"weak_concepts": ["photosynthesis"]},
            "engagement_state": {"engagement_level": "medium"}
        }
        
        trigger_info = {
            "should_trigger": True,
            "trigger_type": "anticipation"
        }
        
        action = selector.select_action(student_state, trigger_info)
        
        assert action is not None
        assert action.action_id == "provide_information"
    
    def test_select_initiative_action(self):
        """Test action selection for initiative"""
        selector = ActionSelector()
        
        student_state = {
            "knowledge_state": {},
            "engagement_state": {"engagement_level": "low"}
        }
        
        trigger_info = {
            "should_trigger": True,
            "trigger_type": "initiative"
        }
        
        action = selector.select_action(student_state, trigger_info)
        
        assert action is not None
        assert action.action_id == "shift_topic"
    
    def test_select_planning_action(self):
        """Test action selection for planning"""
        selector = ActionSelector()
        
        student_state = {
            "knowledge_state": {},
            "engagement_state": {}
        }
        
        trigger_info = {
            "should_trigger": True,
            "trigger_type": "planning"
        }
        
        action = selector.select_action(student_state, trigger_info)
        
        assert action is not None
        assert action.action_id == "suggest_target_topic"
    
    def test_no_trigger_returns_none(self):
        """Test that no action is selected when trigger is false"""
        selector = ActionSelector()
        
        trigger_info = {
            "should_trigger": False
        }
        
        action = selector.select_action({}, trigger_info)
        
        assert action is None
    
    def test_get_available_actions(self):
        """Test getting available actions"""
        selector = ActionSelector()
        
        all_actions = selector.get_available_actions()
        assert len(all_actions) > 0
        
        engagement_actions = selector.get_available_actions(
            category=ActionCategory.ENGAGEMENT.value
        )
        assert len(engagement_actions) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
