# 🚀 MARKETUZ BACKEND — Production‑Ready E‑commerce REST API

![Django](https://img.shields.io/badge/Django-5.x-darkgreen)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-API-red)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Production-blue)
![Gunicorn](https://img.shields.io/badge/Gunicorn-WSGI-green)
![Nginx](https://img.shields.io/badge/Nginx-Reverse%20Proxy-brightgreen)

**MarketUz Backend** — bu real production serverda ishlayotgan, **API‑first** yondashuv asosida qurilgan professional **e‑commerce backend**.

Frontend’dan mustaqil, real biznes oqimlari (Product → Cart → Order) asosida ishlab chiqilgan.

🔗 **Live API:** [http://159.223.18.164/api/products/](http://159.223.18.164/api/products/)

---

## 📌 Loyihaning Maqsadi

* Real e‑commerce backend yaratish
* Frontendga to‘liq tayyor REST API
* Production‑ready deployment
* Katta loyihalar uchun to‘g‘ri arxitektura

---

## 🧠 Texnologiyalar

* **Python 3.12**
* **Django 5.x**
* **Django REST Framework**
* **JWT Authentication (SimpleJWT)**
* **PostgreSQL (Production)**
* **Gunicorn (WSGI)**
* **Nginx (Reverse Proxy)**
* **systemd (Service Manager)**

---

## 📂 Project Structure

```text
marketuz_backend/
├── cart/          # Cart & CartItem logic
├── products/      # Product catalog
├── orders/        # Order & checkout system
├── users/         # Custom User + Auth
├── core/          # Common utilities
├── config/        # Settings & URLs
├── media/         # Product images
├── static/        # Static files
├── manage.py
├── requirements.txt
└── .env
```

✔️ Modular architecture
✔️ Business logic app‑based ajratilgan
✔️ Scalable va maintainable

---

## 🔐 Authentication & Security

* **JWT Authentication** (Access + Refresh)
* **Custom User Model** (email orqali login)
* Password hashing
* Token‑based authorization

```python
AUTH_USER_MODEL = 'users.User'
```

✔️ Frontend uchun tayyor
✔️ Secure API access

---

## 📦 API Endpoints

### 🛍 Products

```http
GET /api/products/
```

* Product list
* Category filter
* Active products

**Response:**

```json
[
  {
    "id": 1,
    "title": "iPhone 15 Pro 128GB",
    "price": "14500000.00",
    "category": "phone",
    "is_active": true
  }
]
```

---

### 🛒 Cart System

* Har userga bitta cart
* CartItem unique (cart + product)
* Quantity update
* Remove item

**Flow:**

```
User → Cart → CartItem → Product
```

✔️ Toza model relations
✔️ Logical validation

---

### 📦 Order & Checkout

* Cart → Order conversion
* OrderItem saqlanadi
* Total price avtomatik hisoblanadi
* Checkoutdan keyin cart tozalanadi

**Flow:**

```
Cart → Checkout → Order → OrderItems
```

✔️ Real e‑commerce logic
✔️ Data consistency

---

## 🗄 Database

* **Development:** SQLite
* **Production:** PostgreSQL

```env
DB_NAME=marketuz_db
DB_USER=marketuz_user
DB_PASSWORD=********
```

✔️ Migration qilingan
✔️ Production ready schema

---

## ⚙️ Environment Configuration

`.env` fayl orqali boshqariladi:

```env
DEBUG=False
SECRET_KEY=********
ALLOWED_HOSTS=159.223.18.164
```

✔️ Secure configuration
✔️ Best practice

---

## ☁️ Deployment (Production)

### Server

* **DigitalOcean Droplet**
* **Ubuntu 24.04 LTS**

### Gunicorn

* WSGI server
* 2 workers
* systemd orqali boshqariladi

```ini
ExecStart=gunicorn --workers 2 --bind 127.0.0.1:8001 config.wsgi:application
```

### Nginx

* Reverse proxy
* Static & media support
* Port expose qilinmagan

✔️ Auto‑restart
✔️ Server rebootdan keyin ham ishlaydi

---

## ✅ Live Status

* ✅ Serverda ishlayapti
* ✅ API public
* ✅ Postman va curl bilan test qilingan

```bash
curl http://127.0.0.1:8001/api/products/
```

---

## 🎯 Kuchli Tomonlari

🔥 **Backend Developer uchun katta ustunliklar:**

* API‑first mindset
* Real production deployment
* Real e‑commerce business logic
* Linux, Nginx, Gunicorn tajribasi
* Middle+ darajadagi loyiha

---

## 🧑‍💻 Author

**Zafar Sharipov**
Backend Developer (Django / DRF)

---

## ⭐ Xulosa

Agar sen:

* real backend loyiha qidirayotgan bo‘lsang
* production serverda ishlashni ko‘rsatmoqchi bo‘lsang
* Middle+ darajani isbotlamoqchi bo‘lsang

👉 **MarketUz Backend — aynan shunday loyiha.**

⭐ Repo’ga star bosishni unutmang!
