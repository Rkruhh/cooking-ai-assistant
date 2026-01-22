'use client';

import { useEffect, useState, Suspense } from 'react';
import { useSearchParams } from 'next/navigation';
import Link from 'next/link';
import { useRecipeStore } from '@/store/recipeStore';
import RecipeCard from '@/components/RecipeCard';
import StepDisplay from '@/components/StepDisplay';
import StepNavigator from '@/components/StepNavigator';
import AudioPlayer from '@/components/AudioPlayer';
import { getAudioInstructions, getRecipeById } from '@/lib/api';
import { Recipe } from '@/store/recipeStore';

function RecipeContent() {
  const searchParams = useSearchParams();
  const recipeId = searchParams.get('id');
  const { currentRecipe, recipes, setCurrentRecipe } = useRecipeStore();
  const [currentStep, setCurrentStep] = useState(0);
  const [audioBlob, setAudioBlob] = useState<Blob | null>(null);
  const [isLoadingAudio, setIsLoadingAudio] = useState(false);
  const [isLoadingRecipe, setIsLoadingRecipe] = useState(false);
  const [recipe, setRecipe] = useState<Recipe | null>(null);

  // Check if recipe exists in store
  useEffect(() => {
    if (!recipeId) {
      setRecipe(null);
      return;
    }

    // First check if recipe is in store
    const storeRecipe = currentRecipe?.id === recipeId 
      ? currentRecipe 
      : recipes.find((r) => r.id === recipeId);
    
    if (storeRecipe) {
      setRecipe(storeRecipe);
      return;
    }

    // If not in store, fetch from backend
    setIsLoadingRecipe(true);
    getRecipeById(recipeId)
      .then((fetchedRecipe) => {
        setRecipe(fetchedRecipe);
        setCurrentRecipe(fetchedRecipe);
      })
      .catch((error) => {
        console.error('Error fetching recipe:', error);
        setRecipe(null);
      })
      .finally(() => {
        setIsLoadingRecipe(false);
      });
  }, [recipeId, currentRecipe, recipes, setCurrentRecipe]);

  useEffect(() => {
    if (recipe && recipe.instructions.length > 0) {
      setCurrentStep(0);
    }
  }, [recipe]);

  const handleStepChange = async (step: number) => {
    setCurrentStep(step);
    if (recipe) {
      setIsLoadingAudio(true);
      try {
        const audio = await getAudioInstructions(recipe.id, step);
        setAudioBlob(audio);
      } catch (error) {
        console.error('Error loading audio:', error);
      } finally {
        setIsLoadingAudio(false);
      }
    }
  };

  // Show loading state while fetching recipe
  if (isLoadingRecipe) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 flex flex-col items-center justify-center p-4">
        <div className="text-center">
          <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-orange-500"></div>
          <p className="mt-2 text-brown-600">Loading recipe...</p>
        </div>
      </div>
    );
  }

  // Show message if ID is missing
  if (!recipeId) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 flex flex-col items-center justify-center p-4">
        <div className="text-center">
          <h1 className="text-3xl font-bold text-brown-800 mb-4">
            Please select a recipe first
          </h1>
          <p className="text-brown-600 mb-6">
            You need to select a recipe before viewing it.
          </p>
          <Link
            href="/"
            className="inline-block px-6 py-3 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors font-semibold"
          >
            Go Home
          </Link>
        </div>
      </div>
    );
  }

  // Show error if recipe not found
  if (!recipe) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 flex flex-col items-center justify-center p-4">
        <div className="text-center">
          <h1 className="text-3xl font-bold text-brown-800 mb-4">
            Recipe Not Found
          </h1>
          <p className="text-brown-600 mb-6">
            We couldn't find the recipe you're looking for.
          </p>
          <Link
            href="/"
            className="inline-block px-6 py-3 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors font-semibold"
          >
            Go Home
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 py-8 px-4">
      <div className="max-w-6xl mx-auto">
        <Link
          href="/"
          className="inline-flex items-center gap-2 text-brown-700 hover:text-brown-900 mb-6 transition-colors"
        >
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
          </svg>
          Back to Home
        </Link>

        <div className="mb-8">
          <RecipeCard recipe={recipe} />
        </div>

        <div className="grid md:grid-cols-2 gap-8 mb-8">
          <div className="bg-white rounded-xl shadow-md p-6 border border-cream-200">
            <h2 className="text-2xl font-bold text-brown-800 mb-4">Ingredients</h2>
            <ul className="space-y-2">
              {recipe.ingredients.map((ingredient, index) => (
                <li
                  key={index}
                  className="flex items-start gap-2 text-brown-700"
                >
                  <span className="text-orange-500 mt-1">•</span>
                  <span>{ingredient}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="bg-white rounded-xl shadow-md p-6 border border-cream-200">
            <h2 className="text-2xl font-bold text-brown-800 mb-4">Recipe Info</h2>
            <div className="space-y-3 text-brown-700">
              {recipe.prepTime && (
                <div className="flex items-center gap-2">
                  <span className="font-semibold">Prep Time:</span>
                  <span>{recipe.prepTime} minutes</span>
                </div>
              )}
              {recipe.cookTime && (
                <div className="flex items-center gap-2">
                  <span className="font-semibold">Cook Time:</span>
                  <span>{recipe.cookTime} minutes</span>
                </div>
              )}
              {recipe.servings && (
                <div className="flex items-center gap-2">
                  <span className="font-semibold">Servings:</span>
                  <span>{recipe.servings}</span>
                </div>
              )}
            </div>
          </div>
        </div>

        <div className="mb-8">
          <h2 className="text-3xl font-bold text-brown-800 mb-6 text-center">
            Cooking Instructions
          </h2>
          <StepDisplay
            stepNumber={currentStep + 1}
            instruction={recipe.instructions[currentStep] || ''}
          />
        </div>

        {recipe.instructions.length > 1 && (
          <div className="mb-8">
            <StepNavigator
              currentStep={currentStep}
              totalSteps={recipe.instructions.length}
              onStepChange={handleStepChange}
            />
          </div>
        )}

        {audioBlob && (
          <div className="mb-8">
            <h3 className="text-xl font-semibold text-brown-800 mb-4 text-center">
              Audio Instructions
            </h3>
            <AudioPlayer audioBlob={audioBlob} />
          </div>
        )}

        {isLoadingAudio && (
          <div className="text-center mb-8">
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-orange-500"></div>
            <p className="mt-2 text-brown-600">Loading audio instructions...</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default function RecipePage() {
  return (
    <Suspense fallback={
      <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 flex items-center justify-center">
        <div className="text-center">
          <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-orange-500"></div>
          <p className="mt-2 text-brown-600">Loading recipe...</p>
        </div>
      </div>
    }>
      <RecipeContent />
    </Suspense>
  );
}
