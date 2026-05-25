/**
 * Checklist item component
 */
interface ChecklistItemProps {
  title: string;
  status: 'pending' | 'in_progress' | 'completed';
  milestone: number;
}

export default function ChecklistItem({ title, status, milestone }: ChecklistItemProps) {
  const statusConfig = {
    completed: {
      icon: '✓',
      bgColor: 'bg-green-100',
      textColor: 'text-green-700',
      label: 'Completed',
    },
    in_progress: {
      icon: '⟳',
      bgColor: 'bg-yellow-100',
      textColor: 'text-yellow-700',
      label: 'In Progress',
    },
    pending: {
      icon: '○',
      bgColor: 'bg-gray-100',
      textColor: 'text-gray-700',
      label: 'Pending',
    },
  };

  const config = statusConfig[status];

  return (
    <div className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:border-gray-300 transition-colors">
      <div className="flex items-center space-x-3">
        <div className={`w-8 h-8 rounded-full ${config.bgColor} ${config.textColor} flex items-center justify-center font-bold`}>
          {config.icon}
        </div>
        <div>
          <h4 className="font-medium text-gray-900">{title}</h4>
          <p className="text-sm text-gray-500">Day {milestone} milestone</p>
        </div>
      </div>
      <span className={`px-3 py-1 text-xs font-medium ${config.bgColor} ${config.textColor} rounded-full`}>
        {config.label}
      </span>
    </div>
  );
}
