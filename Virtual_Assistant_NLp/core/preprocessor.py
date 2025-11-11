import re

class Preprocessor:
    """Text preprocessing and normalization"""
    
    @staticmethod
    def normalize(text):
        """Normalize user input"""
        if not text:
            return ""
        text = text.lower().strip()
        text = re.sub(r'\s+', ' ', text)
        return text
    
    @staticmethod
    def tokenize(text):
        """Simple tokenization"""
        return text.split()
    
    @staticmethod
    def remove_punctuation(text):
        """Remove punctuation from text"""
        return re.sub(r'[^\w\s]', '', text)