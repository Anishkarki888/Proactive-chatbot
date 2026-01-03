"""
Proactivity Trigger Manager
Evaluates thresholds and determines when to initiate proactive actions
"""

from typing import Dict, Any, List, Optional
from enum import Enum


class ProactivityType(Enum):
    """Types of proactive interventions"""
    ANTICIPATION = "anticipation"
    INITIATIVE = "initiative"
    PLANNING = "planning"


class ProactivityTrigger:
    """
    Manages proactivity thresholds and trigger conditions
    Decides when the bot should proactively intervene
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize proactivity trigger with configuration
        
        Args:
            config: Configuration dictionary with thresholds
        """
        self.config = config or self._default_config()
        self.trigger_history = []
    
    def _default_config(self) -> Dict:
        """
        Default threshold configuration
        
        Returns:
            Default configuration dictionary
        """
        return {
            "mastery_threshold_low": 0.3,
            "mastery_threshold_high": 0.7,
            "inactivity_threshold_seconds": 300,  # 5 minutes
            "struggle_threshold": 3,  # 3 failed attempts
            "engagement_threshold_low": 0.4,
            "topic_completion_threshold": 0.8
        }
    
    def should_trigger_proactive_action(self, student_state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Evaluate if proactive action should be triggered
        
        Args:
            student_state: Current student state from reasoning engine
            
        Returns:
            Dictionary with trigger decision and recommended action type
        """
        trigger_result = {
            "should_trigger": False,
            "trigger_type": None,
            "reason": None,
            "confidence": 0.0
        }
        
        # Check for low mastery (Anticipation)
        avg_mastery = student_state.get("knowledge_state", {}).get("average_mastery", 1.0)
        if avg_mastery < self.config["mastery_threshold_low"]:
            trigger_result.update({
                "should_trigger": True,
                "trigger_type": ProactivityType.ANTICIPATION.value,
                "reason": "Low mastery detected - student may need support",
                "confidence": 0.8
            })
            self._log_trigger(trigger_result)
            return trigger_result
        
        # Check for low engagement (Initiative)
        engagement = student_state.get("engagement_state", {}).get("engagement_level", "medium")
        if engagement == "low":
            trigger_result.update({
                "should_trigger": True,
                "trigger_type": ProactivityType.INITIATIVE.value,
                "reason": "Low engagement - proactive engagement needed",
                "confidence": 0.7
            })
            self._log_trigger(trigger_result)
            return trigger_result
        
        # Check for topic completion (Planning)
        if self._check_topic_completion(student_state):
            trigger_result.update({
                "should_trigger": True,
                "trigger_type": ProactivityType.PLANNING.value,
                "reason": "Topic mastery achieved - suggest next topic",
                "confidence": 0.9
            })
            self._log_trigger(trigger_result)
            return trigger_result
        
        return trigger_result
    
    def _check_topic_completion(self, student_state: Dict[str, Any]) -> bool:
        """
        Check if student has completed current topic
        
        Args:
            student_state: Student state dictionary
            
        Returns:
            True if topic is completed
        """
        avg_mastery = student_state.get("knowledge_state", {}).get("average_mastery", 0.0)
        return avg_mastery >= self.config["topic_completion_threshold"]
    
    def _log_trigger(self, trigger_result: Dict[str, Any]):
        """
        Log trigger event
        
        Args:
            trigger_result: Trigger decision result
        """
        from datetime import datetime
        self.trigger_history.append({
            "timestamp": datetime.now().isoformat(),
            "trigger": trigger_result
        })
    
    def get_trigger_history(self) -> List[Dict]:
        """
        Get history of trigger events
        
        Returns:
            List of trigger events
        """
        return self.trigger_history
    
    def update_thresholds(self, new_config: Dict[str, Any]):
        """
        Update threshold configuration
        
        Args:
            new_config: New configuration values
        """
        self.config.update(new_config)


if __name__ == "__main__":
    # Simple test
    trigger = ProactivityTrigger()
    
    # Test with low mastery student
    student_state = {
        "student_id": "student_001",
        "knowledge_state": {"average_mastery": 0.2},
        "engagement_state": {"engagement_level": "medium"}
    }
    
    result = trigger.should_trigger_proactive_action(student_state)
    print(f"Trigger result: {result}")
