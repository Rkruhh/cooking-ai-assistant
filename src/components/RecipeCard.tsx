'use client';

import { Recipe } from '@/store/recipeStore';
import Link from 'next/link';

interface RecipeCardProps {
  recipe: Recipe;
  onClick?: () => void;
}

export default function RecipeCard({ recipe, onClick }: RecipeCardProps) {
  const handleCardClick = (e: React.MouseEvent) => {
    // If onClick is provided, use it instead of Link navigation
    if (onClick) {
      e.preventDefault();
      onClick();
    }
  };

  const handleLinkClick = (e: React.MouseEvent) => {
    // If onClick is provided, prevent default Link behavior
    if (onClick) {
      e.preventDefault();
      onClick();
    }
  };

  return (
    <div
      onClick={handleCardClick}
      className={`bg-cream-50 rounded-xl shadow-md hover:shadow-xl transition-shadow p-6 border border-cream-200 ${onClick ? 'cursor-pointer' : ''}`}
    >
      <h3 className="text-2xl font-bold text-brown-800 mb-2">{recipe.title}</h3>
      <p className="text-brown-600 mb-4 line-clamp-2">{recipe.description}</p>
      
      <div className="flex flex-wrap gap-4 mb-4 text-sm text-brown-700">
        {recipe.prepTime && (
          <span className="flex items-center gap-1">
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            Prep: {recipe.prepTime}min
          </span>
        )}
        {recipe.cookTime && (
          <span className="flex items-center gap-1">
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            Cook: {recipe.cookTime}min
          </span>
        )}
        {recipe.servings && (
          <span className="flex items-center gap-1">
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
            Serves: {recipe.servings}
          </span>
        )}
      </div>

      <div className="mb-4">
        <h4 className="text-sm font-semibold text-brown-700 mb-2">Ingredients:</h4>
        <ul className="list-disc list-inside text-sm text-brown-600 space-y-1">
          {recipe.ingredients.slice(0, 3).map((ingredient, index) => (
            <li key={index}>{ingredient}</li>
          ))}
          {recipe.ingredients.length > 3 && (
            <li className="text-orange-600 font-medium">
              +{recipe.ingredients.length - 3} more
            </li>
          )}
        </ul>
      </div>

      {onClick ? (
        <button
          onClick={handleLinkClick}
          className="w-full py-2 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors font-medium"
        >
          View Recipe
        </button>
      ) : (
        <Link
          href={`/recipe?id=${recipe.id}`}
          className="inline-block w-full text-center py-2 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors font-medium"
        >
          View Recipe
        </Link>
      )}
    </div>
  );
}
