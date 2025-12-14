from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Literal
from pydantic import BaseModel

from app.database import engine, get_db
from app import models
from app.models import Page, Post, SocialMediaUser, Employee
from app.apify_service import (
    scrape_company_info,
    scrape_user_profile,
    scrape_company_employees,
    extract_username
)
from app.chat_controller import router as chat_router

app = FastAPI(title="LinkedIn Insights Microservice")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)
app.include_router(chat_router)

class ScrapeRequest(BaseModel):
    type: Literal["company", "user"]
    linkedin_url: str


@app.post("/scrape")
def scrape_linkedin(data: ScrapeRequest, db: Session = Depends(get_db)):

    if data.type == "company":
        page_id = data.linkedin_url.rstrip("/").split("/")[-1]

        page = db.query(Page).filter_by(page_id=page_id).first()
        employees = db.query(Employee).filter_by(page_id=page_id).all()

        if page and employees:
            return {
                "company": page.__dict__,
                "employees": [
                    {"name": e.name, "headline": e.headline, "profile_url": e.profile_url}
                    for e in employees
                ]
            }

        if not page:
            company = scrape_company_info(data.linkedin_url)
            page = Page(**company)
            db.add(page)
            db.commit()

        scraped_employees = scrape_company_employees(data.linkedin_url, limit=7)
        for e in scraped_employees:
            name = f"{e.get('firstName','')} {e.get('lastName','')}".strip()
            db.add(Employee(
                page_id=page.page_id,
                name=name,
                headline=e.get("headline"),
                profile_url=e.get("linkedinUrl")
            ))

        db.commit()

        employees = db.query(Employee).filter_by(page_id=page.page_id).all()
        return {
            "company": page.__dict__,
            "employees": [
                {"name": e.name, "headline": e.headline, "profile_url": e.profile_url}
                for e in employees
            ]
        }

    if data.type == "user":
        posts = scrape_user_profile(data.linkedin_url)
        username = extract_username(data.linkedin_url)
        author = posts[0].get("author", {}) if posts else {}

        user = db.query(SocialMediaUser).filter_by(username=username).first()
        if not user:
            user = SocialMediaUser(
                username=username,
                profile_url=data.linkedin_url,
                full_name=f"{author.get('first_name','')} {author.get('last_name','')}".strip(),
                headline=author.get("headline"),
                profile_pic=author.get("profile_picture")
            )
            db.add(user)
            db.commit()
            db.refresh(user)

        for p in posts:
            if not db.query(Post).filter_by(post_id=p.get("url")).first():
                db.add(Post(
                    user_id=user.id,
                    post_id=p.get("url"),
                    content=p.get("text"),
                    likes=p.get("stats", {}).get("like", 0)
                ))

        db.commit()

        return {
            "username": user.username,
            "full_name": user.full_name,
            "headline": user.headline,
            "profile_pic": user.profile_pic,
            "posts": posts[:3]
        }

    raise HTTPException(status_code=400, detail="Invalid type")
