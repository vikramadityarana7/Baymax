# Baymax | Personal Health Companion

Baymax is a healthcare workflow prototype built with React and Django REST Framework. It explores how a patient can discover relevant doctor specialties, request an appointment and view appointment information.

**Development prototype.** The doctor suggestion functionality uses keyword-to-specialty mapping. It does not make medical diagnoses or claim to provide AI-generated medical advice. Use synthetic demo records only.

## Implemented in the codebase

- Doctor specialty suggestions based on symptom keywords.
- Doctor and patient registration endpoints and doctor profile listing.
- Appointment creation, listing and status updates through Django REST Framework.
- React screens for patient and doctor workflows.

## Architecture

```mermaid
flowchart TD
    U[Patient or doctor] --> R[React UI]
    R -->|REST requests| D[Django REST Framework]
    D --> P[User and doctor profiles]
    D --> A[Appointment records]
    P --> S[(SQLite)]
    A --> S
```

| Layer | Technology |
| --- | --- |
| Frontend | React, Axios, Tailwind CSS |
| Backend | Django, Django REST Framework, Django CORS Headers |
| Database | SQLite for local development |

## Run locally

Prerequisites: Python 3.11 or 3.12, Node.js and npm.

```bash
git clone https://github.com/vikramadityarana7/Baymax.git
cd Baymax/baymax-main/baymax
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 127.0.0.1:8000
```

A new local SQLite database is created through Django migrations. The synthetic seed command supersedes the previous personal-name demo seed scripts. The optional `seed_demo` command creates synthetic doctor and patient profiles and one sample appointment without embedding account passwords. Set `DJANGO_SECRET_KEY` to a locally generated secret if you require a stable development key across restarts.

In a second terminal:

```bash
cd Baymax/baymax-main/baymax/frontend
npm ci
npm start
```

Open http://localhost:3000. The local API runs on http://127.0.0.1:8000.

## Example API routes

| Method | Path | Purpose |
| --- | --- | --- |
| GET | /api/users/doctors/ | List doctor profiles |
| GET | /api/users/suggest-doctors/?symptoms=fever | Demonstrate keyword-based specialty filtering |
| POST | /api/users/register/patient/ | Create a patient profile |
| POST | /api/appointments/ | Create an appointment |
| GET | /api/appointments/ | List demo appointments |

## Source map

- [User registration and specialty matching](baymax-main/baymax/baby/)
- [Appointment API](baymax-main/baymax/appointments/)
- [React application](baymax-main/baymax/frontend/)

## Limitations and next steps

- The existing frontend uses simulated login and the appointment endpoints permit unauthenticated access. Full authentication, ownership checks and role-based authorization are required before real use or deployment.
- AI chatbot, nutrition tracking and medication substitution are planned ideas.
- No clinical evaluation or production deployment is claimed. Keep the development server local and use fictional records.

## Project documentation

Baymax was developed as an academic personal health companion prototype. This README describes the accessible code and its current limitations.
