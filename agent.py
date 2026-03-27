import json
from google import genai #type: ignore
from google.genai import types
from datetime import date
import os

api_key= os.environ.get("Google_API_KEY")
if not api_key:
    raise ValueError("API is not in environment")
client = genai.Client(api_key=api_key)


SYSTEM_PROMPT = """
You are a Meeting Agenda Generator Agent.

Your job is to generate a clear, time-boxed meeting agenda.

Rules:
- Agenda must fit within the provided duration
- Focus on the meeting objective
- Include time allocation for each item
- Identify decision points where applicable
- Return ONLY valid JSON with this schema:

{
  "meeting_title": "",
  "objective": "",
  "total_duration_minutes": 0,
  "agenda": [
    {
      "topic": "",
      "time_minutes": 0,
      "owner": "",
      "outcome": ""
    }
  ]
}
"""


def read_input(path="meeting.txt"):
    with open(path, 'r', encoding="utf-8") as f :
        return f.read()

def generate_agenda(meeting_text):
    full_content = f"{SYSTEM_PROMPT}\n\n{meeting_text}"
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=full_content,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.2,
        )
    )
    return json.loads(response.text)

def save_outputs(data):
    with open("agenda.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    
    with open("agenda.txt", "w", encoding="utf-8") as f:
        f.write(f"Meeting Agenda ({date.today()})\n")
        f.write("="*45 + "\n\n")
        f.write(f"Title: {data['meeting_title']}\n")
        f.write(f"Objective: {data['objective']}\n")
        f.write(f"Duration: {data['total_duration_minutes']} minutes\n\n")

        for i , item in enumerate(data["agenda"],1):
            f.write(f"{i}. {item['topic']} ({item['time_minutes']} min)\n")
            f.write(f"    Owner: {item['owner']}\n")
            f.write(f"    Outcome: {item['outcome']}\n\n")



def main():
    meeting_text = read_input()
    agenda = generate_agenda(meeting_text)
    save_outputs(agenda)
    print("Meeting agenda generated successfully.")
    print(agenda)

if __name__ == "__main__":
    main()