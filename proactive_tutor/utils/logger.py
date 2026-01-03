"""
Logging and monitoring utilities
Provides structured logging for the tutoring system
"""

import logging
import sys
from typing import Optional
from datetime import datetime


def setup_logger(name: str = "proactive_tutor", 
                level: int = logging.INFO,
                log_file: Optional[str] = None) -> logging.Logger:
    """
    Set up a logger with consistent formatting
    
    Args:
        name: Logger name
        level: Logging level
        log_file: Optional file path for logging
        
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Remove existing handlers
    logger.handlers = []
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (optional)
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str = "proactive_tutor") -> logging.Logger:
    """
    Get existing logger or create new one
    
    Args:
        name: Logger name
        
    Returns:
        Logger instance
    """
    logger = logging.getLogger(name)
    
    # If logger has no handlers, set it up
    if not logger.handlers:
        return setup_logger(name)
    
    return logger


class InteractionLogger:
    """
    Specialized logger for interaction events
    Logs structured interaction data
    """
    
    def __init__(self, log_file: Optional[str] = None):
        """
        Initialize interaction logger
        
        Args:
            log_file: Optional file path for logging
        """
        self.logger = setup_logger("interaction_logger", log_file=log_file)
        self.interaction_count = 0
    
    def log_interaction(self, student_id: str, interaction_type: str, 
                       details: dict):
        """
        Log an interaction event
        
        Args:
            student_id: Student identifier
            interaction_type: Type of interaction
            details: Additional details
        """
        self.interaction_count += 1
        
        log_entry = {
            "interaction_id": self.interaction_count,
            "timestamp": datetime.now().isoformat(),
            "student_id": student_id,
            "type": interaction_type,
            "details": details
        }
        
        self.logger.info(f"Interaction: {log_entry}")
    
    def log_proactive_trigger(self, student_id: str, trigger_type: str, 
                             reason: str, confidence: float):
        """
        Log a proactive trigger event
        
        Args:
            student_id: Student identifier
            trigger_type: Type of trigger
            reason: Reason for trigger
            confidence: Confidence score
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "student_id": student_id,
            "trigger_type": trigger_type,
            "reason": reason,
            "confidence": confidence
        }
        
        self.logger.info(f"Proactive Trigger: {log_entry}")
    
    def log_action_selection(self, student_id: str, action: str, 
                            context: dict):
        """
        Log an action selection event
        
        Args:
            student_id: Student identifier
            action: Selected action
            context: Context for selection
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "student_id": student_id,
            "action": action,
            "context": context
        }
        
        self.logger.info(f"Action Selection: {log_entry}")


if __name__ == "__main__":
    # Test logging
    logger = setup_logger("test_logger")
    logger.info("This is an info message")
    logger.warning("This is a warning")
    logger.error("This is an error")
    
    # Test interaction logger
    interaction_logger = InteractionLogger()
    interaction_logger.log_interaction(
        "student_001",
        "query",
        {"question": "What is photosynthesis?"}
    )
    interaction_logger.log_proactive_trigger(
        "student_001",
        "anticipation",
        "Low mastery detected",
        0.8
    )
