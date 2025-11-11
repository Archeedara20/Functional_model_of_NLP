"""
Microphone Diagnostic Tool
Run this to test your microphone setup
"""

import speech_recognition as sr

print("="*70)
print("           🎤 MICROPHONE DIAGNOSTIC TOOL")
print("="*70 + "\n")

# List all available microphones
print("📋 Available Microphones:")
print("-" * 70)
mic_list = sr.Microphone.list_microphone_names()
for i, mic_name in enumerate(mic_list):
    print(f"  [{i}] {mic_name}")
print("-" * 70)

# Get default microphone
print(f"\n✓ Default microphone index: 0")
print(f"  Device: {mic_list[0] if mic_list else 'None'}")

# Test microphone
print("\n" + "="*70)
print("🧪 MICROPHONE TEST")
print("="*70)

recognizer = sr.Recognizer()

# Try each microphone
for mic_index in range(min(3, len(mic_list))):  # Test first 3 mics
    print(f"\n📍 Testing Microphone [{mic_index}]: {mic_list[mic_index]}")
    print("-" * 70)
    
    try:
        with sr.Microphone(device_index=mic_index) as source:
            print("🔧 Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            print(f"🎤 SPEAK NOW into microphone [{mic_index}]!")
            print("   (Say something like 'hello' or 'testing')")
            
            try:
                # Listen with longer timeout
                audio = recognizer.listen(source, timeout=8, phrase_time_limit=5)
                print("✅ Audio captured! Processing...")
                
                # Try to recognize
                text = recognizer.recognize_google(audio)
                print(f"✅ SUCCESS! Heard: '{text}'")
                print(f"\n🎉 WORKING MICROPHONE FOUND: Index {mic_index}")
                print(f"   Device: {mic_list[mic_index]}")
                print(f"\n💡 Update config.py with: MICROPHONE_INDEX = {mic_index}")
                break
                
            except sr.WaitTimeoutError:
                print("⏱️  Timeout - No speech detected")
                print("   Try speaking louder or closer to the microphone")
                
            except sr.UnknownValueError:
                print("❓ Audio captured but couldn't understand")
                print("   Microphone is working but speech unclear")
                
            except sr.RequestError as e:
                print(f"❌ API Error: {e}")
                
    except Exception as e:
        print(f"❌ Error with microphone [{mic_index}]: {e}")

print("\n" + "="*70)
print("📊 DIAGNOSTIC COMPLETE")
print("="*70)

print("\n💡 TROUBLESHOOTING TIPS:")
print("1. If no microphone worked:")
print("   • Check Windows Sound Settings (Win + I → Sound → Input)")
print("   • Make sure microphone is not muted")
print("   • Try different microphone if available")
print("   • Give Python microphone permissions")
print("")
print("2. If you want to use Gemini API instead:")
print("   • We can integrate Google Gemini for speech recognition")
print("   • This uses cloud processing (more reliable)")
print("   • Requires API key (free tier available)")
print("")
print("3. For now, TEXT MODE works perfectly for your demo!")