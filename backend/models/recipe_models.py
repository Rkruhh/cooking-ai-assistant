from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Ingredient(BaseModel):
    name: str
    amount: Optional[str] = None
    unit: Optional[str] = None


class RecipeRequest(BaseModel):
    ingredients: List[str] = Field(..., description="List of ingredient names")
    dietary_preferences: Optional[List[str]] = Field(default=[], description="Dietary preferences or restrictions")
    cuisine_type: Optional[str] = Field(default=None, description="Preferred cuisine type")
    servings: Optional[int] = Field(default=4, description="Number of servings")


class RecipeResponse(BaseModel):
    id: str
    title: str
    description: str
    ingredients: List[str]
    instructions: List[str]
    prep_time: Optional[int] = Field(None, description="Preparation time in minutes")
    cook_time: Optional[int] = Field(None, description="Cooking time in minutes")
    servings: Optional[int] = Field(None, description="Number of servings")
    cuisine_type: Optional[str] = None
    difficulty: Optional[str] = None
    created_at: Optional[datetime] = None


class RecipeSearchRequest(BaseModel):
    query: str = Field(..., description="Search query for recipes")
    limit: Optional[int] = Field(default=10, description="Maximum number of results")


class RecipeSearchResponse(BaseModel):
    recipes: List[RecipeResponse]
    total: int


class RecipeOptionsRequest(BaseModel):
    ingredients: List[str] = Field(..., description="List of ingredient names")
    dietary_preferences: Optional[List[str]] = Field(default=[], description="Dietary preferences or restrictions")
    cuisine_type: Optional[str] = Field(default=None, description="Preferred cuisine type")
    servings: Optional[int] = Field(default=4, description="Number of servings")


class RecipeOptionsResponse(BaseModel):
    recipes: List[RecipeResponse]

