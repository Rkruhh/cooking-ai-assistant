from typing import List, Optional
from services.llm_service import LLMService
from models.recipe_models import RecipeResponse
import time


class RecipeService:
    """Service for recipe generation and management"""
    
    def __init__(self):
        self.llm_service = LLMService()
        # In-memory storage (in production, use a database)
        self.recipes: dict[str, RecipeResponse] = {}
    
    async def generate_recipe(
        self,
        ingredients: List[str],
        dietary_preferences: Optional[List[str]] = None,
        cuisine_type: Optional[str] = None,
        servings: int = 4
    ) -> RecipeResponse:
        """
        Generate a recipe from ingredients
        """
        # Generate recipe using LLM
        recipe_data = await self.llm_service.generate_recipe(
            ingredients=ingredients,
            dietary_preferences=dietary_preferences,
            cuisine_type=cuisine_type,
            servings=servings
        )
        
        # Create RecipeResponse object
        recipe = RecipeResponse(
            id=recipe_data.get("id", f"recipe-{int(time.time() * 1000)}"),
            title=recipe_data.get("title", "Generated Recipe"),
            description=recipe_data.get("description", ""),
            ingredients=recipe_data.get("ingredients", ingredients),
            instructions=recipe_data.get("instructions", []),
            prep_time=recipe_data.get("prep_time"),
            cook_time=recipe_data.get("cook_time"),
            servings=recipe_data.get("servings", servings),
            cuisine_type=recipe_data.get("cuisine_type", cuisine_type),
            difficulty=recipe_data.get("difficulty")
        )
        
        # Store recipe
        self.recipes[recipe.id] = recipe
        
        return recipe
    
    async def generate_recipe_options(
        self,
        ingredients: List[str],
        dietary_preferences: Optional[List[str]] = None,
        cuisine_type: Optional[str] = None,
        servings: int = 4,
        num_options: int = 3
    ) -> List[RecipeResponse]:
        """
        Generate multiple recipe options from ingredients
        """
        # Generate recipe options using LLM
        result = await self.llm_service.generate_recipe_options(
            ingredients=ingredients,
            dietary_preferences=dietary_preferences,
            cuisine_type=cuisine_type,
            servings=servings,
            num_options=num_options
        )
        
        # Extract recipes from response
        recipes_data = result.get("recipes", [])
        
        # Create RecipeResponse objects and store them
        recipe_responses = []
        for recipe_data in recipes_data:
            recipe = RecipeResponse(
                id=recipe_data.get("id", f"recipe-{int(time.time() * 1000)}"),
                title=recipe_data.get("title", "Generated Recipe"),
                description=recipe_data.get("description", ""),
                ingredients=recipe_data.get("ingredients", ingredients),
                instructions=recipe_data.get("instructions", []),
                prep_time=recipe_data.get("prep_time"),
                cook_time=recipe_data.get("cook_time"),
                servings=recipe_data.get("servings", servings),
                cuisine_type=recipe_data.get("cuisine_type", cuisine_type),
                difficulty=recipe_data.get("difficulty")
            )
            
            # Store recipe in dict
            self.recipes[recipe.id] = recipe
            recipe_responses.append(recipe)
        
        return recipe_responses
    
    async def get_recipe(self, recipe_id: str) -> Optional[RecipeResponse]:
        """
        Get a recipe by ID
        """
        return self.recipes.get(recipe_id)
    
    async def search_recipes(self, query: str, limit: int = 10) -> List[RecipeResponse]:
        """
        Search recipes by query
        """
        # Simple in-memory search (in production, use a proper search engine)
        results = []
        query_lower = query.lower()
        
        for recipe in self.recipes.values():
            if (query_lower in recipe.title.lower() or 
                query_lower in recipe.description.lower() or
                any(query_lower in ing.lower() for ing in recipe.ingredients)):
                results.append(recipe)
                if len(results) >= limit:
                    break
        
        return results

