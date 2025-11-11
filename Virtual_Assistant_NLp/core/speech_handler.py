import config

class SpeechHandler:
    """Handle speech input and output"""
    
    def __init__(self):
        self.recognizer = None
        self.tts_engine = None
        self._initialize_components()
    
    def _initialize_components(self):
        """Initialize speech recognition and TTS components"""
        
        # Initialize Text-to-Speech (this always works)
        try:
            import pyttsx3
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', config.TTS_RATE)
            self.tts_engine.setProperty('volume', config.TTS_VOLUME)
            print("✅ Text-to-Speech initialized")
        except Exception as e:
            print(f"⚠️  TTS initialization warning: {e}")
            self.tts_engine = None
        
        # Initialize Speech Recognition (only if voice mode enabled)
        if not config.ENABLE_TEXT_MODE:
            try:
                import speech_recognition as sr
                self.recognizer = sr.Recognizer()
                print("✅ Speech Recognition initialized")
            except Exception as e:
                print(f"⚠️  Speech Recognition initialization warning: {e}")
                print("   Falling back to text mode...")
                config.ENABLE_TEXT_MODE = True
    
    def listen(self):
        """Listen for voice input or get text input"""
        
        # Text mode - simple input
        if config.ENABLE_TEXT_MODE:
            try:
                user_input = input("\nYou: ").strip()
                return user_input if user_input else None
            except EOFError:
                return None
        
        # Voice mode - use microphone
        if self.recognizer is None:
            print("❌ Speech recognition not available. Using text mode.")
            return input("\nYou: ").strip()
        
        try:
            import speech_recognition as sr
            
            with sr.Microphone() as source:
                print("\n🎤 Listening... (speak now)")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                try:
                    audio = self.recognizer.listen(
                        source, 
                        timeout=config.SPEECH_RECOGNITION_TIMEOUT,
                        phrase_time_limit=config.SPEECH_RECOGNITION_PHRASE_TIME_LIMIT
                    )
                    
                    print("🔄 Processing...")
                    text = self.recognizer.recognize_google(audio)
                    print(f"You said: {text}")
                    return text
                    
                except sr.WaitTimeoutError:
                    print("⏱️  No speech detected (timeout)")
                    return None
                except sr.UnknownValueError:
                    print("❌ Could not understand audio. Please try again.")
                    return None
                except sr.RequestError as e:
                    print(f"❌ Speech recognition service error: {e}")
                    return None
                    
        except Exception as e:
            print(f"❌ Microphone error: {e}")
            print("💡 Tip: Make sure your microphone is connected and allowed in system settings")
            
            # Fallback to text mode
            fallback = input("\n   Type your message instead: ").strip()
            return fallback if fallback else None
    
    def speak(self, text):
        """Output text as speech or print"""
        print(f"\n🤖 {config.ASSISTANT_NAME}: {text}")
        
        # Use TTS if available and enabled
        if config.ENABLE_VOICE_OUTPUT and self.tts_engine and not config.ENABLE_TEXT_MODE:
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"   [TTS Error: {e}]")