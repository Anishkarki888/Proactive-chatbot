"""
Unit tests for proactivity trigger manager
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.proactivity import ProactivityTrigger, ProactivityType


class TestProactivityTrigger:
    """Tests for Proactivity Trigger Manager"""
    
    def test_initialization(self):
        """Test trigger initialization"""
        trigger = ProactivityTrigger()
        
        assert trigger.config is not None
        assert "mastery_threshold_low" in trigger.config
    
    def test_low_mastery_trigger(self):
        """Test triggering on low mastery"""
        trigger = ProactivityTrigger()
        
        student_state = {
            "knowledge_state": {"average_mastery": 0.2},
            "engagement_state": {"engagement_level": "medium"}
        }
        
        result = trigger.should_trigger_proactive_action(student_state)
        
        assert result["should_trigger"] is True
        assert result["trigger_type"] == ProactivityType.ANTICIPATION.value
        assert result["confidence"] > 0.0
    
    def test_low_engagement_trigger(self):
        """Test triggering on low engagement"""
        trigger = ProactivityTrigger()
        
        student_state = {
            "knowledge_state": {"average_mastery": 0.6},
            "engagement_state": {"engagement_level": "low"}
        }
        
        result = trigger.should_trigger_proactive_action(student_state)
        
        assert result["should_trigger"] is True
        assert result["trigger_type"] == ProactivityType.INITIATIVE.value
    
    def test_topic_completion_trigger(self):
        """Test triggering on topic completion"""
        trigger = ProactivityTrigger()
        
        student_state = {
            "knowledge_state": {"average_mastery": 0.85},
            "engagement_state": {"engagement_level": "high"}
        }
        
        result = trigger.should_trigger_proactive_action(student_state)
        
        assert result["should_trigger"] is True
        assert result["trigger_type"] == ProactivityType.PLANNING.value
    
    def test_no_trigger(self):
        """Test when no trigger should occur"""
        trigger = ProactivityTrigger()
        
        student_state = {
            "knowledge_state": {"average_mastery": 0.6},
            "engagement_state": {"engagement_level": "medium"}
        }
        
        result = trigger.should_trigger_proactive_action(student_state)
        
        assert result["should_trigger"] is False
    
    def test_update_thresholds(self):
        """Test updating threshold configuration"""
        trigger = ProactivityTrigger()
        
        original_threshold = trigger.config["mastery_threshold_low"]
        trigger.update_thresholds({"mastery_threshold_low": 0.4})
        
        assert trigger.config["mastery_threshold_low"] == 0.4
        assert trigger.config["mastery_threshold_low"] != original_threshold


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
