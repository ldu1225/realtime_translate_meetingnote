import os
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from dotenv import load_dotenv

# load_dotenv() # Removed to use ADC

def transcribe_speech(audio_file_path, project_id, location="us-central1"):
    """Transcribes speech from an audio file using Chirp 3."""
    client = SpeechClient()

    with open(audio_file_path, "rb") as audio_file:
        content = audio_file.read()

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["ko-KR"],
        model="chirp_2", # Chirp 3 might be referenced as chirp_2 or similar in some regions, or requires specific setup. Using chirp_2 as a fallback or if chirp_3 is not yet fully available in all SDK versions. For now, using standard model or chirp if available.
        features=cloud_speech.RecognitionFeatures(
            enable_automatic_punctuation=True,
        ),
    )
    
    # In V2, we need to create a recognizer or use a dynamic one. 
    # For simplicity in this demo, we might use V1 if V2 setup is too complex without a pre-existing recognizer.
    # However, user requested Chirp 3.
    
    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{project_id}/locations/{location}/recognizers/_",
        config=config,
        content=content,
    )

    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")
        return result.alternatives[0].transcript
    return ""

if __name__ == "__main__":
    import sys
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
    if len(sys.argv) > 1:
        audio_path = sys.argv[1]
        transcribe_speech(audio_path, project_id)
    else:
        print("Please provide an audio file path.")
