"""
Agent Biographies Module

This module contains structured biographies for each agent in the Art Expert system.
Each agent bio defines their role, responsibilities, prompts, and behavior patterns.
"""

from .base_agent import BaseAgent
from .curator import CuratorAgent
from .critic import CriticAgent

__all__ = ['BaseAgent', 'CuratorAgent', 'CriticAgent']