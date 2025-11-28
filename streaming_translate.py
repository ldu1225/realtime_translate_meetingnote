import os
import sys
import queue
import html
import datetime
from google.cloud import speech
from google.cloud import translate_v2 as translate
from dotenv import load_dotenv

# load_dotenv() # Removed to use ADC

# Audio recording parameters
RATE = 16000
CHUNK = int(RATE / 10)  # 100ms

class MicrophoneStream(object):
    """Opens a recording stream as a generator yielding the audio chunks."""
    def __init__(self, rate, chunk):
        self._rate = rate
        self._chunk = chunk
        self._buff = queue.Queue()
        self.closed = True

    def __enter__(self):
        try:
            import pyaudio
            self._pyaudio_module = pyaudio # Store module for callback
            self._audio_interface = pyaudio.PyAudio()
            self._audio_stream = self._audio_interface.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=self._rate,
                input=True,
                frames_per_buffer=self._chunk,
                stream_callback=self._fill_buffer,
            )
            self.closed = False
            return self
        except ImportError:
            print("Error: pyaudio not installed. Please install it to use microphone input.")
            sys.exit(1)
        except Exception as e:
            print(f"Error opening audio stream: {e}")
            sys.exit(1)

    def __exit__(self, type, value, traceback):
        self._audio_stream.stop_stream()
        self._audio_stream.close()
        self.closed = True
        self._buff.put(None)
        self._audio_interface.terminate()

    def _fill_buffer(self, in_data, frame_count, time_info, status_flags):
        """Continuously collect data from the audio stream, into the buffer."""
        self._buff.put(in_data)
        return None, self._pyaudio_module.paContinue

    def generator(self):
        while not self.closed:
            chunk = self._buff.get()
            if chunk is None:
                return
            data = [chunk]
            while True:
                try:
                    chunk = self._buff.get(block=False)
                    if chunk is None:
                        return
                    data.append(chunk)
                except queue.Empty:
                    break
            yield b"".join(data)

def listen_print_loop(responses, translate_client, target_language='en', transcript_file=None):
    """Iterates through server responses and prints them."""
    for response in responses:
        if not response.results:
            continue
        result = response.results[0]
        if not result.alternatives:
            continue

        transcript = result.alternatives[0].transcript
        
        if result.is_final:
            print(f"\nFinal Transcript: {transcript}")
            translation = translate_client.translate(transcript, target_language=target_language)
            translated_text = html.unescape(translation['translatedText'])
            print(f"Final Translation: {translated_text}")
            print("-" * 20)
            if transcript_file:
                transcript_file.write(f"{transcript}\n")
                transcript_file.flush()
        else:
            # Translate partial results for real-time feel
            try:
                translation = translate_client.translate(transcript, target_language=target_language)
                translated_text = html.unescape(translation['translatedText'])
                # Clear line and print partial
                sys.stdout.write("\r" + " " * 100 + "\r") # Clear line
                sys.stdout.write(f"Partial: {transcript} -> {translated_text}")
                sys.stdout.flush()
            except Exception:
                sys.stdout.write(f"\rPartial: {transcript}")
                sys.stdout.flush()

def main():
    print("\n" + "="*50)
    print("  iPECS 팀을 위한 실시간 통번역 데모에 오신 것을 환영합니다!  ")
    print("  iPECS Team, Welcome to Real-time Translation Demo!  ")
    print("="*50 + "\n")

    language_code = "ko-KR"  # Korean
    target_language = "en"   # English

    client = speech.SpeechClient()
    translate_client = translate.Client()

    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        sample_rate_hertz=RATE,
        language_code=language_code,
    )
    streaming_config = speech.StreamingRecognitionConfig(
        config=config, interim_results=True
    )

    # Create transcript file
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"meeting_note_{timestamp}.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        print(f"Transcript will be saved to: {filename}")
        with MicrophoneStream(RATE, CHUNK) as stream:
            audio_generator = stream.generator()
            requests = (
                speech.StreamingRecognizeRequest(audio_content=content)
                for content in audio_generator
            )

            responses = client.streaming_recognize(streaming_config, requests)

            # Now, put the results to use
            print("Listening... Press Ctrl+C to stop.")
            listen_print_loop(responses, translate_client, target_language, f)

if __name__ == "__main__":
    main()
