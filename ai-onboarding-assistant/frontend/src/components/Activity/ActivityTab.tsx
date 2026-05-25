/**
 * Activity tab component for 90-day checklist
 */
import ChecklistItem from './ChecklistItem';

export default function ActivityTab() {
  const tasks = [
    { id: 1, title: 'Get badge and access card', milestone: 1, status: 'completed' },
    { id: 2, title: 'Attend orientation session', milestone: 1, status: 'completed' },
    { id: 3, title: 'Meet your manager', milestone: 1, status: 'completed' },
    { id: 4, title: 'IT setup', milestone: 1, status: 'in_progress' },
    { id: 5, title: 'Complete compliance training', milestone: 7, status: 'pending' },
    { id: 6, title: 'Benefits enrollment', milestone: 7, status: 'pending' },
  ];

  const progress = {
    completed: 3,
    total: 12,
    percentage: 25,
  };

  return (
    <div className="space-y-6">
      {/* Progress Overview */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">
          Your 90-Day Onboarding Progress
        </h2>
        
        <div className="mb-4">
          <div className="flex justify-between text-sm text-gray-600 mb-2">
            <span>{progress.completed} of {progress.total} tasks completed</span>
            <span>{progress.percentage}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div
              className="bg-primary-500 h-2 rounded-full transition-all duration-300"
              style={{ width: `${progress.percentage}%` }}
            />
          </div>
        </div>

        {/* Milestone Filters */}
        <div className="flex space-x-2 mt-4">
          {[1, 7, 30, 60, 90].map((day) => (
            <button
              key={day}
              className="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-lg hover:bg-gray-200 transition-colors"
            >
              Day {day}
            </button>
          ))}
        </div>
      </div>

      {/* Task List */}
      <div className="bg-white rounded-lg shadow p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">
          Current Tasks
        </h3>
        
        <div className="space-y-3">
          {tasks.map((task) => (
            <ChecklistItem
              key={task.id}
              title={task.title}
              status={task.status}
              milestone={task.milestone}
            />
          ))}
        </div>
      </div>
    </div>
  );
}
