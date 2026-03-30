import os
from dotenv import load_dotenv
import anthropic
import streamlit as st

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

st.title("Meeting Summarizer")
st.write("Paste your meeting notes below and get an instant executive summary.")

notes = st.text_area("Meeting notes", height=300, placeholder="Paste your notes here...")

if st.button("Summarize"):
    if not notes.strip():
        st.warning("Please paste some notes first.")
    else:
        with st.spinner("Summarizing..."):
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
        st.markdown(response.content[0].text)
