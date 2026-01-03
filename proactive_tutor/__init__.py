"""
Proactive Educational Tutoring Chatbot
A graph-driven framework for two-sided educational conversations
"""

__version__ = "0.1.0"
__author__ = "Your Team"

from .core.interaction import InteractionModule
from .graphs.skg import StudentKnowledgeGraph
from .graphs.ibg import InteractionBehaviorGraph
from .graphs.pag import PedagogicalActionGraph

__all__ = [
    "InteractionModule",
    "StudentKnowledgeGraph",
    "InteractionBehaviorGraph",
    "PedagogicalActionGraph",
]
