🧩 Hackathon Todo App — Phase II (Full-Stack Web)
📌 Overview
This repository contains Phase II of the Hackathon Todo Application.
The project evolves from a console-based todo app into a modern, multi-user full-stack web application with persistent storage and authentication.
Development follows a strict spec-driven, agentic workflow using GitHub Spec-Kit Plus and Claude Code.
No manual coding is performed — all implementation is generated and iterated through specs, plans, and agent execution.
🎯 Phase II Objectives
Transform console todo logic into a web-based application
Support multiple authenticated users
Persist data using Neon Serverless PostgreSQL
Secure backend APIs using JWT authentication
Demonstrate spec-driven development using Agentic Dev Stack
🧠 Development Methodology
This project strictly follows the Agentic Dev Stack workflow:
Write specification (Spec-Kit Plus)
Generate implementation plan
Break plan into tasks
Implement via Claude Code
Review, test, and iterate
All features are implemented by referencing structured specs using:
Copy code

@specs/<path>.md
🧱 Technology Stack
Frontend
Next.js 16+ (App Router)
TypeScript
Tailwind CSS
Better Auth (JWT issuing)
Backend
Python FastAPI
SQLModel (ORM)
JWT authentication (token verification)
Database
Neon Serverless PostgreSQL
Spec-Driven Tooling
GitHub Spec-Kit Plus
Claude Code
🔐 Authentication Architecture
Authentication is handled using Better Auth on the frontend with JWT tokens.
Flow:
User signs up / logs in on frontend
Better Auth issues a JWT token
Frontend attaches token to API requests:
Copy code

Authorization: Bearer <token>
FastAPI backend verifies token using shared secret
User identity is extracted from JWT
All task operations are scoped to the authenticated user
🔑 Security Guarantees
Each user can only access their own tasks
All API endpoints require authentication
Stateless backend authentication (no session DB)
JWT tokens expire automatically
🔗 REST API Endpoints (Phase II)
All endpoints require a valid JWT token.
Method
Endpoint
Description
GET
/api/{user_id}/tasks
List all tasks
POST
/api/{user_id}/tasks
Create a task
GET
/api/{user_id}/tasks/{id}
Get task details
PUT
/api/{user_id}/tasks/{id}
Update a task
DELETE
/api/{user_id}/tasks/{id}
Delete a task
PATCH
/api/{user_id}/tasks/{id}/complete
Toggle completion
⚠️ Backend verifies that user_id in the URL matches the authenticated user from JWT.
🗂️ Monorepo Structure
Copy code

hackathon-todo-phase2-fullstack/
├── .spec-kit/              # Spec-Kit configuration
├── specs/                  # Structured specifications
│   ├── overview.md
│   ├── features/
│   ├── api/
│   ├── database/
│   └── ui/
├── frontend/               # Next.js app
│   ├── CLAUDE.md
│   └── ...
├── backend/                # FastAPI app
│   ├── CLAUDE.md
│   └── ...
├── CLAUDE.md               # Root agent instructions
├── docker-compose.yml
└── README.md
📄 Key Spec Files
@specs/overview.md — Project overview & phase
@specs/features/task-crud.md — Todo functionality
@specs/features/authentication.md — Auth behavior
@specs/api/rest-endpoints.md — API contracts
@specs/database/schema.md — Database schema
@specs/ui/* — UI components & pages
⚙️ Environment Variables
Frontend
Copy code

BETTER_AUTH_SECRET=your_shared_secret
Backend
Copy code

DATABASE_URL=postgresql://...
BETTER_AUTH_SECRET=your_shared_secret
⚠️ The JWT secret must match in both frontend and backend.
🚀 Running the Project (Development)
Backend
Copy code
Bash
cd backend
uvicorn main:app --reload --port 8000
Frontend
Copy code
Bash
cd frontend
npm install
npm run dev
Full Stack (Docker)
Copy code
Bash
docker-compose up
📍 Current Phase Status
✅ Phase I — Console Application
🟢 Phase II — Full-Stack Web Application (Current)
⬜ Phase III — AI Chatbot Integration (Upcoming)
🧠 Key Takeaway
This project demonstrates:
Spec-driven engineering
Agentic development with Claude Code
Secure full-stack architecture
Clear separation of concerns
Hackathon-ready engineering discipline