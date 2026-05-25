"""Chat routes with SSE streaming."""
from fastapi import APIRouter, Depends, HTTPException, status, Header
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.database.connection import get_db
from app.routes.auth import oauth2_scheme
from app.services.session_service import session_service
from app.services.safety_service import safety_service
from app.services.ica_workflow_service import ica_workflow_service
from app.models.message import Message, MessageRole
from app.models.user import User
import json

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatMessage(BaseModel):
    """Chat message schema."""
    message: str


async def get_user_id_optional(
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db)
) -> int:
    """Get user ID from token, or create/use guest user."""
    if authorization and authorization.startswith("Bearer "):
        token = authorization.split(" ")[1]
        payload = session_service.verify_token(token)
        if payload and payload.get("user_id"):
            return payload.get("user_id")
    
    # Create or get guest user for demo
    guest_user = db.query(User).filter(User.email == "guest@demo.com").first()
    if not guest_user:
        guest_user = User(
            email="guest@demo.com",
            hashed_password="not_used",
            full_name="Guest User",
            department="Demo",
            role="employee"
        )
        db.add(guest_user)
        db.commit()
        db.refresh(guest_user)
    
    return guest_user.id


@router.post("/stream")
async def chat_stream(
    chat_message: ChatMessage,
    user_id: int = Depends(get_user_id_optional),
    db: Session = Depends(get_db)
):
    """
    Stream chat response using Server-Sent Events (SSE).
    
    Flow:
    1. Screen message with Azure Content Safety
    2. Send to ICA Workflow API
    3. Stream response back to client
    4. Save message history
    """
    # Step 1: Safety screening
    is_safe, reason = await safety_service.screen_message(chat_message.message)
    if not is_safe:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Message blocked: {reason}"
        )
    
    # Save user message
    user_msg = Message(
        user_id=user_id,
        role=MessageRole.USER,
        content=chat_message.message
    )
    db.add(user_msg)
    db.commit()
    
    # Step 2 & 3: Stream response from ICA Workflow
    async def event_generator():
        """Generate SSE events."""
        full_response = ""
        
        try:
            async for chunk in ica_workflow_service.send_message(
                user_id, 
                chat_message.message
            ):
                full_response += chunk
                # Send SSE event
                yield f"data: {json.dumps({'content': chunk})}\n\n"
            
            # Send completion event
            yield f"data: {json.dumps({'done': True})}\n\n"
            
            # Step 4: Save assistant response
            assistant_msg = Message(
                user_id=user_id,
                role=MessageRole.ASSISTANT,
                content=full_response
            )
            db.add(assistant_msg)
            db.commit()
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            yield f"data: {json.dumps({'error': error_msg})}\n\n"
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


@router.get("/history")
async def get_chat_history(
    user_id: int = Depends(get_user_id_optional),
    db: Session = Depends(get_db),
    limit: int = 50
):
    """Get chat history for current user."""
    messages = db.query(Message).filter(
        Message.user_id == user_id
    ).order_by(
        Message.created_at.desc()
    ).limit(limit).all()
    
    return {
        "messages": [
            {
                "id": msg.id,
                "role": msg.role.value,
                "content": msg.content,
                "agent_type": msg.agent_type,
                "created_at": msg.created_at.isoformat()
            }
            for msg in reversed(messages)
        ]
    }
