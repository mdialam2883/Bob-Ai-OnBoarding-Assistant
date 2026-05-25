/**
 * Chat input component - Copilot-style large input
 */
import { useState } from 'react';

interface ChatInputProps {
  onSend: (message: string) => void;
  disabled?: boolean;
}

export default function ChatInput({ onSend, disabled }: ChatInputProps) {
  const [message, setMessage] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (message.trim() && !disabled) {
      onSend(message.trim());
      setMessage('');
    }
  };

  return (
    <form onSubmit={handleSubmit} className="w-full">
      <div className="flex justify-center">
        <div className="w-full md:w-4/5 lg:w-3/4">
          <div className="flex items-center space-x-3 bg-white rounded-xl shadow-md border border-gray-300 px-6 py-4 focus-within:ring-2 focus-within:ring-blue-500 focus-within:border-transparent transition-all">
            <input
              type="text"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Type your onboarding question…"
              disabled={disabled}
              className="flex-1 bg-transparent text-gray-900 placeholder-gray-500 focus:outline-none text-lg disabled:cursor-not-allowed"
            />
            <button
              type="submit"
              disabled={disabled || !message.trim()}
              className="px-6 py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors text-base"
            >
              {disabled ? 'Sending...' : 'Send'}
            </button>
          </div>
        </div>
      </div>
    </form>
  );
}
