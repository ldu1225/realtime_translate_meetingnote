import os
import sys
from translate_text import translate_text
from speech_to_text import transcribe_speech
from summarize_meeting import summarize_meeting
from dotenv import load_dotenv

load_dotenv()

def main():
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
    print(f"Using Project ID: {project_id}")
    print("-" * 20)

    # 1. Text Translation Demo
    print("\n--- 1. Text Translation Demo ---")
    text_to_translate = "안녕하세요, GCP를 활용한 번역 서비스입니다."
    print(f"Original: {text_to_translate}")
    translate_text(text_to_translate, target_language='en')

    # 2. Speech-to-Text Demo (Requires an audio file)
    print("\n--- 2. Speech-to-Text Demo ---")
    # In a real scenario, you would provide an audio file path.
    # For now, we will skip or use a placeholder if no file is provided.
    audio_file = "sample_audio.wav" # User needs to provide this
    if os.path.exists(audio_file):
        print(f"Transcribing {audio_file}...")
        transcript = transcribe_speech(audio_file, project_id)
    else:
        print(f"Audio file {audio_file} not found. Skipping STT demo.")
        transcript = "Sample transcript for demonstration purposes."

    # 3. Meeting Summarization Demo
    print("\n--- 3. Meeting Summarization Demo ---")
    print("Summarizing transcript...")
    summarize_meeting(transcript, project_id)

    print("\n--- Demo Complete ---")
    print("For real-time streaming translation, run: python streaming_translate.py")
    print("Note: streaming_translate.py requires pyaudio and a microphone.")

if __name__ == "__main__":
    main()
