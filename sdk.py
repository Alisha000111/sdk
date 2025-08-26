import os
import requests
import json
from typing import Dict, List, Any
class GeminiAgent:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"
        self.conversation_history = []
    def generate_response(self, prompt: str) -> str:
        """Send prompt to Gemini API and return the response"""
        headers = {
            "Content-Type": "application/json",
        }
        full_prompt = "\n".join([f"User: {msg['user']}\nAssistant: {msg['assistant']}" 
                                for msg in self.conversation_history[-6:]])  # Keep last 6 exchanges
        full_prompt += f"\nUser: {prompt}\nAssistant:"
        payload = {
            "contents": [{
                "parts": [{
                    "text": full_prompt
                }]
            }]
        }
        try:
            response = requests.post(
                f"{self.base_url}?key={self.api_key}",
                headers=headers,
                json=payload
            )
            if response.status_code == 200:
                result = response.json()
                if 'candidates' in result and len(result['candidates']) > 0:
                    text = result['candidates'][0]['content']['parts'][0]['text']
                    self.conversation_history.append({
                        "user": prompt,
                        "assistant": text
                    })
                    return text
                else:
                    return "Sorry, I couldn't generate a response. Please try again."
            else:
                return f"Error: API request failed with status code {response.status_code}" 
        except Exception as e:
            return f"Error: {str(e)}
    def chat(self):
        """Start a chat session with the agent"""
        print("Gemini Agent: Hello! I'm your assistant. Type 'quit' to exit.") 
        while True:
            user_input = input("You: ")   
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Gemini Agent: Goodbye!")
                break
            response = self.generate_response(user_input)
            print(f"Gemini Agent: {response}")
if __name__ == "__main__":
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        api_key = input("Please enter your Gemini API key: ")
    agent = GeminiAgent(api_key)
    agent.chat()