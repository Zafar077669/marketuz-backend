# MarketUz Backend

Scalable e-commerce backend platform built with Django, Django REST Framework, and PostgreSQL.

MarketUz Backend is designed as an API-first e-commerce system that provides product management, shopping cart functionality, order processing, authentication, and business workflows through a modular REST API architecture.

---

## Overview

The project simulates the core backend infrastructure of a modern online marketplace.

Main objectives:

- Product Catalog Management
- User Authentication
- Shopping Cart Operations
- Order Processing
- REST API Architecture
- Scalable Application Design

The system is structured to support future web applications, mobile applications, and third-party integrations.

---

## Technology Stack

| Layer | Technology |
|---------|------------|
| Language | Python 3 |
| Backend | Django |
| API | Django REST Framework |
| Authentication | JWT (SimpleJWT) |
| Database | PostgreSQL |
| Application Server | Gunicorn |
| Reverse Proxy | Nginx |
| Environment Management | python-decouple |
| Version Control | Git & GitHub |

---

## Architecture

```text
marketuz_backend/

├── users/
│   └── Authentication & User Management
│
├── products/
│   └── Product Catalog
│
├── cart/
│   └── Cart & CartItem Management
│
├── orders/
│   └── Order Processing
│
├── core/
│   └── Shared Utilities
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── media/
├── static/
├── manage.py
└── requirements.txt
```

---

## Core Features

### User Management

- Custom User Model
- JWT Authentication
- Access & Refresh Tokens
- Secure Password Storage

### Product Catalog

- Product Listing
- Product Details
- Category Organization
- Active Product Management

### Shopping Cart

- User-Based Cart System
- CartItem Management
- Quantity Updates
- Product Validation

Business flow:

```text
User → Cart → CartItem → Product
```

### Order Processing

- Cart to Order Conversion
- OrderItem Generation
- Total Price Calculation
- Checkout Workflow

Business flow:

```text
Cart → Checkout → Order → OrderItems
```

---

## API Design

The backend follows RESTful design principles and is intended for integration with:

- Web Applications
- Mobile Applications
- Admin Dashboards
- Third-Party Services

Example resources:

```text
/api/products/
/api/cart/
/api/orders/
/api/auth/
```

---

## Database Design

Primary entities:

- User
- Product
- Category
- Cart
- CartItem
- Order
- OrderItem

The schema is designed around relational consistency and clear business ownership between entities.

---

## Security

Implemented security measures include:

- JWT Authentication
- Password Hashing
- Protected Endpoints
- Environment-Based Configuration
- Secret Key Isolation
- Database Credential Separation

Example configuration:

```env
DEBUG=False

SECRET_KEY=***

DB_NAME=***

DB_USER=***

DB_PASSWORD=***
```

---

## Development Setup

Clone repository:

```bash
git clone https://github.com/Zafar077669/marketuz-backend.git

cd marketuz-backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Create administrator:

```bash
python manage.py createsuperuser
```

Run development server:

```bash
python manage.py runserver
```

---

## Engineering Principles

The project was developed with emphasis on:

- Modular Architecture
- Separation of Concerns
- Reusable Components
- API-First Design
- Maintainable Code Structure
- Business-Oriented Data Modeling

---

## Use Cases

- E-commerce Platforms
- Online Marketplaces
- Startup MVP Backends
- Mobile Commerce APIs
- Educational Backend Projects
- Portfolio Demonstrations

---

## Project Status

Implemented modules include:

- Authentication System
- Product Management
- Cart Management
- Order Management
- PostgreSQL Integration
- JWT Authorization
- Nginx & Gunicorn Configuration

The architecture allows future expansion with payment systems, inventory management, notifications, analytics, and recommendation services.

---

## Author

**Zafar Sharipov**

Python Backend Developer

GitHub:
https://github.com/Zafar077669
