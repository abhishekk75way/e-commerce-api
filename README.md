# E-Commerce API

A professional, high-performance E-Commerce RESTful API built with **FastAPI**, **SQLModel**, and **PostgreSQL**. This project provides a robust backend solution for managing users, products, orders, shopping carts, and payments.

## Features

- **User Authentication**: Secure signup and login with JWT (JSON Web Tokens) and bcrypt password hashing.
- **Product Management**: Create, read, update, and delete products.
- **Shopping Cart**: Add items, update quantities, and view cart contents.
- **Order Processing**: Place orders and track their status.
- **Payment Integration**: Secure payment processing endpoints.
- **Validation**: Strong data validation using Pydantic.
- **Database**: Efficient data relationships using SQLModel & SQLAlchemy with PostgreSQL.
- **Migrations**: Database schema management with Alembic.

## Tech Stack

- **Language**: Python 3.10+
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database Identity**: [PostgreSQL](https://www.postgresql.org/)
- **ORM**: [SQLModel](https://sqlmodel.tiangolo.com/) (SQLAlchemy powered)
- **Migrations**: [Alembic](https://alembic.sqlalchemy.org/)
- **Server**: [Uvicorn](https://www.uvicorn.org/)

## Getting Started

Follow these steps to set up the project locally.

### Prerequisites

- Python 3.9 or higher
- PostgreSQL installed and running
- git

### 1. Clone the Repository

```bash
git clone https://github.com/abhishekk75way/e-commerce-api.git
cd e-commerce-api
```

### 2. Create a Virtual Environment

It's recommended to use a virtual environment to manage dependencies.

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the root directory. You can copy the example file:

```bash
cp .env.example .env
```

Open `.env` and fill in your details:

```ini
DATABASE_URL="postgresql://username:password@localhost:5432/your_db_name"
JWT_SECRET="your-super-secret-key"
JWT_ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES="30"
```

> **Note:** Make sure the PostgreSQL database specified in `DATABASE_URL` exists.

### 5. Running the Application

Start the development server with Uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8003
```

The server will start at `http://127.0.0.1:8003`.

## Project Structure

```
e-commerce-api/
├── alembic/              # Database migration scripts
├── core/                 # Core configuration
├── db/                   # Database connection and session
├── models/               # SQLModel database models (Tables)
├── repositories/         # DAL (Data Access Layer) logic
├── routes/               # API Controllers (Routers)
├── schemas/              # Pydantic schemas (Request/Response)
├── services/             # Business logic layer
├── main.py               # Application entry point
├── requirements.txt      # Project dependencies
└── .env                  # Environment variables
```

## API Documentation

FastAPI provides automatic, interactive API documentation. Once the server is running, visit:

- **Swagger UI**: [http://127.0.0.1:8003/docs](http://127.0.0.1:8003/docs)
- **ReDoc**: [http://127.0.0.1:8003/redoc](http://127.0.0.1:8003/redoc)
