'use client';

import { useState } from 'react';

interface IngredientInputCardProps {
  onIngredientsSubmit?: (ingredients: string[]) => void;
  onIngredientAdd?: (ingredient: string) => void;
}

export default function IngredientInputCard({
  onIngredientsSubmit,
  onIngredientAdd,
}: IngredientInputCardProps) {
  const [ingredients, setIngredients] = useState<string[]>([]);
  const [inputValue, setInputValue] = useState('');

  const handleAdd = () => {
    const trimmed = inputValue.trim();
    if (trimmed && !ingredients.includes(trimmed)) {
      const newIngredients = [...ingredients, trimmed];
      setIngredients(newIngredients);
      setInputValue('');
      onIngredientAdd?.(trimmed);
    }
  };

  const handleRemove = (ingredient: string) => {
    setIngredients(ingredients.filter((item) => item !== ingredient));
  };

  const handleSubmit = () => {
    if (ingredients.length > 0) {
      onIngredientsSubmit?.(ingredients);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter') {
      handleAdd();
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto bg-cream-50 rounded-xl shadow-lg p-6 border border-cream-200">
      <h2 className="text-2xl font-semibold text-brown-800 mb-4">
        Add Ingredients
      </h2>
      <div className="flex gap-2 mb-4">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Enter an ingredient..."
          className="flex-1 px-4 py-2 rounded-lg border border-cream-300 focus:outline-none focus:ring-2 focus:ring-orange-500 focus:border-transparent text-brown-800 placeholder-brown-400"
        />
        <button
          onClick={handleAdd}
          className="px-6 py-2 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors font-medium"
        >
          Add
        </button>
      </div>
      {ingredients.length > 0 && (
        <>
          <div className="flex flex-wrap gap-2 mb-4">
            {ingredients.map((ingredient, index) => (
              <span
                key={index}
                className="inline-flex items-center gap-2 px-3 py-1 bg-orange-100 text-brown-800 rounded-full text-sm"
              >
                {ingredient}
                <button
                  onClick={() => handleRemove(ingredient)}
                  className="text-orange-600 hover:text-orange-800 font-bold"
                  aria-label={`Remove ${ingredient}`}
                >
                  ×
                </button>
              </span>
            ))}
          </div>
          <button
            onClick={handleSubmit}
            className="w-full py-3 bg-brown-600 hover:bg-brown-700 text-white rounded-lg transition-colors font-semibold text-lg"
          >
            Generate Recipe
          </button>
        </>
      )}
    </div>
  );
}
