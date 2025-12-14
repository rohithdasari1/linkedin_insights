from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Page, SocialMediaUser, Post, Employee
from app.ai_service import generate_summary

router = APIRouter()

@router.post("/chat")
def chat(message: dict, db: Session = Depends(get_db)):
    text = message.get("message", "").lower()

    if "rate" in text or "fit" in text or "skills" in text:
        user = db.query(SocialMediaUser).order_by(SocialMediaUser.created_at.desc()).first()
        posts = db.query(Post).filter_by(user_id=user.id).all() if user else []

        if not user:
            return {"reply": "Please scrape a user profile first."}

        context = f"""
        Name: {user.full_name}
        Headline: {user.headline}

        Posts:
        """
        for p in posts[:5]:
            context += f"- {p.content}\n"

        reply = generate_summary(context + "\nQuestion: " + message["message"])
        return {"reply": reply}

    return {"reply": "Ask things like: rate skills, job fit, company insights."}
