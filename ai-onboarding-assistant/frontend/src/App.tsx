/**
 * Main App component - Centered with 2" margins
 */
import { useState } from 'react';
import ChatTab from './components/Chat/ChatTab';
import CalendarTab from './components/Calendar/CalendarTab';
import ActivityTab from './components/Activity/ActivityTab';

type Tab = 'chat' | 'calendar' | 'activity';

function App() {
  const [activeTab, setActiveTab] = useState<Tab>('chat');

  return (
    <div className="min-h-screen bg-gradient-to-b from-white to-gray-50" style={{ marginLeft: '2in', marginRight: '2in' }}>
      {/* Tab Banner - Centered */}
      <nav className="bg-gradient-to-r from-blue-50 to-blue-100 border-b border-gray-200 shadow-sm">
        <div className="flex justify-center space-x-8 py-4">
          <button
            onClick={() => setActiveTab('chat')}
            className={`text-lg font-medium transition-all duration-200 pb-2 ${
              activeTab === 'chat'
                ? 'text-blue-600 border-b-4 border-blue-600'
                : 'text-gray-600 hover:text-blue-600 border-b-4 border-transparent'
            }`}
          >
            💬 Chat
          </button>
          <button
            onClick={() => setActiveTab('calendar')}
            className={`text-lg font-medium transition-all duration-200 pb-2 ${
              activeTab === 'calendar'
                ? 'text-blue-600 border-b-4 border-blue-600'
                : 'text-gray-600 hover:text-blue-600 border-b-4 border-transparent'
            }`}
          >
            📅 Calendar
          </button>
          <button
            onClick={() => setActiveTab('activity')}
            className={`text-lg font-medium transition-all duration-200 pb-2 ${
              activeTab === 'activity'
                ? 'text-blue-600 border-b-4 border-blue-600'
                : 'text-gray-600 hover:text-blue-600 border-b-4 border-transparent'
            }`}
          >
            ✓ Activity
          </button>
        </div>
      </nav>

      {/* Main Content - Centered */}
      <main className="flex flex-col items-center justify-center min-h-[calc(100vh-8rem)] py-12">
        <div className="w-full max-w-5xl space-y-6">
          {/* Title - Centered */}
          <div className="text-center mb-8">
            <h1 className="text-3xl font-semibold text-gray-900 mt-6 mb-4">
              Onboarding Agent
            </h1>
            <p className="text-xl text-gray-600">
              Your AI assistant for HR policies, IT setup, and onboarding tasks
            </p>
          </div>

          {/* Content Card with Shadow */}
          <div className="rounded-2xl border border-gray-200 shadow-lg bg-white p-10">
            {activeTab === 'chat' && <ChatTab />}
            {activeTab === 'calendar' && <CalendarTab />}
            {activeTab === 'activity' && <ActivityTab />}
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="py-4 text-center border-t border-gray-200 bg-white">
        <p className="text-sm text-gray-500">
          © 2026 IBM Corporation • Version 1.0.0 Beta
        </p>
      </footer>
    </div>
  );
}

export default App;
