/**
 * Custom hook for chat functionality
 */
import { useState, useCallback } from 'react';
import { useSSE } from './useSSE';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

interface UseChatReturn {
  messages: Message[];
  isStreaming: boolean;
  error: string | null;
  sendMessage: (content: string) => Promise<void>;
  clearMessages: () => void;
}

export const useChat = (): UseChatReturn => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [currentAssistantMessage, setCurrentAssistantMessage] = useState('');

  const handleChunk = useCallback((chunk: string) => {
    setCurrentAssistantMessage((prev) => prev + chunk);
  }, []);

  const { isStreaming, error, sendMessage: sendSSEMessage } = useSSE(handleChunk);

  const sendMessage = useCallback(async (content: string) => {
    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMessage]);

    // Reset current assistant message
    setCurrentAssistantMessage('');

    // Send message via SSE
    await sendSSEMessage(content);

    // Add complete assistant message
    if (currentAssistantMessage) {
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: currentAssistantMessage,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, assistantMessage]);
      setCurrentAssistantMessage('');
    }
  }, [sendSSEMessage, currentAssistantMessage]);

  const clearMessages = useCallback(() => {
    setMessages([]);
    setCurrentAssistantMessage('');
  }, []);

  // Add streaming message to display
  const displayMessages = currentAssistantMessage
    ? [
        ...messages,
        {
          id: 'streaming',
          role: 'assistant' as const,
          content: currentAssistantMessage,
          timestamp: new Date(),
        },
      ]
    : messages;

  return {
    messages: displayMessages,
    isStreaming,
    error,
    sendMessage,
    clearMessages,
  };
};
