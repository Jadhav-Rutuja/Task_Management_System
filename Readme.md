Task Manager (Django + MongoDB + React)
=====================================

Overview
--------
This project is a full-stack Task Manager using Django (REST API) with MongoDB (via mongoengine) and a React frontend. The backend exposes REST endpoints for user registration/login and task CRUD. The frontend (in `frontend/`) communicates with the API and stores a simple session in `localStorage`.

Prerequisites
-------------
- Python 3.10+ (Windows)
- Node.js 16+ and npm
- MongoDB running locally or accessible via connection string (default: `mongodb://localhost:27017/`)

Backend (Django) Setup
----------------------
1. Open a terminal and change to the backend folder:

```powershell
cd "TaskManager"
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

3. Install dependencies. If a `requirements.txt` exists, use it; otherwise install the common packages:

```powershell
pip install -r requirements.txt
```

4. Configure MongoDB connection if needed:

- By default the project connects to `mongodb://localhost:27017/` in `TaskManager/settings.py` using `mongoengine.connect()`.
- If your MongoDB URI is different, update the connection in `TaskManager/settings.py` accordingly.

5. Django migrations note:

- This project uses `mongoengine` for MongoDB-backed models. Those models do not use Django's ORM migrations. Running `python manage.py migrate` may fail or be unnecessary for mongoengine documents. If your project includes standard Django apps that require migrations (sessions, admin), run `python manage.py migrate` and resolve any DB backend errors.

6. Run the Django development server:

```powershell
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/` by default.

Frontend (React) Setup
----------------------
1. Open a new terminal and change to the frontend folder:

```powershell
cd "TaskManager\frontend"
```

2. Install Node dependencies and start the dev server:

```powershell
npm install
npm start
```

The React app runs at `http://localhost:3000/` and expects the API at `http://localhost:8000/api/`.

Common Commands
---------------
- Start backend:

```powershell
cd TaskManager
.\.venv\Scripts\activate
python manage.py runserver
```

- Start frontend:

```powershell
cd TaskManager\frontend
npm start
```

Quick Manual Test Flow
---------------------
1. Open the React app in the browser: `http://localhost:3000/`.
2. Register a new user via the Register form.
3. Login with the user; the app saves `user_id` and `username` to `localStorage`.
4. Create, edit, and delete tasks. The API enforces per-user task isolation using the `user_id` header or request body.

Useful Files
------------
- Backend Django app: `TaskManager/` (settings, urls)
- Mongo models & API: `Tasks/` and `Users/`
- Frontend React app: `TaskManager/frontend/`

