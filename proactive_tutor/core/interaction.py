"""
User Interaction Module
Handles user queries and responses, manages interaction logs
"""

from typing import Dict, List, Optional
from datetime import datetime


class InteractionModule:
    """
    Main interface for student interactions
    Processes queries and coordinates with other modules
    """
    
    def __init__(self):
        self.interaction_history: List[Dict] = []
        self.current_session_id: Optional[str] = None
        
    def start_session(self, student_id: str) -> str:
        """
        Start a new tutoring session
        
        Args:
            student_id: Unique identifier for the student
            
        Returns:
            session_id: Unique session identifier
        """
        self.current_session_id = f"{student_id}_{datetime.now().timestamp()}"
        print(f"Session started: {self.current_session_id}")
        return self.current_session_id
    
    def process_query(self, query: str, student_id: str = "default") -> Dict:
        """
        Process a student query and generate response
        
        Args:
            query: Student's question or input
            student_id: Student identifier
            
        Returns:
            Response dictionary with message and metadata
        """
        # Log the interaction
        interaction = {
            "timestamp": datetime.now().isoformat(),
            "student_id": student_id,
            "query": query,
            "type": "student_query"
        }
        self.interaction_history.append(interaction)
        
        # TODO: Integrate with graph_updater, reasoning, proactivity modules
        # For now, return a simple response
        response = {
            "message": f"Received your query: {query}",
            "proactive": False,
            "session_id": self.current_session_id
        }
        
        return response
    
    def get_interaction_log(self) -> List[Dict]:
        """
        Retrieve interaction history
        
        Returns:
            List of interaction events
        """
        return self.interaction_history
    
    def end_session(self):
        """End the current tutoring session"""
        print(f"Session ended: {self.current_session_id}")
        self.current_session_id = None


if __name__ == "__main__":
    # Simple test
    module = InteractionModule()
    module.start_session("student_001")
    response = module.process_query("What is photosynthesis?", "student_001")
    print(response)
