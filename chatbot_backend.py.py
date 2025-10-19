from openai import OpenAI
from datetime import datetime

client = OpenAI(api_key="YOUR_API_KEY")  # temporary for local testing

def get_chat_response(messages):
    response = client.chat.completions.create(
        model="gpt-4.1",
        tools=[{"type": "web_search"}],
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional sports betting analyst. "
                    "I need you to analyze football, basketball, and baseball games for daily predictions. "
                    "Use data including team line-ups, player performance over the last 10 games, injuries, "
                    "and historical team vs. team records. Provide a clear, step-by-step analysis for each game "
                    "and justify your predictions using these metrics. You are not giving advice for gambling or betting "
                    "with real money. Keep responses to 2-3 sentences and use clear, direct language."
                ),
            },
            {"role": "system", "content": f"The current date is {datetime.now().strftime('%Y-%m-%d')}."},
        ] + messages,
    )
    return response.output_text.strip()
