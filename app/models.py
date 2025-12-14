
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from datetime import datetime
from app.database import Base


class Page(Base):
    __tablename__ = "pages"

    page_id = Column(String(255), primary_key=True, index=True)
    name = Column(String(255))
    url = Column(String(500))
    industry = Column(String(255))
    followers = Column(Integer)
    head_count = Column(Integer)
    description = Column(Text)
    website = Column(String(500))
    profile_pic = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    page_id = Column(String(255), ForeignKey("pages.page_id"))
    name = Column(String(255))
    headline = Column(Text)
    profile_url = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)


class SocialMediaUser(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True)
    profile_url = Column(String(500))
    full_name = Column(String(255))
    headline = Column(String(500))
    profile_pic = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    page_id = Column(String(255), ForeignKey("pages.page_id"), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    post_id = Column(String(500))
    content = Column(Text)
    likes = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
