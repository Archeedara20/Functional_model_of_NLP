import re

class IntentDetector:
    """Intent detection using pattern matching"""
    
    INTENT_PATTERNS = {
        "turn_on_device": [
            r'\b(turn on|switch on|enable|activate|start)\b.*\b(light|fan|tv|ac|device|lights|fans)\b',
            r'\b(light|fan|tv|ac|lights|fans)\b.*\bon\b'
        ],
        "turn_off_device": [
            r'\b(turn off|switch off|disable|deactivate)\b.*\b(light|fan|tv|ac|device|lights|fans)\b',
            r'\b(light|fan|tv|ac|lights|fans)\b.*\boff\b'
        ],
        "play_music": [
            r'\b(play|start|put on)\b.*\b(music|song|track|playlist)\b',
            r'\bplay\b.*\b(spotify|youtube)\b'
        ],
        "stop_music": [
            r'\b(stop|pause|halt)\b.*\b(music|song|track)\b'
        ],
        "set_alarm": [
            r'\b(set|create|add)\b.*\balarm\b',
            r'\balarm\b.*\b(for|at)\b.*\b(\d+)\b'
        ],
        "get_weather": [
            r'\b(weather|temperature|forecast|rain|sunny|cloudy)\b',
            r'\bhow.*\b(weather|temperature)\b'
        ],
        "get_time": [
            r'\b(time|clock)\b',
            r'\bwhat.*time\b'
        ],
        "adjust_volume": [
            r'\b(volume|louder|quieter|increase|decrease)\b',
            r'\b(turn up|turn down)\b.*\bvolume\b'
        ]
    }
    
    @classmethod
    def detect(cls, text):
        """Detect intent from text using pattern matching"""
        text_lower = text.lower()
        
        for intent, patterns in cls.INTENT_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    return intent
        
        return "unknown"
    
    @classmethod
    def extract_entities(cls, text, intent):
        """Extract relevant entities based on intent"""
        entities = {}
        text_lower = text.lower()
        
        # Extract devices
        devices = ['lights', 'light', 'fans', 'fan', 'tv', 'television', 'ac']
        for device in devices:
            if device in text_lower:
                entities['device'] = device
                break
        
        # Extract time
        time_match = re.search(r'\b(\d{1,2})\s*(am|pm|o\'?clock)?\b', text_lower)
        if time_match and intent == "set_alarm":
            entities['time'] = time_match.group(0)
        
        # Extract location
        if intent == "get_weather":
            location_patterns = [r'\bin\s+([a-z\s]+?)(?:\s|$)', r'\bat\s+([a-z\s]+?)(?:\s|$)']
            for pattern in location_patterns:
                match = re.search(pattern, text_lower)
                if match:
                    entities['location'] = match.group(1).strip()
                    break
        
        return entities