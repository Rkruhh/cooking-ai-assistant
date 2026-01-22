import { create } from 'zustand';

export interface Recipe {
  id: string;
  title: string;
  description: string;
  ingredients: string[];
  instructions: string[];
  prepTime?: number;
  cookTime?: number;
  servings?: number;
}

interface RecipeState {
  currentRecipe: Recipe | null;
  recipes: Recipe[];
  storedIngredients: string[];
  isLoading: boolean;
  error: string | null;
  setCurrentRecipe: (recipe: Recipe | null) => void;
  addRecipe: (recipe: Recipe) => void;
  setStoredIngredients: (ingredients: string[]) => void;
  clearStoredIngredients: () => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  clearError: () => void;
}

export const useRecipeStore = create<RecipeState>((set) => ({
  currentRecipe: null,
  recipes: [],
  storedIngredients: [],
  isLoading: false,
  error: null,
  setCurrentRecipe: (recipe) => set({ currentRecipe: recipe }),
  addRecipe: (recipe) => set((state) => ({ recipes: [...state.recipes, recipe] })),
  setStoredIngredients: (ingredients) => set({ storedIngredients: ingredients }),
  clearStoredIngredients: () => set({ storedIngredients: [] }),
  setLoading: (loading) => set({ isLoading: loading }),
  setError: (error) => set({ error }),
  clearError: () => set({ error: null }),
}));
