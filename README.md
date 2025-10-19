# Spy Cat Agency API

> A FastAPI-based backend system for managing spy cats, their missions, and targets.  
> Built as part of a technical challenge to demonstrate clean architecture, SOLID principles, and production-ready API design.

---

## Overview

**Spy Cat Agency (SCA)** helps coordinate feline secret agents across the globe.  
Each cat can handle one mission at a time, and each mission may contain **1–3 unique targets**.  
Cats can:
- Record **notes** about their targets,
- Mark targets as **completed**,  
- Automatically complete a mission when all targets are done.

### Core Features

#### Cats
- Create, read, update, and delete cats  
- Validate breed via [The Cat API](https://api.thecatapi.com/v1/breeds)  
- Update cat salary  
- Prevent deletion if the cat is assigned to an active mission  

#### Missions
- Create a mission together with 1–3 unique targets  
- Assign or unassign a cat to a mission  
- Update target notes or mark targets completed  
- Automatically complete a mission when all targets are done  
- Prevent mission deletion if assigned to a cat  

---

## Installation & Setup

### Clone the Repository
```bash
git clone https://github.com/<your_username>/spy-cat-agency.git
cd spy-cat-agency
```

### Create and Activate Virtual Environment

It’s recommended to use a virtual environment to isolate project dependencies.

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

####  On macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Install Dependencies

Once the virtual environment is active, install the required Python packages:

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Although the project works out of the box with default settings (from `config.py`)


###  Run the Application

Start the FastAPI server locally with:

```bash
uvicorn app.main:app --reload
```


### Then open your browser at:

Swagger UI - http://127.0.0.1:8000/docs

ReDoc - http://127.0.0.1:8000/redoc

Note: The SQLite database (sca.db) will be automatically created on first run —
you don’t need to initialize it manually.


You’re Ready!

After following these steps, the API will be fully functional.
You can create spy cats, assign missions, update targets, and verify all logic directly from Swagger UI.