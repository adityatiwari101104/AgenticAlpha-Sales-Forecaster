import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Import the logic we built in previous steps
from tools import available_tools
from prompts import SYSTEM_PROMPT

# 1. SETUP
load_dotenv()
client = OpenAI(
     base_url="https://openrouter.ai/api/v1",
     api_key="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"
)

def run_predictive_agent(user_input):
    # 1. Initialize with a default message
    agent_thought = "I'm sorry, I couldn't process that request right now." 
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    for i in range(3):
        try:
            response = client.chat.completions.create(
                model="google/gemini-2.0-flash-exp:free", 
                messages=messages
            )
            agent_thought = response.choices[0].message.content
            
            if "Final Answer:" in agent_thought:
                return agent_thought # Return immediately if we have the answer

            # ... (your existing tool calling logic) ...

        except Exception as e:
            return f"Error: {str(e)}"

    # 2. Return whatever the last thought was if the loop finishes
    return agent_thought

