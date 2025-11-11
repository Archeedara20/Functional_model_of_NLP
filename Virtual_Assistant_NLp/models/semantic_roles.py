from dataclasses import dataclass
from typing import Optional
import re

@dataclass
class SemanticRole:
    """Semantic roles structure"""
    agent: Optional[str] = None
    action: Optional[str] = None
    target: Optional[str] = None
    location: Optional[str] = None
    time: Optional[str] = None


class SemanticRoleLabeler:
    """Extract semantic roles (Agent, Action, Target)"""
    
    ACTION_VERBS = [
        'turn', 'switch', 'play', 'stop', 'set', 
        'start', 'open', 'close', 'increase', 'decrease'
    ]
    
    @classmethod
    def label(cls, text, intent):
        """Label semantic roles in the utterance"""
        text_lower = text.lower()
        tokens = text_lower.split()
        
        roles = SemanticRole()
        roles.agent = "user"
        
        # Find action
        for token in tokens:
            if any(verb in token for verb in cls.ACTION_VERBS):
                roles.action = token
                break
        
        # Find target
        targets = ['lights', 'light', 'fans', 'fan', 'tv', 'ac', 'music', 'alarm', 'volume']
        for target in targets:
            if target in text_lower:
                roles.target = target
                break
        
        # Find location
        if 'in' in tokens:
            idx = tokens.index('in')
            if idx + 1 < len(tokens):
                roles.location = tokens[idx + 1]
        
        # Find time
        time_match = re.search(r'\b(\d{1,2})\s*(am|pm)?\b', text_lower)
        if time_match:
            roles.time = time_match.group(0)
        
        return roles