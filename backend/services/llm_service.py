import os
from typing import List, Optional
from openai import OpenAI
import json

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class LLMService:
    """Service for interacting with Large Language Models"""
    
    def __init__(self):
        self.model = os.getenv("LLM_MODEL", "gpt-4o-mini")
        self.temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))
    
    async def generate_recipe(
        self,
        ingredients: List[str],
        dietary_preferences: Optional[List[str]] = None,
        cuisine_type: Optional[str] = None,
        servings: int = 4
    ) -> dict:
        """
        Generate a recipe from ingredients using LLM
        """
        dietary_str = f"Dietary preferences: {', '.join(dietary_preferences)}. " if dietary_preferences else ""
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
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a professional chef and recipe creator. Always respond with valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            recipe_data = json.loads(content)
            
            # Generate a unique ID
            import time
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
        num_options: int = 3
    ) -> dict:
        """
        Generate 3-5 recipe options from ingredients using LLM
        Returns multiple recipe variations
        """
        import time
        
        dietary_str = f"Dietary preferences: {', '.join(dietary_preferences)}. " if dietary_preferences else ""
        cuisine_str = f"Cuisine type: {cuisine_type}. " if cuisine_type else ""
        
        # Ensure num_options is between 3 and 5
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
        }},
        ...
    ]
}}

Return only the JSON object, no other text."""

        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a professional chef and recipe creator. You MUST respond with valid JSON only. No markdown, no code blocks, just pure JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            # Remove markdown code blocks if present
            content = content.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()
            
            result = json.loads(content)
            
            # Validate structure
            if "recipes" not in result or not isinstance(result["recipes"], list):
                raise ValueError("Invalid response format: missing 'recipes' array")
            
            # Add unique IDs to each recipe
            timestamp = int(time.time() * 1000)
            for index, recipe in enumerate(result["recipes"]):
                recipe["id"] = f"recipe-{timestamp}-{index}"
            
            return result
            
        except (json.JSONDecodeError, ValueError, KeyError) as e:
            # Retry once with a stricter prompt
            try:
                stricter_prompt = f"""You MUST return valid JSON only. Generate {num_options} different recipe options using these ingredients: {', '.join(ingredients)}.

{dietary_str}{cuisine_str}Number of servings: {servings}

CRITICAL: Return ONLY a JSON object with this EXACT structure. No markdown, no explanations, no code blocks:
{{
    "recipes": [
        {{
            "title": "string",
            "description": "string",
            "ingredients": ["string"],
            "instructions": ["string"],
            "prep_time": number,
            "cook_time": number,
            "servings": number,
            "cuisine_type": "string",
            "difficulty": "string"
        }}
    ]
}}

Return pure JSON only."""

                response = client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a JSON-only API. You MUST return valid JSON. No markdown, no code blocks, no explanations. Only JSON."},
                        {"role": "user", "content": stricter_prompt}
                    ],
                    temperature=self.temperature * 0.8,  # Lower temperature for stricter output
                    response_format={"type": "json_object"}
                )
                
                content = response.choices[0].message.content
                content = content.strip()
                if content.startswith("```json"):
                    content = content[7:]
                if content.startswith("```"):
                    content = content[3:]
                if content.endswith("```"):
                    content = content[:-3]
                content = content.strip()
                
                result = json.loads(content)
                
                # Validate structure
                if "recipes" not in result or not isinstance(result["recipes"], list):
                    raise ValueError("Invalid response format after retry: missing 'recipes' array")
                
                # Add unique IDs to each recipe
                timestamp = int(time.time() * 1000)
                for index, recipe in enumerate(result["recipes"]):
                    recipe["id"] = f"recipe-{timestamp}-{index}"
                
                return result
                
            except Exception as retry_error:
                raise Exception(f"Error generating recipe options after retry: {str(retry_error)}")
        except Exception as e:
            raise Exception(f"Error generating recipe options: {str(e)}")
    
    async def extract_ingredients(self, text: str) -> List[str]:
        """
        Extract ingredients from transcribed text using LLM
        """
        prompt = f"""Extract all ingredients mentioned in the following text. Return only a JSON array of ingredient names.

Text: {text}

Return format: {{"ingredients": ["ingredient1", "ingredient2", ...]}}

Only return valid JSON with an array of ingredient names."""

        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a food ingredient extractor. Extract only ingredient names from text. Return valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            result = json.loads(content)
            
            return result.get("ingredients", [])
            
        except Exception as e:
            raise Exception(f"Error extracting ingredients: {str(e)}")
    
    async def transcribe_audio(self, audio_file_path: str) -> str:
        """
        Transcribe audio file using Whisper API
        """
        try:
            with open(audio_file_path, "rb") as audio_file:
                transcript = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    language="en"
                )
                return transcript.text
        except Exception as e:
            raise Exception(f"Error transcribing audio: {str(e)}")

