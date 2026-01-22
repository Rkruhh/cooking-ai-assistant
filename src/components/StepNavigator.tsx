'use client';

interface StepNavigatorProps {
  currentStep: number;
  totalSteps: number;
  onStepChange: (step: number) => void;
  onPrevious?: () => void;
  onNext?: () => void;
}

export default function StepNavigator({
  currentStep,
  totalSteps,
  onStepChange,
  onPrevious,
  onNext,
}: StepNavigatorProps) {
  const handlePrevious = () => {
    if (currentStep > 0) {
      const newStep = currentStep - 1;
      onStepChange(newStep);
      onPrevious?.();
    }
  };

  const handleNext = () => {
    if (currentStep < totalSteps - 1) {
      const newStep = currentStep + 1;
      onStepChange(newStep);
      onNext?.();
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto bg-cream-50 rounded-xl shadow-md p-6 border border-cream-200">
      <div className="flex items-center justify-between mb-4">
        <button
          onClick={handlePrevious}
          disabled={currentStep === 0}
          className={`
            px-6 py-2 rounded-lg font-medium transition-colors
            ${currentStep === 0
              ? 'bg-cream-200 text-brown-400 cursor-not-allowed'
              : 'bg-brown-600 hover:bg-brown-700 text-white'
            }
          `}
        >
          Previous
        </button>
        
        <div className="flex items-center gap-2">
          {Array.from({ length: totalSteps }).map((_, index) => (
            <button
              key={index}
              onClick={() => onStepChange(index)}
              className={`
                w-10 h-10 rounded-full font-semibold transition-all
                ${index === currentStep
                  ? 'bg-orange-500 text-white scale-110'
                  : index < currentStep
                  ? 'bg-orange-300 text-brown-800'
                  : 'bg-cream-200 text-brown-600'
                }
                hover:scale-105
              `}
              aria-label={`Go to step ${index + 1}`}
            >
              {index + 1}
            </button>
          ))}
        </div>

        <button
          onClick={handleNext}
          disabled={currentStep === totalSteps - 1}
          className={`
            px-6 py-2 rounded-lg font-medium transition-colors
            ${currentStep === totalSteps - 1
              ? 'bg-cream-200 text-brown-400 cursor-not-allowed'
              : 'bg-brown-600 hover:bg-brown-700 text-white'
            }
          `}
        >
          Next
        </button>
      </div>
      
      <div className="text-center text-sm text-brown-600">
        Step {currentStep + 1} of {totalSteps}
      </div>
    </div>
  );
}
