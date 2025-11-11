import re

class PragmaticAnalyzer:
    """Rule-based pragmatic layer for politeness and indirect speech"""
    
    POLITE_MARKERS = [
        'please', 'could you', 'would you', 'can you',
        'may i', 'kindly', 'if you don\'t mind'
    ]
    
    REQUEST_PATTERNS = [
        r'^can you\b', r'^could you\b', r'^would you\b',
        r'^please\b', r'\bplease\b'
    ]
    
    @classmethod
    def is_polite(cls, text):
        """Detect politeness markers"""
        text_lower = text.lower()
        return any(marker in text_lower for marker in cls.POLITE_MARKERS)
    
    @classmethod
    def detect_indirect_request(cls, text):
        """Detect if question is actually a request"""
        text_lower = text.lower()
        return any(re.search(pattern, text_lower) for pattern in cls.REQUEST_PATTERNS)