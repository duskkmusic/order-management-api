# 🚀 Order Management API

RESTful API for order management built with **FastAPI**, featuring JWT authentication, SQLAlchemy ORM and clean architecture principles.

---

## 📌 Features

- 🔐 JWT Authentication
- 👤 User registration and login
- 📦 Order creation and management
- 🗄️ SQLite database (easily adaptable to PostgreSQL)
- 📑 Automatic interactive documentation (Swagger & ReDoc)

---

## 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- SQLAlchemy
- Pydantic
- Passlib (password hashing)
- Python-JOSE (JWT handling)
- Uvicorn (ASGI server)

---

## 📂 Project Structure

```
project/
│
├── main.py
├── models.py
├── schemas.py
├── dependencies.py
├── auth_routes.py
├── order_routes.py
├── database.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/order-management-api.git
cd order-management-api
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Create .env file

Create a `.env` file in the root directory:

```
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## ▶️ Running the Application

```bash
uvicorn main:app --reload
```

Application will be available at:

```
http://127.0.0.1:8000
```

---

## 📖 API Documentation

- Swagger UI:
  `http://127.0.0.1:8000/docs`

- ReDoc:
  `http://127.0.0.1:8000/redoc`

---

## 🔐 Authentication Flow

1. Register a user
2. Login to receive an access token
3. Use the token in the Authorization header:

```
Authorization: Bearer <your_token>
```

---


## 📄 License

This project is for educational and portfolio purposes.
