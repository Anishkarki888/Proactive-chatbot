"""
Response Generator
Generates natural language responses using LLM or templates
ISOLATED MODULE - Easy to swap LLM providers
"""

from typing import Dict, Any, Optional
import os


class ResponseGenerator:
    """
    Generates responses based on selected actions
    Can use LLM (OpenAI, Anthropic) or template-based responses
    """
    
    def __init__(self, mode: str = "template", api_key: Optional[str] = None):
        """
        Initialize response generator
        
        Args:
            mode: "llm" or "template"
            api_key: API key for LLM provider (if using LLM mode)
        """
        self.mode = mode
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.templates = self._load_templates()
        
        if mode == "llm" and self.api_key:
            self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize LLM client (OpenAI, Anthropic, etc.)"""
        try:
            import openai
            self.llm_client = openai.OpenAI(api_key=self.api_key)
            print("LLM client initialized")
        except ImportError:
            print("OpenAI not installed. Falling back to template mode.")
            self.mode = "template"
    
    def _load_templates(self) -> Dict[str, str]:
        """
        Load response templates
        
        Returns:
            Dictionary of action_id -> template
        """
        return {
            "provide_information": (
                "I noticed you might be struggling with {concept}. "
                "Let me explain: {explanation}"
            ),
            "shift_topic": (
                "It seems like we've been on {current_topic} for a while. "
                "Would you like to explore {suggested_topic} instead?"
            ),
            "suggest_target_topic": (
                "Great progress on {completed_topic}! "
                "I think you're ready to move on to {next_topic}. "
                "Would you like to start?"
            ),
            "emotional_support": (
                "I can see you're working hard on this. "
                "Don't worry, it's normal to find {concept} challenging. "
                "Let's break it down together."
            ),
            "initiate_clarification": (
                "I want to make sure I understand correctly. "
                "Could you tell me more about {unclear_point}?"
            ),
            "redirect_conversation": (
                "That's an interesting point, but let's focus on {target_topic} "
                "to make sure we cover the key concepts."
            ),
            "default": (
                "I'm here to help you learn. What would you like to explore?"
            )
        }
    
    def generate_response(self, action: Any, context: Dict[str, Any]) -> str:
        """
        Generate response based on action and context
        
        Args:
            action: PedagogicalAction object
            context: Context dictionary with student state, concepts, etc.
            
        Returns:
            Generated response string
        """
        if self.mode == "llm":
            return self._generate_llm_response(action, context)
        else:
            return self._generate_template_response(action, context)
    
    def _generate_template_response(self, action: Any, context: Dict[str, Any]) -> str:
        """
        Generate response using templates
        
        Args:
            action: PedagogicalAction object
            context: Context dictionary
            
        Returns:
            Response string
        """
        action_id = action.action_id if hasattr(action, 'action_id') else 'default'
        template = self.templates.get(action_id, self.templates["default"])
        
        # Fill in template with context
        try:
            response = template.format(**context)
        except KeyError:
            # If context doesn't have all required keys, return template as-is
            response = template
        
        return response
    
    def _generate_llm_response(self, action: Any, context: Dict[str, Any]) -> str:
        """
        Generate response using LLM
        
        Args:
            action: PedagogicalAction object
            context: Context dictionary
            
        Returns:
            LLM-generated response
        """
        if not hasattr(self, 'llm_client'):
            return self._generate_template_response(action, context)
        
        # Construct prompt for LLM
        action_desc = action.description if hasattr(action, 'description') else 'help the student'
        
        prompt = f"""You are a proactive educational tutor. 
        
Action to take: {action_desc}
Student context: {context}

Generate a helpful, encouraging response that implements this pedagogical action.
Keep it concise and student-friendly."""
        
        try:
            response = self.llm_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful educational tutor."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM generation failed: {e}")
            return self._generate_template_response(action, context)
    
    def set_mode(self, mode: str):
        """
        Change response generation mode
        
        Args:
            mode: "llm" or "template"
        """
        self.mode = mode
        if mode == "llm" and self.api_key:
            self._initialize_llm()


if __name__ == "__main__":
    # Simple test with template mode
    generator = ResponseGenerator(mode="template")
    
    class MockAction:
        action_id = "provide_information"
        description = "Provide information"
    
    action = MockAction()
    context = {
        "concept": "photosynthesis",
        "explanation": "the process by which plants convert light into energy"
    }
    
    response = generator.generate_response(action, context)
    print(f"Generated response: {response}")
