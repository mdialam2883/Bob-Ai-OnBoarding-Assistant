"""Checklist routes for 90-day onboarding tasks."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database.connection import get_db
from app.routes.auth import get_current_user_id

router = APIRouter(prefix="/checklist", tags=["checklist"])


class TaskUpdate(BaseModel):
    """Task update schema."""
    status: str  # pending, in_progress, completed


class TaskResponse(BaseModel):
    """Task response schema."""
    id: int
    title: str
    description: str
    milestone_day: int
    status: str
    category: str


@router.get("/tasks")
async def get_tasks(
    milestone: int = None,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Get onboarding tasks for current user.
    
    Args:
        milestone: Filter by milestone day (1, 7, 30, 60, 90)
    """
    # Mock 90-day onboarding tasks
    all_tasks = [
        # Day 1
        {"id": 1, "title": "Get badge and access card", "description": "Visit security desk", "milestone_day": 1, "status": "completed", "category": "admin"},
        {"id": 2, "title": "Attend orientation session", "description": "Company overview and culture", "milestone_day": 1, "status": "completed", "category": "training"},
        {"id": 3, "title": "Meet your manager", "description": "Introduction and expectations", "milestone_day": 1, "status": "completed", "category": "meetings"},
        {"id": 4, "title": "IT setup", "description": "Laptop, email, VPN configuration", "milestone_day": 1, "status": "in_progress", "category": "it"},
        
        # Day 7
        {"id": 5, "title": "Complete compliance training", "description": "Required security and ethics courses", "milestone_day": 7, "status": "pending", "category": "training"},
        {"id": 6, "title": "Benefits enrollment", "description": "Health insurance and 401k setup", "milestone_day": 7, "status": "pending", "category": "hr"},
        
        # Day 30
        {"id": 7, "title": "Complete role-specific training", "description": "Department onboarding modules", "milestone_day": 30, "status": "pending", "category": "training"},
        {"id": 8, "title": "Meet key stakeholders", "description": "Cross-functional team introductions", "milestone_day": 30, "status": "pending", "category": "meetings"},
        
        # Day 60
        {"id": 9, "title": "First performance check-in", "description": "Review progress with manager", "milestone_day": 60, "status": "pending", "category": "meetings"},
        {"id": 10, "title": "Project assignment", "description": "Begin first major project", "milestone_day": 60, "status": "pending", "category": "work"},
        
        # Day 90
        {"id": 11, "title": "90-day review meeting", "description": "Formal performance review", "milestone_day": 90, "status": "pending", "category": "meetings"},
        {"id": 12, "title": "Full independence", "description": "Complete onboarding process", "milestone_day": 90, "status": "pending", "category": "milestone"}
    ]
    
    # Filter by milestone if provided
    if milestone:
        tasks = [t for t in all_tasks if t["milestone_day"] == milestone]
    else:
        tasks = all_tasks
    
    # Calculate progress
    total = len(all_tasks)
    completed = len([t for t in all_tasks if t["status"] == "completed"])
    progress_percentage = int((completed / total) * 100)
    
    return {
        "tasks": tasks,
        "progress": {
            "total": total,
            "completed": completed,
            "percentage": progress_percentage
        }
    }


@router.patch("/tasks/{task_id}")
async def update_task(
    task_id: int,
    task_update: TaskUpdate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """Update task status."""
    # Mock task update
    return {
        "id": task_id,
        "status": task_update.status,
        "message": "Task updated successfully"
    }


@router.get("/milestones")
async def get_milestones(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """Get milestone overview."""
    milestones = [
        {"day": 1, "title": "First Day", "tasks_total": 4, "tasks_completed": 3},
        {"day": 7, "title": "First Week", "tasks_total": 2, "tasks_completed": 0},
        {"day": 30, "title": "First Month", "tasks_total": 2, "tasks_completed": 0},
        {"day": 60, "title": "Two Months", "tasks_total": 2, "tasks_completed": 0},
        {"day": 90, "title": "Three Months", "tasks_total": 2, "tasks_completed": 0}
    ]
    
    return {"milestones": milestones}
