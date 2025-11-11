"""
Virtual Assistant - Main Entry Point
Run this file to start the assistant
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config
from core.speech_handler import SpeechHandler
from core.nlp_engine import NLPEngine
from utils.helpers import print_header, print_analysis


class VirtualAssistant:
    """Main Virtual Assistant Class"""
    
    def __init__(self):
        print("🔧 Initializing Virtual Assistant...")
        self.speech_handler = SpeechHandler()
        self.nlp_engine = NLPEngine()
        self.running = False
        print("✅ Initialization complete!\n")
    
    def start(self):
        """Start the virtual assistant"""
        print_header()
        
        # Display mode information
        if config.ENABLE_TEXT_MODE:
            print("📝 Running in TEXT MODE (no voice)")
            print("   To enable voice: Set ENABLE_TEXT_MODE=False in config.py")
        else:
            print("🎤 Running in VOICE MODE")
            print("   Speak clearly into your microphone")
        
        print(f"\n💡 I'm {config.ASSISTANT_NAME}, your virtual assistant!")
        print("   Say 'quit', 'exit', or 'goodbye' to stop\n")
        print("="*70)
        
        # Greet the user
        self.speech_handler.speak(f"Hello! I'm {config.ASSISTANT_NAME}. How can I help you?")
        
        self.running = True
        self.run()
    
    def run(self):
        """Main conversation loop"""
        while self.running:
            try:
                # Listen for input
                user_input = self.speech_handler.listen()
                
                if not user_input:
                    continue
                
                # Check for exit commands
                if user_input.lower() in ['quit', 'exit', 'stop', 'goodbye', 'bye']:
                    self.speech_handler.speak("Goodbye! Have a great day!")
                    self.running = False
                    break
                
                # Process input through NLP pipeline
                analysis = self.nlp_engine.analyze(user_input)
                response = self.nlp_engine.execute_action(analysis)
                
                # Display analysis if debug mode is on
                if config.DEBUG_MODE:
                    analysis_dict = {
                        'analysis': {
                            'speech_act': analysis.speech_act,
                            'intent': analysis.intent,
                            'confidence': analysis.confidence,
                            'is_polite': analysis.is_polite,
                            'semantic_roles': {
                                'agent': analysis.semantic_roles.agent,
                                'action': analysis.semantic_roles.action,
                                'target': analysis.semantic_roles.target,
                            },
                            'entities': analysis.entities
                        }
                    }
                    print_analysis(analysis_dict)
                
                # Speak the response
                self.speech_handler.speak(response)
                
            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupted by user")
                self.speech_handler.speak("Goodbye!")
                self.running = False
                
            except Exception as e:
                print(f"\n❌ Error: {e}")
                if config.DEBUG_MODE:
                    import traceback
                    traceback.print_exc()


def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = ['speech_recognition', 'pyttsx3']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("\n❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Install them using:")
        print("   pip install -r requirements.txt")
        return False
    
    return True


def main():
    """Main function"""
    try:
        # Check dependencies
        if not check_dependencies():
            sys.exit(1)
        
        # Start the assistant
        assistant = VirtualAssistant()
        assistant.start()
        
    except Exception as e:
        print(f"\n❌ Failed to start assistant: {e}")
        print("\n💡 Troubleshooting:")
        print("   1. Make sure all dependencies are installed:")
        print("      pip install -r requirements.txt")
        print("   2. For voice mode, ensure your microphone is working")
        print("   3. For text mode, set ENABLE_TEXT_MODE=True in config.py")


if __name__ == "__main__":
    main()