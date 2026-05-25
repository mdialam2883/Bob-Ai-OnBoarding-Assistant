/**
 * Chat tab component with centered input design
 */
import { useChat } from '../../hooks/useChat';
import MessageList from './MessageList';
import ChatInput from './ChatInput';

export default function ChatTab() {
  const { messages, isStreaming, error, sendMessage } = useChat();

  return (
    <div className="h-[calc(100vh-20rem)] flex flex-col">
      {messages.length === 0 ? (
        /* Empty State - Centered Input */
        <div className="flex-1 flex items-center justify-center">
          <div className="w-full max-w-3xl px-4">
            <div className="text-center mb-8">
              <h2 className="text-3xl font-medium text-gray-800 mb-3">
                Welcome to Your Onboarding Journey
              </h2>
              <p className="text-lg text-gray-600">
                Ask me anything about HR policies, IT setup, or your onboarding tasks
              </p>
            </div>
            
            {/* Centered Input Box with Shadow */}
            <div className="bg-white rounded-lg shadow-lg border border-gray-200 p-6">
              <ChatInput onSend={sendMessage} disabled={isStreaming} />
            </div>

            {/* Quick Suggestions */}
            <div className="mt-6 text-center">
              <p className="text-sm text-gray-500 mb-3">Try asking:</p>
              <div className="flex flex-wrap gap-2 justify-center">
                <button
                  onClick={() => sendMessage("What's the leave policy?")}
                  className="px-4 py-2 bg-blue-50 text-blue-700 rounded-full text-sm hover:bg-blue-100 transition-colors"
                >
                  Leave Policy
                </button>
                <button
                  onClick={() => sendMessage("How do I set up my laptop?")}
                  className="px-4 py-2 bg-blue-50 text-blue-700 rounded-full text-sm hover:bg-blue-100 transition-colors"
                >
                  Laptop Setup
                </button>
                <button
                  onClick={() => sendMessage("What should I do in my first week?")}
                  className="px-4 py-2 bg-blue-50 text-blue-700 rounded-full text-sm hover:bg-blue-100 transition-colors"
                >
                  First Week Tasks
                </button>
              </div>
            </div>
          </div>
        </div>
      ) : (
        /* Chat Messages View */
        <div className="flex flex-col h-full bg-white rounded-lg shadow border border-gray-200">
          {/* Messages Area */}
          <div className="flex-1 overflow-y-auto p-6">
            <MessageList messages={messages} isStreaming={isStreaming} />
          </div>

          {/* Error Display */}
          {error && (
            <div className="px-6 py-3 bg-red-50 border-t border-red-200">
              <p className="text-sm text-red-600">{error}</p>
            </div>
          )}

          {/* Input at Bottom */}
          <div className="border-t border-gray-200 p-6">
            <ChatInput onSend={sendMessage} disabled={isStreaming} />
          </div>
        </div>
      )}
    </div>
  );
}
