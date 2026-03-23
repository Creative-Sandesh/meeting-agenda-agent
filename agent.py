import json
from google import genai #type: ignore
from google.genai import types
from datetime import date
import os

api_key= os.environ.get("Google_API_KEY")
if not api_key:
    raise ValueError("API is not in environment")
client = genai.client(api_key=api_key)


def read_input(path="meeting.txt"):
    with open(path, 'r', encoding="utf-8") as f :
        return f.read()

def generate_agenda(meeting_text):
    response = client.models.generate_content(
        model = "gemma-3-27b-it",
        content = meeting_text,
        config = types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            temperature=0.2,
            )
    )
    return json.loads(response)




def main():
    meeting_text = read_input()
    agenda = generate_agenda(meeting_text)
