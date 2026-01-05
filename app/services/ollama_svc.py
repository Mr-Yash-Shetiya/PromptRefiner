import httpx
import json
from app.core.config import settings

class OllamaService:
    def __init__(self):
        self.url = f"{settings.OLLAMA_URL}/api/generate"
        self.model = "llama3.2:latest"

    async def extract_context(self, raw_text: str) -> dict:
        # This is your "Context Extraction Engine" prompt
        # Updated System Prompt in ollama_svc.py
        system_prompt = (
            """
            You are a transcript editor. Your task is to transform raw, unstructured transcripts into a structured JSON response.

            Instructions:
            1. Clean the transcript: Remove filler words, eliminate redundancy, correct grammar/spelling, and preserve meaning.
            2. Extract context: Summarize the intent, identify key entities, list action items (with owner and deadline if mentioned), and list decisions made.

            Output Format (Strict JSON):
            {
                "intent_summary": "Short summary of the conversation intent",
                "refined_text": "The cleaned and polished transcript",
                "key_entities": ["List", "of", "important", "names", "or", "terms"],
                "action_items": [
                    {"task": "Description of task", "owner": "Name or Unassigned", "deadline": "Date or TBD"}
                ],
                "decisions_made": ["List", "of", "agreed", "points"]
            }

            Do not include any preamble, explanations, or code blocks. Return only the JSON object.
            """
        )

        payload = {
            "model": self.model,
            "prompt": raw_text,
            "system": system_prompt,
            "stream": False,
            "format": "json" # Ensures Ollama returns valid JSON
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(self.url, json=payload, timeout=60.0)
            data = response.json()

            # 1. Check if Ollama returned an error field
            if "error" in data:
                raise Exception(f"Ollama Error: {data['error']}")

            # 2. Safely get the 'response' key
            ai_response_string = data.get("response")
            if not ai_response_string:
                # Debug: Print the whole data to see what Ollama actually sent
                print(f"DEBUG: Full Ollama Response: {data}")
                raise Exception("AI did not return a 'response' key. Check terminal logs.")

            return json.loads(ai_response_string)