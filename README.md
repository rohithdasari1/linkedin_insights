# LinkedIn Insights Microservice

A backend microservice that fetches, stores, and analyzes LinkedIn **Company** and **User** data using scraping, persistent storage, caching, and LLM-based insights.

This project was built as part of a **GenAI Developer Intern Assignment**, focusing on clean architecture, scalability, and real-world backend design.

---

## 🚀 Features

### ✅ Mandatory Requirements Implemented

- Scrapes **LinkedIn Company** data:
  - Page ID
  - Name
  - Industry
  - Followers
  - Head Count
  - Description
  - Website
  - Profile Picture
- Scrapes **Employees working in a company**
- Scrapes **LinkedIn User posts**
- Stores all data in **MySQL** with proper relationships
- Implements **database-level caching**
  - If a company/user is already present → data is served from DB
  - Scraping is triggered **only on cache miss**
- REST APIs built using **FastAPI**
- Clean separation of concerns (services, models, controllers)

---

## ⭐ Bonus Features Implemented

### 🔹 LLM Integration (Mistral AI)
- Uses **Mistral API** to generate:
  - AI summaries
  - Skill evaluation
  - Profile–Job Description matching
- Converts scraped LinkedIn data into **intelligent insights**
- This makes the system **AI-driven**, not rule-based

### 🔹 Caching Strategy
- Company and employee data cached in DB
- Prevents duplicate inserts
- Improves response time and stability

### 🔹 Chat-Based Interface
- Natural language interaction
- User can:
  - Ask whether to search for a **USER** or **COMPANY**
  - Ask follow-up questions like:
    - *“Rate this profile out of 10”*
    - *“Is this user a good fit for a given job description?”*

---

app/
│
├── main.py # FastAPI entry point
├── chat_controller.py # Chat + AI interaction logic
├── apify_service.py # LinkedIn scraping via Apify
├── ai_service.py # Mistral LLM integration
├── models.py # SQLAlchemy models
├── database.py # DB connection & session
│
chat.html # Simple chat UI
requirements.txt # Dependencies



---

## 🗄️ Database Design

### Tables

- **pages**
  - Stores LinkedIn company data
- **employees**
  - Stores people working in companies
- **users**
  - Stores LinkedIn user profiles
- **posts**
  - Stores user posts

### Relationships

- One `Page` → Many `Employees`
- One `User` → Many `Posts`

---

## 🧠 How AI (Mistral) Is Used

The system uses **Mistral LLM** to analyze scraped data and answer intelligent questions.

Examples:
- Rate a user’s skills based on posts and headline
- Check if a user fits a provided Job Description
- Generate concise LinkedIn profile summaries

This is implemented in:
app/ai_service.py

---

## 🔌 API Endpoints

### Health Check

**POST /
**

**Request Body**
```json
{
  "type": "company",
  "linkedin_url": "https://www.linkedin.com/company/mohan-babu-university-tirupati/"
}

**CHAT(AI POWERED)**
POST /chat

**Caching Logic**

When a company is requested:

Check DB for company + employees

If found → return cached data

Else → scrape → store → return

This ensures:

No duplicate DB inserts

Faster repeated queries

🛠️ Tech Stack

Backend: FastAPI

Database: MySQL

ORM: SQLAlchemy

Scraping: Apify

AI / LLM: Mistral API

Frontend: HTML + JS (chat.html)


**How to Run Locally**
**1.Clone Repo**
git clone https://github.com/rohithdasari1/linkedin_insights.git
cd linkedin_insights

**Create Virtual Environment**
python -m venv venv
venv\Scripts\activate

**Install Dependencies**
pip install -r requirements.txt

**Configure Database**
update credentials in database.py

**Start Server**
uvicorn app.main:app --reload

**Chat UI**
Open chat.html in browswer


| Requirement        | Status |
| ------------------ | ------ |
| LinkedIn Scraping  | ✅      |
| DB Storage         | ✅      |
| Relationships      | ✅      |
| Caching            | ✅      |
| REST APIs          | ✅      |
| AI Summary         | ✅      |
| Chat Interface     | ✅      |
| Clean Architecture | ✅      |


Author

Rohith Dasari
AI/ML Undergraduate
Aspiring AI Architect



## 🏗️ Architecture Overview

