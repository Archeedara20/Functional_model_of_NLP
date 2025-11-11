from dataclasses import dataclass
from typing import Dict
import config
from core.preprocessor import Preprocessor
from models.speech_act import SpeechActClassifier, SpeechAct
from models.intent_detector import IntentDetector
from models.semantic_roles import SemanticRoleLabeler, SemanticRole
from models.pragmatic import PragmaticAnalyzer

@dataclass
class AnalysisResult:
    """Complete analysis result structure"""
    original_text: str
    speech_act: str
    intent: str
    semantic_roles: SemanticRole
    confidence: float
    is_polite: bool
    entities: Dict[str, str]


class NLPEngine:
    """Main NLP processing engine"""
    
    def __init__(self):
        self.preprocessor = Preprocessor()
        self.conversation_history = []
    
    def analyze(self, user_input):
        """Complete functional analysis of user input"""
        
        # Step 1: Preprocessing
        normalized = self.preprocessor.normalize(user_input)
        
        # Step 2: Pragmatic analysis
        is_polite = PragmaticAnalyzer.is_polite(normalized)
        
        # Step 3: Intent detection
        intent = IntentDetector.detect(normalized)
        entities = IntentDetector.extract_entities(normalized, intent)
        
        # Step 4: Speech act classification
        speech_act = SpeechActClassifier.classify(normalized, intent, is_polite)
        
        # Step 5: Semantic role labeling
        semantic_roles = SemanticRoleLabeler.label(normalized, intent)
        
        # Calculate confidence
        confidence = 0.9 if intent != "unknown" else 0.3
        
        result = AnalysisResult(
            original_text=user_input,
            speech_act=speech_act.value,
            intent=intent,
            semantic_roles=semantic_roles,
            confidence=confidence,
            is_polite=is_polite,
            entities=entities
        )
        
        self.conversation_history.append(result)
        return result
    
    def execute_action(self, analysis):
        """Map intent to action/response"""
        
        intent = analysis.intent
        entities = analysis.entities
        
        # Action responses based on intent
        responses = {
            "turn_on_device": f"Turning on the {entities.get('device', 'device')}.",
            "turn_off_device": f"Turning off the {entities.get('device', 'device')}.",
            "play_music": "Playing music now.",
            "stop_music": "Music stopped.",
            "set_alarm": f"Alarm set for {entities.get('time', 'the specified time')}.",
            "get_weather": f"The weather in {entities.get('location', 'your location')} is sunny and 25 degrees.",
            "get_time": "The current time is 3:45 PM.",
            "adjust_volume": "Volume adjusted.",
        }
        
        if intent in responses:
            return responses[intent]
        
        # Handle greetings/farewells
        if analysis.speech_act == "greeting":
            return f"Hello! I'm {config.ASSISTANT_NAME}. How can I help you?"
        elif analysis.speech_act == "farewell":
            return "Goodbye! Have a great day!"
        
        return "I'm not sure what you want me to do. Could you rephrase that?"