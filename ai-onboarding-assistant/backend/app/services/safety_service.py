"""Azure Content Safety service for message screening."""
import logging
from app.config import settings

logger = logging.getLogger(__name__)


class SafetyService:
    """Service for screening messages with Azure Content Safety."""
    
    def __init__(self):
        """Initialize Azure Content Safety client."""
        # For demo purposes, we'll use mock safety screening
        # In production, initialize real Azure Content Safety client
        self.demo_mode = settings.AZURE_CONTENT_SAFETY_ENDPOINT.startswith("https://mock")
        
        if not self.demo_mode:
            try:
                from azure.ai.contentsafety import ContentSafetyClient
                from azure.core.credentials import AzureKeyCredential
                self.client = ContentSafetyClient(
                    settings.AZURE_CONTENT_SAFETY_ENDPOINT,
                    AzureKeyCredential(settings.AZURE_CONTENT_SAFETY_KEY)
                )
            except Exception as e:
                logger.warning(f"Failed to initialize Azure Content Safety client: {e}")
                self.demo_mode = True
    
    async def screen_message(self, text: str) -> tuple[bool, str]:
        """
        Screen message for unsafe content.
        
        Args:
            text: Message text to screen
            
        Returns:
            Tuple of (is_safe, reason)
        """
        # Demo mode: simple keyword-based screening
        if self.demo_mode:
            logger.info(f"Demo mode: Screening message (length: {len(text)})")
            
            # Simple profanity/unsafe content check
            unsafe_keywords = ["hack", "exploit", "attack", "malware", "virus"]
            text_lower = text.lower()
            
            for keyword in unsafe_keywords:
                if keyword in text_lower:
                    logger.warning(f"Message blocked for keyword: {keyword}")
                    return False, f"Content flagged for unsafe keyword: {keyword}"
            
            # All messages pass in demo mode unless they contain unsafe keywords
            return True, "Content is safe (demo mode)"
        
        # Production mode: use Azure Content Safety
        try:
            from azure.ai.contentsafety.models import AnalyzeTextOptions
            
            request = AnalyzeTextOptions(text=text)
            response = self.client.analyze_text(request)
            
            # Check if any category is flagged
            categories = ["hate", "self_harm", "sexual", "violence"]
            for category in categories:
                severity = getattr(response, f"{category}_result").severity
                if severity > 2:  # Threshold: 0-2 safe, 3-6 unsafe
                    return False, f"Content flagged for {category}"
            
            return True, "Content is safe"
            
        except Exception as e:
            logger.error(f"Safety screening error: {e}")
            # Fail open in demo mode, fail closed in production
            if self.demo_mode:
                return True, "Safety screening bypassed (demo mode)"
            return False, "Safety screening failed"


# Global safety service instance
safety_service = SafetyService()
