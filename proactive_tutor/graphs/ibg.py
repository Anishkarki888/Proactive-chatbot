"""
Interaction Behavior Graph (IBG)
Records user actions, events, and interaction patterns
INDEPENDENT MODULE - Can be swapped with different implementations
"""

import networkx as nx
from typing import Dict, List, Optional, Any
from datetime import datetime
from collections import defaultdict


class InteractionBehaviorGraph:
    """
    Represents student's interaction history and behavior patterns
    Nodes: Interaction events
    Edges: Sequential relationships
    Attributes: timestamp, action_type, context
    """
    
    def __init__(self):
        """Initialize empty interaction behavior graph"""
        self.student_graphs: Dict[str, nx.DiGraph] = {}  # student_id -> interaction graph
        self.interaction_counts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    
    def initialize_student(self, student_id: str):
        """
        Initialize interaction graph for a new student
        
        Args:
            student_id: Student identifier
        """
        if student_id not in self.student_graphs:
            self.student_graphs[student_id] = nx.DiGraph()
    
    def add_interaction(self, student_id: str, action: str, 
                       timestamp: Optional[str] = None,
                       context: Optional[Dict[str, Any]] = None) -> str:
        """
        Add an interaction event to the graph
        
        Args:
            student_id: Student identifier
            action: Action/event description
            timestamp: ISO format timestamp
            context: Additional context data
            
        Returns:
            Interaction node ID
        """
        if student_id not in self.student_graphs:
            self.initialize_student(student_id)
        
        graph = self.student_graphs[student_id]
        
        # Create unique node ID
        node_id = f"interaction_{graph.number_of_nodes()}"
        
        # Add node with attributes
        graph.add_node(
            node_id,
            action=action,
            timestamp=timestamp or datetime.now().isoformat(),
            context=context or {}
        )
        
        # Connect to previous interaction if exists
        if graph.number_of_nodes() > 1:
            # Get the previous node
            nodes = list(graph.nodes())
            prev_node = nodes[-2]  # Second to last
            graph.add_edge(prev_node, node_id, relationship="followed_by")
        
        # Update interaction counts
        self.interaction_counts[student_id][action] += 1
        
        return node_id
    
    def get_interaction_history(self, student_id: str, limit: Optional[int] = None) -> List[Dict]:
        """
        Get chronological interaction history
        
        Args:
            student_id: Student identifier
            limit: Maximum number of recent interactions to return
            
        Returns:
            List of interaction dictionaries
        """
        if student_id not in self.student_graphs:
            return []
        
        graph = self.student_graphs[student_id]
        nodes = list(graph.nodes())
        
        if limit:
            nodes = nodes[-limit:]
        
        history = []
        for node in nodes:
            interaction = {
                "node_id": node,
                **graph.nodes[node]
            }
            history.append(interaction)
        
        return history
    
    def get_interaction_frequency(self, student_id: str) -> Dict[str, int]:
        """
        Get frequency of different interaction types
        
        Args:
            student_id: Student identifier
            
        Returns:
            Dictionary of action -> count
        """
        return dict(self.interaction_counts.get(student_id, {}))
    
    def get_recent_actions(self, student_id: str, count: int = 5) -> List[str]:
        """
        Get most recent actions
        
        Args:
            student_id: Student identifier
            count: Number of recent actions
            
        Returns:
            List of action strings
        """
        history = self.get_interaction_history(student_id, limit=count)
        return [h.get("action", "") for h in history]
    
    def calculate_engagement_score(self, student_id: str, 
                                   time_window_minutes: int = 30) -> float:
        """
        Calculate engagement score based on recent interactions
        
        Args:
            student_id: Student identifier
            time_window_minutes: Time window for calculation
            
        Returns:
            Engagement score (0.0 to 1.0)
        """
        if student_id not in self.student_graphs:
            return 0.0
        
        graph = self.student_graphs[student_id]
        
        if graph.number_of_nodes() == 0:
            return 0.0
        
        # Simple engagement: interactions per minute
        # TODO: Implement time-based filtering
        total_interactions = graph.number_of_nodes()
        
        # Normalize to 0-1 scale (assume 10 interactions in window = full engagement)
        engagement = min(1.0, total_interactions / 10.0)
        
        return engagement
    
    def detect_patterns(self, student_id: str) -> Dict[str, Any]:
        """
        Detect behavioral patterns
        
        Args:
            student_id: Student identifier
            
        Returns:
            Dictionary of detected patterns
        """
        if student_id not in self.student_graphs:
            return {}
        
        patterns = {
            "most_common_action": None,
            "interaction_count": 0,
            "average_response_time": 0.0
        }
        
        # Find most common action
        freq = self.get_interaction_frequency(student_id)
        if freq:
            patterns["most_common_action"] = max(freq, key=freq.get)
            patterns["interaction_count"] = sum(freq.values())
        
        return patterns
    
    def get_session_duration(self, student_id: str) -> float:
        """
        Calculate total session duration in minutes
        
        Args:
            student_id: Student identifier
            
        Returns:
            Duration in minutes
        """
        history = self.get_interaction_history(student_id)
        
        if len(history) < 2:
            return 0.0
        
        # TODO: Implement actual time calculation
        # For now, return interaction count as proxy
        return len(history) * 2.0  # Assume 2 minutes per interaction


if __name__ == "__main__":
    # Simple test
    ibg = InteractionBehaviorGraph()
    
    # Add interactions
    ibg.add_interaction("student_001", "asked_question", context={"topic": "photosynthesis"})
    ibg.add_interaction("student_001", "received_answer")
    ibg.add_interaction("student_001", "asked_followup")
    ibg.add_interaction("student_001", "asked_question", context={"topic": "respiration"})
    
    # Get history
    history = ibg.get_interaction_history("student_001")
    print(f"Interaction history: {len(history)} events")
    
    # Get patterns
    patterns = ibg.detect_patterns("student_001")
    print(f"Patterns: {patterns}")
    
    # Calculate engagement
    engagement = ibg.calculate_engagement_score("student_001")
    print(f"Engagement score: {engagement:.2f}")
