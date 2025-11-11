from enum import Enum
import re

class SpeechAct(Enum):
    """Speech Act types based on Austin & Searle's theory"""
    REQUEST = "request"
    COMMAND = "command"
    QUESTION = "question"
    INFORM = "inform"
    ACKNOWLEDGE = "acknowledge"
    GREETING = "greeting"
    FAREWELL = "farewell"


class SpeechActClassifier:
    """Classify utterances into speech act categories"""
    
    GREETING_PATTERNS = [
        r'^(hi|hello|hey|greetings|good morning|good evening)\b'
    ]
    
    FAREWELL_PATTERNS = [
        r'\b(bye|goodbye|see you|farewell|take care)\b'
    ]
    
    ACKNOWLEDGE_PATTERNS = [
        r'^(ok|okay|alright|sure|yes|yeah|no|nope|got it)\b'
    ]
    
    @classmethod
    def classify(cls, text, intent, is_polite):
        """Classify speech act based on linguistic features"""
        text_lower = text.lower()
        
        # Check greetings
        if any(re.search(p, text_lower) for p in cls.GREETING_PATTERNS):
            return SpeechAct.GREETING
        
        # Check farewells
        if any(re.search(p, text_lower) for p in cls.FAREWELL_PATTERNS):
            return SpeechAct.FAREWELL
        
        # Check acknowledgments
        if any(re.search(p, text_lower) for p in cls.ACKNOWLEDGE_PATTERNS):
            return SpeechAct.ACKNOWLEDGE
        
        # Check for indirect requests
        if cls._is_indirect_request(text_lower):
            return SpeechAct.REQUEST
        
        # Question markers
        if any(text_lower.startswith(q) for q in ['what', 'when', 'where', 'who', 'why', 'how']):
            if intent == "unknown":
                return SpeechAct.QUESTION
            else:
                return SpeechAct.REQUEST
        
        # Command verbs
        command_verbs = ['turn', 'switch', 'play', 'stop', 'set', 'start']
        if any(text_lower.startswith(verb) for verb in command_verbs):
            return SpeechAct.REQUEST if is_polite else SpeechAct.COMMAND
        
        if intent != "unknown":
            return SpeechAct.REQUEST if is_polite else SpeechAct.COMMAND
        
        return SpeechAct.INFORM
    
    @staticmethod
    def _is_indirect_request(text):
        patterns = [r'^can you\b', r'^could you\b', r'^would you\b', r'^please\b']
        return any(re.search(p, text) for p in patterns)