# Configuration settings for Virtual Assistant

# Speech Recognition Settings
SPEECH_RECOGNITION_TIMEOUT = 5
SPEECH_RECOGNITION_PHRASE_TIME_LIMIT = 10
MICROPHONE_INDEX = None  # None = default microphone

# Text-to-Speech Settings
TTS_RATE = 150  # Speech rate (words per minute)
TTS_VOLUME = 0.9  # Volume (0.0 to 1.0)
TTS_VOICE_INDEX = 0  # 0 = default voice

# Intent Detection Settings
CONFIDENCE_THRESHOLD = 0.7
MAX_INTENT_PATTERNS = 3

# System Settings
DEBUG_MODE = True
ENABLE_VOICE_OUTPUT = True
ENABLE_TEXT_MODE = False  # Set "False" for voice mode, "True" for text mode

# Assistant Settings
ASSISTANT_NAME = "Nova"
WAKE_WORD = "hey nova"

# Supported Intents
SUPPORTED_INTENTS = [
    "turn_on_device",
    "turn_off_device", 
    "play_music",
    "stop_music",
    "set_alarm",
    "get_weather",
    "get_time",
    "adjust_volume"
]

# Supported Devices
SUPPORTED_DEVICES = [
    "lights", "light", "fan", "fans", 
    "tv", "television", "ac", "air conditioner"
]