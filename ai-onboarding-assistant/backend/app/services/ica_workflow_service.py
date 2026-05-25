"""ICA Workflow API service for agent orchestration."""
import logging
import httpx
import asyncio
from typing import AsyncGenerator
from app.config import settings

logger = logging.getLogger(__name__)


class ICAWorkflowService:
    """Service for interacting with ICA Workflow API."""
    
    def __init__(self):
        """Initialize ICA Workflow client."""
        self.base_url = settings.ICA_WORKFLOW_API_URL
        self.api_key = settings.ICA_WORKFLOW_API_KEY
        self.demo_mode = self.base_url.startswith("https://mock")
        
        if not self.demo_mode:
            self.headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
        else:
            logger.info("ICA Workflow Service initialized in demo mode")
    
    async def send_message(
        self, 
        user_id: int, 
        message: str
    ) -> AsyncGenerator[str, None]:
        """
        Send message to ICA Workflow and stream response.
        
        Args:
            user_id: User ID
            message: User message
            
        Yields:
            Response chunks from agent
        """
        # Demo mode: Generate mock responses
        if self.demo_mode:
            async for chunk in self._generate_demo_response(message):
                yield chunk
            return
        
        # Production mode: Call real ICA Workflow API
        payload = {
            "user_id": user_id,
            "message": message,
            "stream": True
        }
        
        try:
            async with httpx.AsyncClient() as client:
                async with client.stream(
                    "POST",
                    f"{self.base_url}/chat",
                    headers=self.headers,
                    json=payload,
                    timeout=60.0
                ) as response:
                    response.raise_for_status()
                    
                    async for line in response.aiter_lines():
                        if line.startswith("data: "):
                            chunk = line[6:]  # Remove "data: " prefix
                            if chunk and chunk != "[DONE]":
                                yield chunk
                                
        except httpx.HTTPError as e:
            logger.error(f"ICA Workflow API error: {e}")
            yield "I apologize, but I'm having trouble connecting to the AI service. Please try again later."
    
    async def _generate_demo_response(self, message: str) -> AsyncGenerator[str, None]:
        """Generate demo response based on message content."""
        message_lower = message.lower()
        
        # Determine which agent should respond
        if any(word in message_lower for word in ["hr", "leave", "policy", "benefit", "vacation", "sick"]):
            response = self._get_hr_response(message_lower)
        elif any(word in message_lower for word in ["it", "laptop", "setup", "vpn", "software", "access", "password"]):
            response = self._get_it_response(message_lower)
        elif any(word in message_lower for word in ["task", "checklist", "onboarding", "milestone", "progress"]):
            response = self._get_checklist_response(message_lower)
        elif any(word in message_lower for word in ["meeting", "schedule", "book", "calendar", "appointment"]):
            response = self._get_booking_response(message_lower)
        else:
            response = "Hello! I'm your AI onboarding assistant. I can help you with:\n\n• HR policies and benefits\n• IT setup and access\n• Your 90-day onboarding checklist\n• Scheduling meetings\n\nWhat would you like to know?"
        
        # Stream response word by word for realistic effect
        words = response.split()
        for word in words:
            yield word + " "
            await asyncio.sleep(0.05)  # Small delay between words
    
    def _get_hr_response(self, message: str) -> str:
        """Generate HR agent response."""
        if "leave" in message or "vacation" in message:
            return "📋 **Leave Policy**: New employees receive 15 days of paid time off (PTO) per year, accruing at 1.25 days per month. You can start using PTO after your first 90 days. To request time off, submit a request through the HR portal at least 2 weeks in advance."
        elif "benefit" in message:
            return "💼 **Benefits Overview**: Your benefits package includes health insurance (effective day 1), dental and vision coverage, 401(k) with 4% company match, life insurance, and wellness programs. You'll receive detailed enrollment information during your first week."
        elif "sick" in message:
            return "🏥 **Sick Leave**: You have 10 days of sick leave per year, separate from PTO. No doctor's note required for absences under 3 consecutive days. Contact your manager and HR if you need to take sick leave."
        else:
            return "👋 **HR Agent**: I can help with HR policies, benefits, leave requests, and workplace guidelines. What specific HR topic would you like to know about?"
    
    def _get_it_response(self, message: str) -> str:
        """Generate IT agent response."""
        if "laptop" in message or "setup" in message:
            return "💻 **Laptop Setup**: Your laptop will be ready on day 1. Initial setup takes about 30 minutes. Follow the quick start guide in the box. If you need help, IT support is available at ext. 5555 or it-support@company.com."
        elif "vpn" in message:
            return "🔐 **VPN Access**: Download the VPN client from the IT portal. Use your employee credentials to connect. VPN is required for accessing internal resources remotely. Setup guide: https://it.company.com/vpn-setup"
        elif "software" in message or "access" in message:
            return "🔧 **Software Access**: Standard software (Office 365, Slack, Zoom) is pre-installed. For additional tools, submit a request through the IT portal. Most requests are approved within 24 hours."
        elif "password" in message:
            return "🔑 **Password Reset**: Visit https://password.company.com or call IT support at ext. 5555. Your initial password was sent to your personal email. Change it on first login."
        else:
            return "🖥️ **IT Agent**: I can help with laptop setup, VPN access, software installation, and technical support. What IT issue can I assist you with?"
    
    def _get_checklist_response(self, message: str) -> str:
        """Generate checklist agent response."""
        return "✅ **90-Day Onboarding Checklist**:\n\n**Day 1**: Complete HR paperwork, laptop setup, team introductions\n**Week 1**: Attend orientation, set up accounts, meet your manager\n**Day 30**: Complete initial training, first project milestone\n**Day 60**: Mid-point review, expand responsibilities\n**Day 90**: Final review, full team integration\n\nCheck the Activity tab to track your progress!"
    
    def _get_booking_response(self, message: str) -> str:
        """Generate booking agent response."""
        return "📅 **Meeting Scheduler**: I can help you book onboarding meetings:\n\n• Orientation sessions\n• Manager 1-on-1s\n• Training workshops\n• Team introductions\n\nCheck the Calendar tab to see available slots and book meetings!"
    
    async def get_agent_response(
        self,
        user_id: int,
        message: str,
        agent_type: str = None
    ) -> dict:
        """
        Get non-streaming response from specific agent.
        
        Args:
            user_id: User ID
            message: User message
            agent_type: Optional agent type (hr, it, checklist, booking)
            
        Returns:
            Agent response dict
        """
        if self.demo_mode:
            # Collect full demo response
            full_response = ""
            async for chunk in self._generate_demo_response(message):
                full_response += chunk
            
            return {
                "response": full_response.strip(),
                "agent_type": agent_type or "general",
                "citations": []
            }
        
        # Production mode
        payload = {
            "user_id": user_id,
            "message": message,
            "agent_type": agent_type,
            "stream": False
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/chat",
                    headers=self.headers,
                    json=payload,
                    timeout=30.0
                )
                response.raise_for_status()
                return response.json()
                
        except httpx.HTTPError as e:
            logger.error(f"ICA Workflow API error: {e}")
            return {
                "error": "Unable to process request",
                "agent_type": agent_type
            }


# Global ICA Workflow service instance
ica_workflow_service = ICAWorkflowService()
