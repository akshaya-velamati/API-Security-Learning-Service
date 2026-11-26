# API Security Learning Service

## Overview

API Security Learning Service is a deliberately vulnerable API developed using Python and FastAPI to understand API security concepts and practice identifying security vulnerabilities.

The project provides a learning environment for exploring API behavior, testing security weaknesses, and understanding how insecure implementations can affect applications.

## Technologies Used

- Python
- FastAPI
- SQLite / Database (confirm the database configuration)
- Uvicorn
- REST APIs

## Project Structure

```text
API-Security-Learning-Service/
│
├── app/
│   └── Application source code
│
├── demo.db
├── requirements.txt
└── README.md
```

## Features

- REST API development using FastAPI
- API endpoint testing
- Practical security testing
- SQL injection learning and demonstration
- Understanding insecure API implementations

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/akshaya-velamati/API-Security-Learning-Service.git
```

### 2. Navigate to the project

```bash
cd API-Security-Learning-Service
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

_Note: Adjust the application entry point if your main Python file is located elsewhere._

### 5. Access the API documentation

Open your browser:

```text
http://127.0.0.1:8000/docs
```

## Learning Objectives

- Understand REST API architecture.
- Explore common API security vulnerabilities.
- Learn how SQL injection attacks work.
- Practice API testing.
- Understand the importance of secure API development.

## Disclaimer

This project is developed strictly for educational purposes. Security testing should only be performed in authorized environments.

## Author

**Akshaya Velamati**

GitHub: https://github.com/akshaya-velamati
