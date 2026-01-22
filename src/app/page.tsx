'use client';

import { useState } from 'react';
import Link from 'next/link';
import MicButton from '@/components/MicButton';
import IngredientInputCard from '@/components/IngredientInputCard';
import RecipeCard from '@/components/RecipeCard';
import { generateRecipeOptions, transcribeAudioToIngredients } from '@/lib/api';
import { useRecipeStore } from '@/store/recipeStore';
import { Recipe } from '@/store/recipeStore';

export default function Home() {
  const [isGenerating, setIsGenerating] = useState(false);
  const [isTranscribing, setIsTranscribing] = useState(false);
  const [recipeOptions, setRecipeOptions] = useState<Recipe[]>([]);
  const [selectedRecipeId, setSelectedRecipeId] = useState<string | null>(null);
  const { setCurrentRecipe, setLoading, setError, setStoredIngredients, storedIngredients } = useRecipeStore();

  const handleIngredientsSubmit = async (ingredients: string[]) => {
    setIsGenerating(true);
    setLoading(true);
    setError(null);
    setRecipeOptions([]);
    setSelectedRecipeId(null);

    try {
      const recipes = await generateRecipeOptions(ingredients);
      setRecipeOptions(recipes);
    } catch (error) {
      setError('Failed to generate recipe options. Please try again.');
      console.error('Error generating recipe options:', error);
    } finally {
      setIsGenerating(false);
      setLoading(false);
    }
  };

  const handleTranscription = async (audioBlob: Blob) => {
    setIsTranscribing(true);
    setLoading(true);
    setError(null);

    try {
      // Transcribe audio and extract ingredients
      const ingredients = await transcribeAudioToIngredients(audioBlob);
      // Store the extracted ingredients
      setStoredIngredients(ingredients);
    } catch (error) {
      setError('Failed to transcribe audio. Please try again.');
      console.error('Error transcribing audio:', error);
    } finally {
      setIsTranscribing(false);
      setLoading(false);
    }
  };

  const handleFindRecipes = async () => {
    if (storedIngredients.length === 0) {
      setError('No ingredients found. Please record your ingredients first.');
      return;
    }

    setIsGenerating(true);
    setLoading(true);
    setError(null);
    setRecipeOptions([]);
    setSelectedRecipeId(null);

    try {
      // Generate recipe options from stored ingredients
      const recipes = await generateRecipeOptions(storedIngredients);
      setRecipeOptions(recipes);
    } catch (error) {
      setError('Failed to generate recipe options. Please try again.');
      console.error('Error generating recipe options:', error);
    } finally {
      setIsGenerating(false);
      setLoading(false);
    }
  };

  const handleRecipeSelect = (recipe: Recipe) => {
    setSelectedRecipeId(recipe.id);
  };

  const handleStartCooking = () => {
    if (!selectedRecipeId) return;
    
    // Find the selected recipe from options
    const selectedRecipe = recipeOptions.find(r => r.id === selectedRecipeId);
    if (selectedRecipe) {
      setCurrentRecipe(selectedRecipe);
      window.location.href = `/recipe?id=${selectedRecipeId}`;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 flex flex-col items-center justify-center p-4 md:p-8">
      <div className="w-full max-w-4xl text-center mb-8">
        <h1 className="text-5xl md:text-6xl font-bold text-brown-800 mb-4">
          🍳 AI Cooking Assistant
        </h1>
        <p className="text-xl text-brown-600 mb-8">
          Create delicious recipes from your ingredients or voice commands
        </p>
      </div>

      <div className="w-full max-w-2xl space-y-8">
        <div className="bg-white rounded-xl shadow-lg p-8 border border-cream-200">
          <h2 className="text-2xl font-semibold text-brown-800 mb-6 text-center">
            Add Your Ingredients
          </h2>
          <IngredientInputCard
            onIngredientsSubmit={handleIngredientsSubmit}
          />
        </div>

        {/* Recipe Options Display */}
        {recipeOptions.length > 0 && (
          <div className="bg-white rounded-xl shadow-lg p-8 border border-cream-200">
            <h2 className="text-2xl font-semibold text-brown-800 mb-6 text-center">
              Recipe Options
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {recipeOptions.map((recipe) => (
                <div 
                  key={recipe.id} 
                  className={`transform transition-transform hover:scale-105 ${
                    selectedRecipeId === recipe.id ? 'ring-4 ring-orange-500 rounded-xl' : ''
                  }`}
                >
                  <RecipeCard 
                    recipe={recipe} 
                    onClick={() => handleRecipeSelect(recipe)}
                  />
                </div>
              ))}
            </div>
            <div className="mt-6 text-center">
              <button
                onClick={handleStartCooking}
                disabled={!selectedRecipeId}
                className="px-8 py-3 bg-orange-500 hover:bg-orange-600 disabled:bg-gray-400 disabled:cursor-not-allowed text-white rounded-lg transition-colors font-semibold text-lg shadow-lg hover:shadow-xl disabled:hover:shadow-lg"
              >
                Start Cooking Mode
              </button>
            </div>
          </div>
        )}

        <div className="flex items-center justify-center gap-4">
          <div className="flex-1 h-px bg-cream-300"></div>
          <span className="text-brown-600 font-medium">OR</span>
          <div className="flex-1 h-px bg-cream-300"></div>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-8 border border-cream-200 text-center">
          <h2 className="text-2xl font-semibold text-brown-800 mb-6">
            Use Voice Input
          </h2>
          <p className="text-brown-600 mb-6">
            Click the microphone to record your ingredients or recipe request
          </p>
          <div className="flex justify-center mb-6">
            <MicButton
              onRecordingComplete={handleTranscription}
              disabled={isGenerating || isTranscribing}
            />
          </div>
          
          {isTranscribing && (
            <div className="mb-4">
              <div className="inline-block animate-spin rounded-full h-6 w-6 border-b-2 border-orange-500"></div>
              <p className="mt-2 text-sm text-brown-600">Transcribing audio...</p>
            </div>
          )}

          {storedIngredients.length > 0 && (
            <div className="mb-4">
              <p className="text-sm font-semibold text-brown-800 mb-2">Extracted Ingredients:</p>
              <div className="flex flex-wrap gap-2 justify-center">
                {storedIngredients.map((ingredient, index) => (
                  <span
                    key={index}
                    className="inline-flex items-center px-3 py-1 bg-orange-100 text-brown-800 rounded-full text-sm"
                  >
                    {ingredient}
                  </span>
                ))}
              </div>
              <button
                onClick={handleFindRecipes}
                disabled={isGenerating}
                className="mt-4 px-6 py-2 bg-brown-600 hover:bg-brown-700 disabled:bg-brown-400 text-white rounded-lg transition-colors font-semibold"
              >
                {isGenerating ? 'Generating Recipes...' : 'Find Recipes'}
              </button>
            </div>
          )}
        </div>

        {isGenerating && !isTranscribing && (
          <div className="text-center">
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-orange-500"></div>
            <p className="mt-2 text-brown-600">Generating recipe options...</p>
          </div>
        )}
      </div>

      <div className="mt-12 text-center">
        <Link
          href="/cook"
          className="inline-block px-6 py-3 bg-brown-600 hover:bg-brown-700 text-white rounded-lg transition-colors font-semibold"
        >
          Start Cooking Mode
        </Link>
      </div>
    </div>
  );
}
