"""
Pedagogical Action Selector
Selects appropriate pedagogical actions based on student state and PAG
"""

from typing import Dict, Any, List, Optional
from enum import Enum


class ActionCategory(Enum):
    """Categories of pedagogical actions"""
    ENGAGEMENT = "engagement_and_interaction"
    GUIDANCE = "guidance_and_direction"
    INFORMATION = "information_and_assistance"
    TOPIC_PLANNING = "topic_planning"
    STRATEGY_PLANNING = "strategy_planning"
    KNOWLEDGE_PLANNING = "knowledge_planning"


class PedagogicalAction:
    """Represents a pedagogical action"""
    
    def __init__(self, action_id: str, category: str, description: str, 
                 priority: float = 0.5):
        self.action_id = action_id
        self.category = category
        self.description = description
        self.priority = priority


class ActionSelector:
    """
    Selects appropriate pedagogical actions
    Based on student state, proactivity triggers, and PAG
    """
    
    def __init__(self, pag=None):
        """
        Initialize action selector
        
        Args:
            pag: Pedagogical Action Graph instance
        """
        self.pag = pag
        self.action_catalog = self._initialize_action_catalog()
    
    def _initialize_action_catalog(self) -> Dict[str, PedagogicalAction]:
        """
        Initialize catalog of available pedagogical actions
        
        Returns:
            Dictionary of action_id -> PedagogicalAction
        """
        actions = {
            "shift_topic": PedagogicalAction(
                "shift_topic",
                ActionCategory.ENGAGEMENT.value,
                "Shift to a different topic to maintain engagement"
            ),
            "acquire_info": PedagogicalAction(
                "acquire_info",
                ActionCategory.ENGAGEMENT.value,
                "Ask questions to acquire user information"
            ),
            "redirect_conversation": PedagogicalAction(
                "redirect_conversation",
                ActionCategory.GUIDANCE.value,
                "Redirect conversation to more productive direction"
            ),
            "initiate_problem_solving": PedagogicalAction(
                "initiate_problem_solving",
                ActionCategory.GUIDANCE.value,
                "Initiate problem-solving activity"
            ),
            "provide_information": PedagogicalAction(
                "provide_information",
                ActionCategory.INFORMATION.value,
                "Provide information and suggestions"
            ),
            "initiate_clarification": PedagogicalAction(
                "initiate_clarification",
                ActionCategory.INFORMATION.value,
                "Ask for clarification on unclear points"
            ),
            "suggest_target_topic": PedagogicalAction(
                "suggest_target_topic",
                ActionCategory.TOPIC_PLANNING.value,
                "Suggest next target topic based on learning path"
            ),
            "emotional_support": PedagogicalAction(
                "emotional_support",
                ActionCategory.STRATEGY_PLANNING.value,
                "Provide emotional support and encouragement"
            ),
            "negotiation_strategy": PedagogicalAction(
                "negotiation_strategy",
                ActionCategory.STRATEGY_PLANNING.value,
                "Negotiate learning approach with student"
            ),
        }
        return actions
    
    def select_action(self, student_state: Dict[str, Any], 
                     trigger_info: Dict[str, Any]) -> Optional[PedagogicalAction]:
        """
        Select most appropriate pedagogical action
        
        Args:
            student_state: Current student state from reasoning engine
            trigger_info: Proactivity trigger information
            
        Returns:
            Selected PedagogicalAction or None
        """
        # If no proactive trigger, return None
        if not trigger_info.get("should_trigger", False):
            return None
        
        trigger_type = trigger_info.get("trigger_type")
        
        # Select action based on trigger type and student state
        if trigger_type == "anticipation":
            return self._select_anticipation_action(student_state)
        elif trigger_type == "initiative":
            return self._select_initiative_action(student_state)
        elif trigger_type == "planning":
            return self._select_planning_action(student_state)
        
        return None
    
    def _select_anticipation_action(self, student_state: Dict[str, Any]) -> PedagogicalAction:
        """
        Select action for anticipation scenario
        
        Args:
            student_state: Student state
            
        Returns:
            Appropriate action
        """
        # Check if student has weak concepts
        weak_concepts = student_state.get("knowledge_state", {}).get("weak_concepts", [])
        
        if weak_concepts:
            return self.action_catalog["provide_information"]
        else:
            return self.action_catalog["emotional_support"]
    
    def _select_initiative_action(self, student_state: Dict[str, Any]) -> PedagogicalAction:
        """
        Select action for initiative scenario
        
        Args:
            student_state: Student state
            
        Returns:
            Appropriate action
        """
        engagement = student_state.get("engagement_state", {}).get("engagement_level")
        
        if engagement == "low":
            return self.action_catalog["shift_topic"]
        else:
            return self.action_catalog["acquire_info"]
    
    def _select_planning_action(self, student_state: Dict[str, Any]) -> PedagogicalAction:
        """
        Select action for planning scenario
        
        Args:
            student_state: Student state
            
        Returns:
            Appropriate action
        """
        return self.action_catalog["suggest_target_topic"]
    
    def get_available_actions(self, category: Optional[str] = None) -> List[PedagogicalAction]:
        """
        Get list of available actions, optionally filtered by category
        
        Args:
            category: Optional category filter
            
        Returns:
            List of actions
        """
        if category:
            return [a for a in self.action_catalog.values() if a.category == category]
        return list(self.action_catalog.values())


if __name__ == "__main__":
    # Simple test
    selector = ActionSelector()
    
    student_state = {
        "knowledge_state": {"weak_concepts": ["photosynthesis"]},
        "engagement_state": {"engagement_level": "low"}
    }
    
    trigger_info = {
        "should_trigger": True,
        "trigger_type": "anticipation"
    }
    
    action = selector.select_action(student_state, trigger_info)
    print(f"Selected action: {action.action_id} - {action.description}")
