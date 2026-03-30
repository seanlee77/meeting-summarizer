import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

notes = """
Attendees: Sean, Maria, David
We talked about the Q2 marketing budget. Maria wants to increase spend on LinkedIn ads.
David pushed back saying ROI has been low. Sean suggested we run a 2-week test first.
Maria will set up the test campaign by Friday. David will track the metrics.
Next meeting in 2 weeks to review results.
Also briefly mentioned the new product launch is delayed to July.
"""

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": f"""You are an expert at summarizing business meeting notes for senior executives.

Given the following meeting notes, provide:
1. A 2-sentence executive summary (clear, direct, no jargon)
2. Key decisions made
3. Action items (who does what by when)
4. Open questions or risks that need follow-up

Use a professional but concise tone. Format clearly with headers.

Meeting notes:
{notes}"""
        }
    ]
)

print(response.content[0].text)
