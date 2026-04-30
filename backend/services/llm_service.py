import os
import json
import time
from typing import List, Optional
from google import genai
from google.genai import types


class LLMService:
    """Service for interacting with Gemini via Google AI Studio (free tier)"""

    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = os.getenv("LLM_MODEL", "gemini-2.5-flash")
        self.temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))

    async def generate_recipe(
        self,
        ingredients: List[str],
        dietary_preferences: Optional[List[str]] = None,
        cuisine_type: Optional[str] = None,
        servings: int = 4,
    ) -> dict:
        """Generate a recipe from ingredients using Gemini"""
        dietary_str = (
            f"Dietary preferences: {', '.join(dietary_preferences)}. "
            if dietary_preferences
            else ""
        )
        cuisine_str = f"Cuisine type: {cuisine_type}. " if cuisine_type else ""

        prompt = f"""Generate a detailed recipe using the following ingredients: {', '.join(ingredients)}.

{dietary_str}{cuisine_str}Number of servings: {servings}

Please provide a recipe in JSON format with the following structure:
{{
    "title": "Recipe title",
    "description": "Brief description of the recipe",
    "ingredients": ["ingredient 1", "ingredient 2", ...],
    "instructions": ["Step 1", "Step 2", ...],
    "prep_time": 15,
    "cook_time": 30,
    "servings": 4,
    "cuisine_type": "type",
    "difficulty": "easy/medium/hard"
}}

Make sure the instructions are clear, numbered, and detailed. Return only valid JSON."""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction="You are a professional chef and recipe creator. Always respond with valid JSON only.",
                    temperature=self.temperature,
                    response_mime_type="application/json",
                ),
            )

            recipe_data = json.loads(response.text)
            recipe_data["id"] = f"recipe-{int(time.time() * 1000)}"
            return recipe_data

        except Exception as e:
            raise Exception(f"Error generating recipe: {str(e)}")

    async def generate_recipe_options(
        self,
        ingredients: List[str],
        dietary_preferences: Optional[List[str]] = None,
        cuisine_type: Optional[str] = None,
        servings: int = 4,
        num_options: int = 3,
    ) -> dict:
        """Generate 3-5 recipe options from ingredients using Gemini"""
        dietary_str = (
            f"Dietary preferences: {', '.join(dietary_preferences)}. "
            if dietary_preferences
            else ""
        )
        cuisine_str = f"Cuisine type: {cuisine_type}. " if cuisine_type else ""
        num_options = max(3, min(5, num_options))

        prompt = f"""Generate {num_options} different recipe options using the following ingredients: {', '.join(ingredients)}.

{dietary_str}{cuisine_str}Number of servings: {servings}

Return a JSON object with a "recipes" array containing {num_options} recipe objects. Each recipe must have:
- title: string
- description: string
- ingredients: array of strings
- instructions: array of strings (detailed, numbered steps)
- prep_time: integer (minutes)
- cook_time: integer (minutes)
- servings: integer
- cuisine_type: string
- difficulty: string ("easy", "medium", or "hard")

Make each recipe unique and creative. Return ONLY valid JSON in this exact format:
{{
    "recipes": [
        {{
            "title": "Recipe 1 title",
            "description": "Description",
            "ingredients": ["ingredient1", "ingredient2"],
            "instructions": ["Step 1", "Step 2"],
            "prep_time": 15,
            "cook_time": 30,
            "servings": 4,
            "cuisine_type": "type",
            "difficulty": "easy"
        }}
    ]
}}"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction="You are a professional chef and recipe creator. You MUST respond with valid JSON only.",
                    temperature=self.temperature,
                    response_mime_type="application/json",
                ),
            )

            result = json.loads(response.text)

            if "recipes" not in result or not isinstance(result["recipes"], list):
                raise ValueError("Invalid response format: missing 'recipes' array")

            timestamp = int(time.time() * 1000)
            for index, recipe in enumerate(result["recipes"]):
                recipe["id"] = f"recipe-{timestamp}-{index}"

            return result

        except Exception as e:
            raise Exception(f"Error generating recipe options: {str(e)}")

    async def extract_ingredients(self, text: str) -> List[str]:
        """Extract ingredients from transcribed text using Gemini"""
        prompt = f"""Extract all ingredients mentioned in the following text. Return only a JSON object.

Text: {text}

Return format: {{"ingredients": ["ingredient1", "ingredient2", ...]}}

Only return valid JSON with an array of ingredient names."""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction="You are a food ingredient extractor. Extract only ingredient names from text. Return valid JSON only.",
                    temperature=0.3,
                    response_mime_type="application/json",
                ),
            )

            result = json.loads(response.text)
            return result.get("ingredients", [])

        except Exception as e:
            raise Exception(f"Error extracting ingredients: {str(e)}")

    async def transcribe_audio(self, audio_file_path: str) -> str:
        """Transcribe audio using Gemini's multimodal capabilities"""
        try:
            with open(audio_file_path, "rb") as f:
                audio_bytes = f.read()

            mime_map = {
                ".webm": "audio/webm",
                ".wav": "audio/wav",
                ".mp3": "audio/mpeg",
                ".ogg": "audio/ogg",
                ".m4a": "audio/mp4",
                ".flac": "audio/flac",
            }
            ext = os.path.splitext(audio_file_path)[1].lower()
            mime_type = mime_map.get(ext, "audio/webm")

            response = self.client.models.generate_content(
                model=self.model,
                contents=[
                    types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
                    "Transcribe this audio accurately. Return only the transcribed text, nothing else.",
                ],
                config=types.GenerateContentConfig(temperature=0.1),
            )

            return response.text.strip()

        except Exception as e:
            raise Exception(f"Error transcribing audio: {str(e)}")
