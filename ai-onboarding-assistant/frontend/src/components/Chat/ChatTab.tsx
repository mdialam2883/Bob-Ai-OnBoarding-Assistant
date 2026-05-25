/**
 * Chat tab component with SSE streaming
 */
import { useChat } from '../../hooks/useChat';
import MessageList from './MessageList';
import ChatInput from './ChatInput';

export default function ChatTab() {
  const { messages, isStreaming, error, sendMessage } = useChat();

  return (
    <div className="bg-white rounded-lg shadow h-[calc(100vh-16rem)] flex flex-col">
      {/* Chat Header */}
      <div className="px-6 py-4 border-b border-gray-200">
        <h2 className="text-lg font-semibold text-gray-900">
          Ask me anything about HR, IT, or your onboarding
        </h2>
        <p className="text-sm text-gray-500 mt-1">
          Get instant answers powered by AI agents
        </p>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto">
        <MessageList messages={messages} isStreaming={isStreaming} />
      </div>

      {/* Error Display */}
      {error && (
        <div className="px-6 py-2 bg-red-50 border-t border-red-200">
          <p className="text-sm text-red-600">{error}</p>
        </div>
      )}

      {/* Input */}
      <div className="border-t border-gray-200">
        <ChatInput onSend={sendMessage} disabled={isStreaming} />
      </div>
    </div>
  );
}
