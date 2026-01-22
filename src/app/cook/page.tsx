'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { useRecipeStore } from '@/store/recipeStore';
import StepDisplay from '@/components/StepDisplay';
import StepNavigator from '@/components/StepNavigator';
import AudioPlayer from '@/components/AudioPlayer';
import MicButton from '@/components/MicButton';
import { getAudioInstructions } from '@/lib/api';

export default function CookPage() {
  const { currentRecipe } = useRecipeStore();
  const [currentStep, setCurrentStep] = useState(0);
  const [audioBlob, setAudioBlob] = useState<Blob | null>(null);
  const [isLoadingAudio, setIsLoadingAudio] = useState(false);
  const [isVoiceMode, setIsVoiceMode] = useState(false);

  useEffect(() => {
    if (currentRecipe && currentRecipe.instructions.length > 0) {
      setCurrentStep(0);
      loadAudioForStep(0);
    }
  }, [currentRecipe]);

  const loadAudioForStep = async (step: number) => {
    if (!currentRecipe) return;
    
    setIsLoadingAudio(true);
    try {
      const audio = await getAudioInstructions(currentRecipe.id, step);
      setAudioBlob(audio);
    } catch (error) {
      console.error('Error loading audio:', error);
    } finally {
      setIsLoadingAudio(false);
    }
  };

  const handleStepChange = (step: number) => {
    setCurrentStep(step);
    loadAudioForStep(step);
  };

  const handleVoiceCommand = async (audioBlob: Blob) => {
    // Placeholder for voice command processing
    console.log('Voice command received:', audioBlob);
    // In a real implementation, this would process voice commands
    // like "next step", "previous step", "repeat", etc.
  };

  if (!currentRecipe) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 flex flex-col items-center justify-center p-4">
        <div className="text-center max-w-md">
          <h1 className="text-3xl font-bold text-brown-800 mb-4">
            No Recipe Selected
          </h1>
          <p className="text-brown-600 mb-6">
            Please select a recipe first to start cooking mode.
          </p>
          <Link
            href="/"
            className="inline-block px-6 py-3 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors font-semibold"
          >
            Go to Home
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-cream-50 to-cream-100 py-8 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="flex items-center justify-between mb-8">
          <Link
            href="/recipe"
            className="inline-flex items-center gap-2 text-brown-700 hover:text-brown-900 transition-colors"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
            Back to Recipe
          </Link>
          <button
            onClick={() => setIsVoiceMode(!isVoiceMode)}
            className={`px-4 py-2 rounded-lg font-medium transition-colors ${
              isVoiceMode
                ? 'bg-orange-500 text-white'
                : 'bg-cream-200 text-brown-700 hover:bg-cream-300'
            }`}
          >
            {isVoiceMode ? 'Voice Mode: ON' : 'Voice Mode: OFF'}
          </button>
        </div>

        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-brown-800 mb-2">
            {currentRecipe.title}
          </h1>
          <p className="text-brown-600">Cooking Mode</p>
        </div>

        <div className="mb-8">
          <StepDisplay
            stepNumber={currentStep + 1}
            instruction={currentRecipe.instructions[currentStep] || ''}
          />
        </div>

        {currentRecipe.instructions.length > 1 && (
          <div className="mb-8">
            <StepNavigator
              currentStep={currentStep}
              totalSteps={currentRecipe.instructions.length}
              onStepChange={handleStepChange}
            />
          </div>
        )}

        {audioBlob && (
          <div className="mb-8">
            <h3 className="text-xl font-semibold text-brown-800 mb-4 text-center">
              Audio Instructions
            </h3>
            <AudioPlayer audioBlob={audioBlob} autoPlay />
          </div>
        )}

        {isLoadingAudio && (
          <div className="text-center mb-8">
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-orange-500"></div>
            <p className="mt-2 text-brown-600">Loading audio instructions...</p>
          </div>
        )}

        {isVoiceMode && (
          <div className="bg-white rounded-xl shadow-lg p-8 border border-cream-200 text-center">
            <h3 className="text-xl font-semibold text-brown-800 mb-4">
              Voice Commands
            </h3>
            <p className="text-brown-600 mb-6">
              Use the microphone to control your cooking experience
            </p>
            <div className="flex justify-center">
              <MicButton onRecordingComplete={handleVoiceCommand} />
            </div>
          </div>
        )}

        <div className="mt-8 bg-orange-50 rounded-xl p-6 border border-orange-200">
          <h3 className="text-lg font-semibold text-brown-800 mb-2">
            💡 Cooking Tips
          </h3>
          <ul className="text-brown-700 space-y-1 text-sm">
            <li>• Read each step carefully before starting</li>
            <li>• Have all ingredients prepared before you begin</li>
            <li>• Use the audio instructions for hands-free cooking</li>
            <li>• Take your time and enjoy the process!</li>
          </ul>
        </div>
      </div>
    </div>
  );
}
