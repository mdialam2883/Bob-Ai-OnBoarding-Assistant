"""Calendar and booking routes."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from app.database.connection import get_db
from app.routes.auth import get_current_user_id

router = APIRouter(prefix="/calendar", tags=["calendar"])


class BookingCreate(BaseModel):
    """Booking creation schema."""
    meeting_type: str
    date: str
    time_slot: str
    notes: str = None


class BookingResponse(BaseModel):
    """Booking response schema."""
    id: int
    meeting_type: str
    date: str
    time_slot: str
    status: str
    notes: str = None


@router.get("/slots")
async def get_available_slots(
    date: str,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Get available time slots for a specific date.
    
    This is a simplified implementation.
    In production, this would query actual calendar availability.
    """
    # Mock available slots
    available_slots = [
        {"time": "09:00", "available": True},
        {"time": "10:00", "available": True},
        {"time": "11:00", "available": False},
        {"time": "13:00", "available": True},
        {"time": "14:00", "available": True},
        {"time": "15:00", "available": True},
        {"time": "16:00", "available": False}
    ]
    
    return {
        "date": date,
        "slots": available_slots
    }


@router.post("/bookings", response_model=BookingResponse)
async def create_booking(
    booking: BookingCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Create a new meeting booking.
    
    This is a simplified implementation.
    In production, this would create actual calendar events.
    """
    # Mock booking creation
    new_booking = {
        "id": 1,
        "meeting_type": booking.meeting_type,
        "date": booking.date,
        "time_slot": booking.time_slot,
        "status": "confirmed",
        "notes": booking.notes
    }
    
    return new_booking


@router.get("/bookings")
async def get_user_bookings(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """Get all bookings for current user."""
    # Mock bookings
    bookings = [
        {
            "id": 1,
            "meeting_type": "Orientation",
            "date": "2026-05-25",
            "time_slot": "09:00",
            "status": "confirmed"
        },
        {
            "id": 2,
            "meeting_type": "Manager Check-in",
            "date": "2026-05-27",
            "time_slot": "14:00",
            "status": "confirmed"
        }
    ]
    
    return {"bookings": bookings}
