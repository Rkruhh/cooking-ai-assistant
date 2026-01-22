'use client';

interface StepDisplayProps {
  stepNumber: number;
  instruction: string;
  onAudioPlay?: () => void;
  audioUrl?: string;
}

export default function StepDisplay({
  stepNumber,
  instruction,
  onAudioPlay,
  audioUrl,
}: StepDisplayProps) {
  return (
    <div className="w-full max-w-3xl mx-auto bg-cream-50 rounded-xl shadow-lg p-8 border border-cream-200">
      <div className="flex items-center gap-4 mb-6">
        <div className="w-16 h-16 rounded-full bg-orange-500 text-white flex items-center justify-center text-2xl font-bold shadow-md">
          {stepNumber}
        </div>
        <h2 className="text-3xl font-bold text-brown-800">Step {stepNumber}</h2>
      </div>
      
      <p className="text-lg text-brown-700 mb-6 leading-relaxed whitespace-pre-line">
        {instruction}
      </p>

      {audioUrl && (
        <div className="mt-6">
          <button
            onClick={onAudioPlay}
            className="flex items-center gap-2 px-4 py-2 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors"
          >
            <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
              <path d="M8 5v14l11-7z" />
            </svg>
            Play Audio Instructions
          </button>
        </div>
      )}
    </div>
  );
}
