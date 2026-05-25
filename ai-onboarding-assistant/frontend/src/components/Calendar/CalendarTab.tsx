/**
 * Calendar tab component for booking meetings
 */
export default function CalendarTab() {
  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-xl font-semibold text-gray-900 mb-4">
        Schedule Onboarding Meetings
      </h2>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Available Slots */}
        <div>
          <h3 className="text-lg font-medium text-gray-900 mb-3">
            Available Time Slots
          </h3>
          <div className="space-y-2">
            {['09:00 AM', '10:00 AM', '02:00 PM', '03:00 PM', '04:00 PM'].map((time) => (
              <button
                key={time}
                className="w-full text-left px-4 py-3 border border-gray-300 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition-colors"
              >
                <span className="font-medium">{time}</span>
                <span className="text-sm text-gray-500 ml-2">Available</span>
              </button>
            ))}
          </div>
        </div>

        {/* Upcoming Meetings */}
        <div>
          <h3 className="text-lg font-medium text-gray-900 mb-3">
            Your Upcoming Meetings
          </h3>
          <div className="space-y-3">
            <div className="border border-gray-200 rounded-lg p-4">
              <div className="flex justify-between items-start">
                <div>
                  <h4 className="font-medium text-gray-900">Orientation Session</h4>
                  <p className="text-sm text-gray-500 mt-1">May 25, 2026 at 9:00 AM</p>
                </div>
                <span className="px-2 py-1 text-xs font-medium text-green-700 bg-green-100 rounded">
                  Confirmed
                </span>
              </div>
            </div>
            
            <div className="border border-gray-200 rounded-lg p-4">
              <div className="flex justify-between items-start">
                <div>
                  <h4 className="font-medium text-gray-900">Manager Check-in</h4>
                  <p className="text-sm text-gray-500 mt-1">May 27, 2026 at 2:00 PM</p>
                </div>
                <span className="px-2 py-1 text-xs font-medium text-green-700 bg-green-100 rounded">
                  Confirmed
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
