"""
Base Agent Biography Class

Defines the structure and interface for all agent biographies in the system.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional


class BaseAgent(ABC):
    """Base class for all agent biographies"""
    
    def __init__(self):
        self.name = self.get_name()
        self.role = self.get_role()
        self.description = self.get_description()
        self.responsibilities = self.get_responsibilities()
        self.system_prompt = self.get_system_prompt()
        self.human_review_prompt = self.get_human_review_prompt()
        self.approval_criteria = self.get_approval_criteria()
    
    @abstractmethod
    def get_name(self) -> str:
        """Return the agent's name"""
        pass
    
    @abstractmethod
    def get_role(self) -> str:
        """Return the agent's role/title"""
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """Return a description of what this agent does"""
        pass
    
    @abstractmethod
    def get_responsibilities(self) -> List[str]:
        """Return a list of the agent's key responsibilities"""
        pass
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for LLM interactions"""
        pass
    
    @abstractmethod
    def get_human_review_prompt(self) -> str:
        """Return the prompt used when requesting human review"""
        pass
    
    @abstractmethod
    def get_approval_criteria(self) -> List[str]:
        """Return criteria humans should use when reviewing this agent's work"""
        pass
    
    def get_generation_instruction(self, context: Dict) -> str:
        """Generate instruction for LLM based on context and agent's role"""
        return f"Create requirements & acceptance criteria for {context.get('summary', 'the given task')}\n{context.get('description', '')}"
    
    def format_human_review_message(self, custom_message: Optional[str] = None) -> str:
        """Format the message for human review"""
        base_message = custom_message or self.human_review_prompt
        criteria_text = "\n".join([f"• {criterion}" for criterion in self.approval_criteria])
        
        return f"""[{self.role}] {base_message}

**Review Criteria:**
{criteria_text}

Reply with /approve or /reject."""
    
    def __str__(self) -> str:
        return f"{self.name} ({self.role})"
    
    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}: {self.name}>"