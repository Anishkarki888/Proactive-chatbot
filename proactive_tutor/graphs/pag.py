"""
Pedagogical Action Graph (PAG)
Defines tutoring strategies and action relationships
INDEPENDENT MODULE - Can be swapped with different implementations
"""

import networkx as nx
from typing import Dict, List, Optional, Set, Any
from enum import Enum


class ActionType(Enum):
    """Types of pedagogical actions"""
    # Anticipation
    DESIGNATED_TOPICS = "designated_topics"
    POSITIVE_EMOTIONS = "positive_emotions"
    PROSOCIAL_VIEWS = "prosocial_views"
    COLLABORATIVE_TASKS = "collaborative_tasks"
    NON_COLLABORATIVE_TASKS = "non_collaborative_tasks"
    
    # Initiative - Engagement
    SHIFTING_TOPICS = "shifting_topics"
    ACQUIRING_INFO = "acquiring_user_info"
    
    # Initiative - Guidance
    REDIRECTING_CONVERSATION = "redirecting_conversation"
    INITIATING_PROBLEM_SOLVING = "initiating_problem_solving"
    
    # Initiative - Information
    PROVIDING_INFO = "providing_information"
    INITIATING_CLARIFICATION = "initiating_clarification"
    
    # Planning - Topic
    TARGET_GUIDED_TOPICS = "target_guided_topics"
    ENRICHED_TOPICS = "enriched_topics"
    
    # Planning - Strategy
    EMOTIONAL_SUPPORT = "emotional_support_strategy"
    NEGOTIATION = "negotiation_strategy"
    CONVERSATIONAL_RECOMMENDATION = "conversational_recommendation"
    
    # Planning - Knowledge
    SOCIAL_KNOWLEDGE = "social_knowledge"
    DOMAIN_KNOWLEDGE = "domain_specific_knowledge"
    GENERAL_KNOWLEDGE = "general_knowledge"


class PedagogicalActionGraph:
    """
    Represents pedagogical actions and their relationships
    Nodes: Actions
    Edges: Relationships (leads_to, requires, conflicts_with)
    Attributes: effectiveness, usage_count, context
    """
    
    def __init__(self):
        """Initialize pedagogical action graph"""
        self.graph = nx.DiGraph()
        self.action_usage: Dict[str, int] = {}
        self.action_effectiveness: Dict[str, List[float]] = {}
        self._build_default_graph()
    
    def _build_default_graph(self):
        """Build default pedagogical action graph structure"""
        
        # Add all action types as nodes
        for action in ActionType:
            self.graph.add_node(
                action.value,
                category=self._get_category(action),
                description=self._get_description(action),
                effectiveness=0.5,
                usage_count=0
            )
            self.action_usage[action.value] = 0
            self.action_effectiveness[action.value] = []
        
        # Add relationships between actions
        self._add_action_relationships()
    
    def _get_category(self, action: ActionType) -> str:
        """Get category for an action type"""
        if action in [ActionType.DESIGNATED_TOPICS, ActionType.POSITIVE_EMOTIONS, 
                     ActionType.PROSOCIAL_VIEWS, ActionType.COLLABORATIVE_TASKS,
                     ActionType.NON_COLLABORATIVE_TASKS]:
            return "anticipation"
        elif action in [ActionType.SHIFTING_TOPICS, ActionType.ACQUIRING_INFO,
                       ActionType.REDIRECTING_CONVERSATION, ActionType.INITIATING_PROBLEM_SOLVING,
                       ActionType.PROVIDING_INFO, ActionType.INITIATING_CLARIFICATION]:
            return "initiative"
        else:
            return "planning"
    
    def _get_description(self, action: ActionType) -> str:
        """Get description for an action type"""
        descriptions = {
            ActionType.DESIGNATED_TOPICS: "Introduce designated topics for social outcomes",
            ActionType.POSITIVE_EMOTIONS: "Foster positive emotions",
            ActionType.PROSOCIAL_VIEWS: "Encourage prosocial views",
            ActionType.COLLABORATIVE_TASKS: "Initiate collaborative tasks",
            ActionType.NON_COLLABORATIVE_TASKS: "Assign non-collaborative tasks",
            ActionType.SHIFTING_TOPICS: "Shift to different topics",
            ActionType.ACQUIRING_INFO: "Acquire user information",
            ActionType.REDIRECTING_CONVERSATION: "Redirect conversation direction",
            ActionType.INITIATING_PROBLEM_SOLVING: "Initiate problem-solving activities",
            ActionType.PROVIDING_INFO: "Provide information and suggestions",
            ActionType.INITIATING_CLARIFICATION: "Initiate clarification",
            ActionType.TARGET_GUIDED_TOPICS: "Suggest target-guided topics",
            ActionType.ENRICHED_TOPICS: "Provide enriched topics",
            ActionType.EMOTIONAL_SUPPORT: "Provide emotional support",
            ActionType.NEGOTIATION: "Use negotiation strategy",
            ActionType.CONVERSATIONAL_RECOMMENDATION: "Make conversational recommendations",
            ActionType.SOCIAL_KNOWLEDGE: "Share social knowledge",
            ActionType.DOMAIN_KNOWLEDGE: "Provide domain-specific knowledge",
            ActionType.GENERAL_KNOWLEDGE: "Share general knowledge",
        }
        return descriptions.get(action, "")
    
    def _add_action_relationships(self):
        """Add relationships between actions"""
        
        # Example relationships
        # Providing info can lead to clarification
        self.graph.add_edge(
            ActionType.PROVIDING_INFO.value,
            ActionType.INITIATING_CLARIFICATION.value,
            relationship="can_lead_to"
        )
        
        # Problem solving requires domain knowledge
        self.graph.add_edge(
            ActionType.DOMAIN_KNOWLEDGE.value,
            ActionType.INITIATING_PROBLEM_SOLVING.value,
            relationship="supports"
        )
        
        # Emotional support can lead to collaborative tasks
        self.graph.add_edge(
            ActionType.EMOTIONAL_SUPPORT.value,
            ActionType.COLLABORATIVE_TASKS.value,
            relationship="enables"
        )
        
        # Topic shifting can lead to acquiring info
        self.graph.add_edge(
            ActionType.SHIFTING_TOPICS.value,
            ActionType.ACQUIRING_INFO.value,
            relationship="can_lead_to"
        )
    
    def get_action_by_category(self, category: str) -> List[str]:
        """
        Get all actions in a category
        
        Args:
            category: Category name (anticipation, initiative, planning)
            
        Returns:
            List of action names
        """
        actions = []
        for node in self.graph.nodes():
            if self.graph.nodes[node].get("category") == category:
                actions.append(node)
        return actions
    
    def get_related_actions(self, action: str) -> List[str]:
        """
        Get actions related to given action
        
        Args:
            action: Action name
            
        Returns:
            List of related action names
        """
        if not self.graph.has_node(action):
            return []
        
        # Get both successors and predecessors
        related = list(self.graph.successors(action)) + list(self.graph.predecessors(action))
        return list(set(related))  # Remove duplicates
    
    def record_action_usage(self, action_type: str, effectiveness: float = 0.5):
        """
        Record usage of an action and its effectiveness
        
        Args:
            action_type: Action type name
            effectiveness: Effectiveness score (0.0 to 1.0)
        """
        if action_type in self.action_usage:
            self.action_usage[action_type] += 1
            self.action_effectiveness[action_type].append(effectiveness)
            
            # Update graph node
            if self.graph.has_node(action_type):
                self.graph.nodes[action_type]["usage_count"] += 1
                
                # Update average effectiveness
                avg_effectiveness = sum(self.action_effectiveness[action_type]) / len(self.action_effectiveness[action_type])
                self.graph.nodes[action_type]["effectiveness"] = avg_effectiveness
    
    def get_most_effective_actions(self, category: Optional[str] = None, 
                                   top_k: int = 5) -> List[tuple]:
        """
        Get most effective actions
        
        Args:
            category: Optional category filter
            top_k: Number of top actions to return
            
        Returns:
            List of (action_name, effectiveness) tuples
        """
        actions = []
        
        for node in self.graph.nodes():
            if category and self.graph.nodes[node].get("category") != category:
                continue
            
            effectiveness = self.graph.nodes[node].get("effectiveness", 0.0)
            usage = self.graph.nodes[node].get("usage_count", 0)
            
            # Only consider actions that have been used
            if usage > 0:
                actions.append((node, effectiveness))
        
        # Sort by effectiveness
        actions.sort(key=lambda x: x[1], reverse=True)
        
        return actions[:top_k]
    
    def recommend_action(self, context: Dict[str, Any]) -> Optional[str]:
        """
        Recommend an action based on context
        
        Args:
            context: Context dictionary with student state
            
        Returns:
            Recommended action name
        """
        # Simple recommendation based on effectiveness
        category = context.get("category", "initiative")
        
        effective_actions = self.get_most_effective_actions(category, top_k=1)
        
        if effective_actions:
            return effective_actions[0][0]
        
        # Fallback to any action in category
        actions = self.get_action_by_category(category)
        return actions[0] if actions else None


if __name__ == "__main__":
    # Simple test
    pag = PedagogicalActionGraph()
    
    # Record some usage
    pag.record_action_usage(ActionType.PROVIDING_INFO.value, effectiveness=0.8)
    pag.record_action_usage(ActionType.PROVIDING_INFO.value, effectiveness=0.9)
    pag.record_action_usage(ActionType.EMOTIONAL_SUPPORT.value, effectiveness=0.7)
    
    # Get most effective
    effective = pag.get_most_effective_actions(top_k=3)
    print(f"Most effective actions: {effective}")
    
    # Get related actions
    related = pag.get_related_actions(ActionType.PROVIDING_INFO.value)
    print(f"Related actions: {related}")
    
    # Recommend action
    recommendation = pag.recommend_action({"category": "initiative"})
    print(f"Recommended action: {recommendation}")
