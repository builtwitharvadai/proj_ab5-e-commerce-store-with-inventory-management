# E-Commerce Store with Inventory Management

A comprehensive e-commerce platform that enables online product sales with integrated inventory tracking and management capabilities. The system allows customers to browse and purchase products while providing administrators with real-time inventory control and stock management features.

## Features

- **Customer Features**
  - Product browsing and search
  - Shopping cart management
  - Secure checkout process
  - Order tracking

- **Administrative Features**
  - Product catalog management
  - Real-time inventory tracking
  - Stock level monitoring and alerts
  - Order processing and fulfillment
  - Sales analytics and reporting

## Technology Stack

- **Backend**: Python 3.11+, FastAPI
- **Database**: PostgreSQL
- **Cache**: Redis
- **API Documentation**: OpenAPI/Swagger

## Prerequisites

- Python 3.11 or higher
- PostgreSQL 13+
- Redis 6+
- Poetry (Python dependency management)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd proj_ab5-e-commerce-store-with-inventory-management
```

### 2. Install Dependencies

This project uses Poetry for dependency management. Install Poetry if you haven't already:

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

Install project dependencies:

```bash
poetry install
```

### 3. Environment Configuration

Copy the example environment file and configure your settings:

```bash
cp .env.example .env
```

Edit `.env` and configure the following variables:
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `SECRET_KEY`: Application secret key for security
- `JWT_SECRET_KEY`: JWT token signing key
- `ENVIRONMENT`: Set to `dev`, `staging`, or `prod`

### 4. Database Setup

Run database migrations:

```bash
poetry run alembic upgrade head
```

### 5. Run the Application

Start the development server:

```bash
poetry run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

## Development Workflow

### Running Tests

```bash
poetry run pytest
```

### Code Formatting

```bash
poetry run black .
```

### Linting

```bash
poetry run ruff check .
```

### Security Scanning

```bash
poetry run bandit -r app/
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py
│   ├── api/
│   ├── models/
│   ├── schemas/
│   └── services/
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Environment Variables

See `.env.example` for a complete list of available configuration options.

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests and linting
4. Submit a pull request

## License

[Add your license information here]
