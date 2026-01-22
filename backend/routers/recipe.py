from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from services.recipe_service import RecipeService
from models.recipe_models import (
    RecipeRequest, 
    RecipeResponse, 
    RecipeSearchRequest, 
    RecipeSearchResponse,
    RecipeOptionsRequest,
    RecipeOptionsResponse
)

router = APIRouter()
recipe_service = RecipeService()


@router.post("/generate", response_model=RecipeResponse)
async def generate_recipe(request: RecipeRequest):
    """
    Generate a recipe from ingredients
    """
    try:
        recipe = await recipe_service.generate_recipe(
            ingredients=request.ingredients,
            dietary_preferences=request.dietary_preferences,
            cuisine_type=request.cuisine_type,
            servings=request.servings
        )
        return recipe
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-options", response_model=RecipeOptionsResponse)
async def generate_recipe_options(request: RecipeOptionsRequest):
    """
    Generate multiple recipe options from ingredients
    """
    try:
        recipes = await recipe_service.generate_recipe_options(
            ingredients=request.ingredients,
            dietary_preferences=request.dietary_preferences,
            cuisine_type=request.cuisine_type,
            servings=request.servings,
            num_options=3  # Default to 3, can be made configurable via request if needed
        )
        return RecipeOptionsResponse(recipes=recipes)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{recipe_id}", response_model=RecipeResponse)
async def get_recipe(recipe_id: str):
    """
    Get a recipe by ID
    """
    recipe = await recipe_service.get_recipe(recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe


@router.post("/search", response_model=RecipeSearchResponse)
async def search_recipes(request: RecipeSearchRequest):
    """
    Search recipes by query
    """
    try:
        recipes = await recipe_service.search_recipes(
            query=request.query,
            limit=request.limit
        )
        return RecipeSearchResponse(
            recipes=recipes,
            total=len(recipes)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

