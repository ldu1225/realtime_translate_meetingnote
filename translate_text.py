import os
from google.cloud import translate_v2 as translate
from dotenv import load_dotenv

# load_dotenv() # Removed to use ADC

def translate_text(text, target_language='en'):
    """Translates text into the target language."""
    translate_client = translate.Client()

    if isinstance(text, bytes):
        text = text.decode("utf-8")

    # Text can also be a sequence of strings, in which case this method
    # will return a sequence of results for each text.
    result = translate_client.translate(text, target_language=target_language)

    print("Text: {}".format(result["input"]))
    print("Translation: {}".format(result["translatedText"]))
    print("Detected source language: {}".format(result["detectedSourceLanguage"]))
    return result["translatedText"]

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        text_to_translate = " ".join(sys.argv[1:])
    else:
        text_to_translate = "안녕하세요, 만나서 반갑습니다."
    
    translate_text(text_to_translate, target_language='en')
