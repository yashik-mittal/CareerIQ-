# CareerIQ – Career Intelligence Platform

An AI-powered career intelligence platform that analyzes resumes, identifies skill gaps, compares job roles, and recommends personalized learning roadmaps.

## Project Overview

CareerIQ helps students and job seekers understand their career readiness through resume analysis and intelligent career recommendations.

Users can upload their resumes, explore extracted skills, compare their profiles against different job roles, and identify skills they need to develop.

## Key Features

- **User Authentication:** Secure registration and login using JWT authentication.
- **Resume Analysis:** Upload and analyze PDF resumes.
- **Skill Intelligence:** Extract and categorize technical skills.
- **Job Matching:** Compare extracted skills with job role requirements.
- **Skill Gap Analysis:** Identify missing skills.
- **Career Roadmap:** Receive learning recommendations based on skill gaps.
- **Resume History:** Save, view, and delete previous resume analyses.
- **PDF Reports:** Download resume analysis reports.
- **Profile Management:** Update profile information and change passwords.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| UI & Animation | GSAP, Lucide React |
| Backend | Java, Spring Boot |
| AI/Analysis Service | Python, FastAPI |
| Database | MySQL |
| Authentication | JWT |
| Build Tools | Maven, npm |

## Project Architecture

```text
CareerIntelligence/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── java_backend/
│   └── career-backend/
│       ├── src/
│       └── pom.xml
│
├── python_service/
│   ├── api.py
│   ├── advanced_resume_analyzer.py
│   ├── job_comparator.py
│   └── learning_recommender.py
│
├── datasets/
│   └── sample_resume.pdf
│
├── venv/
│
└── README.md
```

## Installation and Setup

### Prerequisites

- Java JDK
- Python
- Node.js and npm
- MySQL
- Maven
- Git

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd CareerIntelligence
```

### 2. Configure Environment Variables

Set these variables in the CMD terminal before starting the Java backend:

```cmd
set DB_URL=jdbc:mysql://localhost:3306/career_intelligence_db?createDatabaseIfNotExist=true
set DB_USERNAME=root
set DB_PASSWORD=YOUR_MYSQL_PASSWORD
set JWT_SECRET=YOUR_GENERATED_SECRET

### 3. Start the Python Service

Open Terminal 1 in the project root:

```bash
venv\Scripts\activate
venv\Scripts\python.exe -m uvicorn python_service.api:app --reload
```

Python API:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 4. Start the Java Backend

Open Terminal 2:

```bash
cd java_backend/career-backend
mvn spring-boot:run
```

Java backend:

`http://localhost:8080`

### 5. Start the React Frontend

Open Terminal 3:

```bash
cd frontend
npm install
npm run dev
```

Open the frontend using the URL displayed in the terminal, normally:

`http://localhost:5173`

## Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register` | Register a user |
| POST | `/api/auth/login` | Login |
| GET | `/api/profile` | Get profile |
| PUT | `/api/profile` | Update profile |
| PUT | `/api/profile/change-password` | Change password |
| POST | `/api/analyze-resume` | Analyze resume |
| GET | `/api/history` | Get resume history |

Protected endpoints require JWT authentication.

## Application Workflow

1. User registers or logs in.
2. User uploads a PDF resume.
3. Java backend communicates with the Python analysis service.
4. Python extracts skills and performs career analysis.
5. Job matching and skill-gap analysis are generated.
6. Learning recommendations are displayed.
7. Analysis is saved in MySQL.
8. User can revisit previous analyses and download reports.

## Future Enhancements

- Integration with live job market data.
- More advanced AI-based resume recommendations.
- Personalized interview preparation.
- Resume scoring and improvement suggestions.
- Additional career domains and job roles.

## Author

Developed as a full-stack AI-powered career intelligence project.

---

**CareerIQ – Understand Your Skills. Discover Your Career.**