import os
import glob
import vertexai
from vertexai.generative_models import GenerativeModel, Part
from dotenv import load_dotenv

# load_dotenv() # Removed to use ADC

def summarize_meeting(transcript, project_id, location="us-central1"):
    """Summarizes a meeting transcript using Gemini 1.5 Flash."""
    vertexai.init(project=project_id, location=location)
    # User requested Gemini 2.5 Flash.
    model = GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    Please summarize the following meeting transcript. 
    Provide a concise summary, key decision points, and action items.
    The response should be in Korean.

    Transcript:
    {transcript}
    """

    response = model.generate_content(prompt)
    print("Summary:")
    print(response.text)
    return response.text

if __name__ == "__main__":
    import sys
    print("\n" + "="*50)
    print("  iPECS 팀을 위한 회의 요약 데모에 오신 것을 환영합니다!  ")
    print("  iPECS Team, Welcome to Meeting Summarization Demo!  ")
    print("="*50 + "\n")

    project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
    if len(sys.argv) > 1:
        transcript_path = sys.argv[1]
        with open(transcript_path, "r", encoding="utf-8") as f:
            transcript = f.read()
        summarize_meeting(transcript, project_id)
    else:
        # List available transcript files
        files = glob.glob("meeting_note_*.txt")
        if not files:
            print("No meeting notes found. Please run streaming_translate.py first.")
            # Fallback to sample
            sample_transcript = """
            A: 안녕하세요, 오늘 회의를 시작하겠습니다.
            B: 네, 안녕하세요. 오늘 논의할 안건은 새로운 마케팅 전략입니다.
            A: 맞습니다. 우리는 소셜 미디어 광고를 늘려야 한다고 생각합니다.
            B: 동의합니다. 예산을 20% 증액하는 것이 어떨까요?
            A: 좋은 생각입니다. 제가 다음 주까지 예산안을 작성하겠습니다.
            B: 알겠습니다. 그럼 다음 회의는 다음 주 목요일에 하죠.
            """
            print("Using sample transcript for demonstration.")
            summarize_meeting(sample_transcript, project_id)
        else:
            print("Available meeting notes:")
            for i, f in enumerate(files):
                print(f"[{i}] {f}")
            
            try:
                choice = int(input(f"Select a file index (0-{len(files)-1}): "))
                if 0 <= choice < len(files):
                    with open(files[choice], "r", encoding="utf-8") as f:
                        transcript = f.read()
                    print(f"Summarizing {files[choice]}...")
                    summarize_meeting(transcript, project_id)
                else:
                    print("Invalid choice.")
            except ValueError:
                print("Invalid input.")
