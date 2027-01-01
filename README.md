# CareerIQ – AI-Powered Career Intelligence Platform

CareerIQ is a full-stack AI-powered career intelligence platform designed to help students and job seekers understand their career readiness. It analyzes PDF resumes, extracts technical skills, identifies skill gaps, compares candidates with job roles, and generates personalized learning recommendations.

## Project Overview

CareerIQ combines a React frontend, Java Spring Boot backend, and Python-based AI analysis service to provide an integrated career assessment experience.

Users can upload resumes, explore their technical skill profiles, evaluate job-role compatibility, receive learning recommendations, and access previously saved analyses.

## Key Features

- **JWT Authentication:** Secure user registration and login.
- **Resume Analysis:** Upload and analyze PDF resumes.
- **Skill Intelligence:** Extract, categorize, and evaluate technical skills.
- **Job Matching:** Compare candidate skills with different job roles.
- **Skill Gap Analysis:** Identify missing or underdeveloped skills.
- **Career Roadmap:** Generate personalized learning recommendations.
- **Resume History:** Save, view, refresh, and delete previous analyses.
- **PDF Reports:** Generate downloadable resume analysis reports.
- **Profile Management:** Access and manage user profile information.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| UI and Animation | GSAP, Lucide React |
| Backend | Java, Spring Boot |
| AI Analysis Service | Python, FastAPI |
| Database | MySQL |
| Authentication | JWT |
| Python Testing | Pytest |
| Build Tools | Maven, npm |

## System Architecture

```text
                  CAREERIQ PLATFORM

                    React Frontend
                    (Vite + React)
                          |
                          |
                 Java Spring Boot API
                    (REST + JWT)
                          |
                +---------+---------+
                |                   |
                |                   |
           MySQL Database      Python FastAPI
           (User & History)    (AI Analysis)
                                    |
                          +---------+---------+
                          |         |         |
                       Resume    Job Match   Learning
                       Analysis  & Skill Gap Recommendations
```

### Project Structure

```text
CareerIntelligence/
|
|-- frontend/
|   |-- src/
|   |-- public/
|   |-- package.json
|
|-- java_backend/
|   |-- career-backend/
|       |-- src/
|       |-- pom.xml
|
|-- python_service/
|   |-- api.py
|   |-- requirements.txt
|   |-- resume_processor/
|   |-- test_*.py
|   |-- *_demo.py
|
|-- datasets/
|   |-- sample_resume.pdf
|
|-- README.md
```

## Installation and Setup

### Prerequisites

Install the following tools:

- Java JDK
- Python 3
- Node.js and npm
- MySQL Server
- Maven
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/yashik-mittal/CareerIQ-.git
cd CareerIQ-
```

### 2. Set Up Python Dependencies

From the project root, run:

```cmd
python -m venv venv
venv\Scripts\activate
python -m pip install -r python_service\requirements.txt
```

### 3. Configure MySQL and Environment Variables

Create or configure your MySQL database:

`career_intelligence_db`

Set the following environment variables in the CMD terminal used to start the Java backend:

```cmd
set DB_URL=jdbc:mysql://localhost:3306/career_intelligence_db?createDatabaseIfNotExist=true
set DB_USERNAME=root
set DB_PASSWORD=YOUR_MYSQL_PASSWORD
set JWT_SECRET=YOUR_GENERATED_SECRET
```

Replace the placeholder values with your own credentials. Never commit passwords, tokens, or secret keys to GitHub.

Keep the Java backend terminal open after setting these variables.

### 4. Start the Python Analysis Service

Open Terminal 1 in the project root:

```cmd
venv\Scripts\python.exe -m uvicorn python_service.api:app --reload
```

Python API:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 5. Start the Java Backend

Open Terminal 2 in the project root:

```cmd
cd java_backend\career-backend
mvn spring-boot:run
```

Java backend:

`http://localhost:8080`

### 6. Start the React Frontend

Open Terminal 3 in the project root:

```cmd
cd frontend
npm install
npm run dev
```

Open the local frontend