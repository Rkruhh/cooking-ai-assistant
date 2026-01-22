from typing import Optional
from services.recipe_service import RecipeService
from services.tts_service import TTSService
from models.step_models import StepAudioResponse


class StepService:
    """Service for managing recipe steps and generating step audio"""
    
    def __init__(self):
        self.recipe_service = RecipeService()
        self.tts_service = TTSService()
    
    async def get_step_audio(
        self,
        recipe_id: str,
        step_index: int,
        voice: str = "alloy",
        language: str = "en"
    ) -> StepAudioResponse:
        """
        Get audio for a specific recipe step
        """
        # Get recipe
        recipe = await self.recipe_service.get_recipe(recipe_id)
        if not recipe:
            raise ValueError(f"Recipe not found: {recipe_id}")
        
        # Validate step index
        if step_index < 0 or step_index >= len(recipe.instructions):
            raise ValueError(f"Invalid step index: {step_index}")
        
        # Get step instruction
        instruction = recipe.instructions[step_index]
        
        # Generate audio
        audio_data = await self.tts_service.generate_speech(
            text=instruction,
            voice=voice,
            language=language
        )
        
        return StepAudioResponse(
            audio_base64=audio_data["audio_base64"],
            step_number=step_index + 1,
            instruction=instruction,
            duration=audio_data.get("duration")
        )

