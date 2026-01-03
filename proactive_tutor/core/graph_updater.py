"""
Graph Updater Module
Updates and maintains all three graphs (SKG, IBG, PAG)
"""

from typing import Dict, Any, Optional
from datetime import datetime


class GraphUpdater:
    """
    Centralized module for updating all knowledge graphs
    Maintains consistency across SKG, IBG, and PAG
    """
    
    def __init__(self, skg=None, ibg=None, pag=None):
        """
        Initialize with graph instances
        
        Args:
            skg: Student Knowledge Graph instance
            ibg: Interaction Behavior Graph instance
            pag: Pedagogical Action Graph instance
        """
        self.skg = skg
        self.ibg = ibg
        self.pag = pag
        self.update_log = []
    
    def update_from_interaction(self, interaction_data: Dict[str, Any]) -> Dict[str, bool]:
        """
        Update all graphs based on student interaction
        
        Args:
            interaction_data: Dictionary containing interaction details
                - student_id: str
                - query: str
                - response: str
                - concepts: List[str] (optional)
                - action_type: str (optional)
                
        Returns:
            Dictionary indicating which graphs were updated
        """
        results = {
            "skg_updated": False,
            "ibg_updated": False,
            "pag_updated": False
        }
        
        # Update IBG with interaction event
        if self.ibg:
            self.ibg.add_interaction(
                student_id=interaction_data.get("student_id"),
                action=interaction_data.get("query"),
                timestamp=datetime.now().isoformat()
            )
            results["ibg_updated"] = True
        
        # Update SKG if concepts are identified
        if self.skg and "concepts" in interaction_data:
            for concept in interaction_data["concepts"]:
                self.skg.update_concept_mastery(
                    student_id=interaction_data.get("student_id"),
                    concept=concept,
                    mastery_change=0.1  # Simple increment
                )
            results["skg_updated"] = True
        
        # Update PAG if action was taken
        if self.pag and "action_type" in interaction_data:
            self.pag.record_action_usage(
                action_type=interaction_data["action_type"],
                effectiveness=interaction_data.get("effectiveness", 0.5)
            )
            results["pag_updated"] = True
        
        # Log the update
        self.update_log.append({
            "timestamp": datetime.now().isoformat(),
            "results": results,
            "data": interaction_data
        })
        
        return results
    
    def update_student_knowledge(self, student_id: str, concept: str, 
                                 mastery_level: float) -> bool:
        """
        Update student's knowledge for a specific concept
        
        Args:
            student_id: Student identifier
            concept: Concept name
            mastery_level: New mastery level (0.0 to 1.0)
            
        Returns:
            Success status
        """
        if self.skg:
            return self.skg.set_mastery_level(student_id, concept, mastery_level)
        return False
    
    def get_update_history(self) -> list:
        """
        Retrieve history of graph updates
        
        Returns:
            List of update events
        """
        return self.update_log


if __name__ == "__main__":
    # Simple test
    updater = GraphUpdater()
    result = updater.update_from_interaction({
        "student_id": "student_001",
        "query": "Explain photosynthesis",
        "response": "Photosynthesis is...",
        "concepts": ["photosynthesis", "biology"]
    })
    print(f"Update results: {result}")
