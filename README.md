MyEyeOps
MyEyeOps is a lightweight monitoring, alerting, and incident management platform built using
Python and FastAPI. It continuously monitors system resources and APIs, detects incidents based
on thresholds, persists them, and provides both REST APIs and a visual dashboard for
observability.
Features
- System monitoring (CPU & Memory)
- API health monitoring
- Threshold-based alerting
- Incident lifecycle management (OPEN / RESOLVED)
- Persistent storage using SQLite
- REST API built with FastAPI
- Interactive Swagger documentation
- HTML dashboard for incident visibility
Architecture Overview
System Monitor and API Monitor generate alerts which are processed by the Incident Engine.
Incidents are persisted in SQLite and exposed via FastAPI APIs and an HTML dashboard.
Tech Stack
Python 3, FastAPI, Uvicorn, SQLite, Jinja2, psutil
How to Run
1. Create virtual environment
2. Install dependencies using requirements.txt
3. Start monitoring services using app.py
4. Start API using uvicorn
Endpoints
/health – Service health
/incidents – Incident list
/dashboard – HTML dashboard
/docs – Swagger documentation
Future Enhancements
Dockerization, single-command startup, authentication, MySQL/PostgreSQL support, notifications
Author
Sathya – DevOps / SRE Portfolio Project