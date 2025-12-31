# Zephron E-Commerce Platform

A full-featured Django-based e-commerce platform with comprehensive admin dashboard.

**Live Demo:** http://127.0.0.1:8000  
**Repository:** https://github.com/pompout03/Zephron.git

---

## 🚀 Quick Start Guide

Follow these steps to set up and run the project on your local machine.

### Prerequisites

- Python 3.8+ installed
- Node.js and npm installed
- MySQL installed (optional - SQLite works for testing)
- Git installed

---

## 📦 Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/pompout03/Zephron.git
cd Zephron
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install django python-dotenv pillow mysqlclient
```

### 4. Install Node Dependencies (for Tailwind CSS)

```bash
npm install
```

### 5. Create Environment File

Create a `.env` file in the root directory with the following content:

```env
# Django Settings
SECRET_KEY=your-secret-key-here-change-this-to-something-random
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# Database (Optional - defaults to SQLite if not set)
# DB_ENGINE=django.db.backends.mysql
# DB_NAME=zephron
# DB_USER=root
# DB_PASSWORD=
# DB_HOST=localhost
# DB_PORT=3306
```

**Important:** 
- Replace `your-secret-key-here-change-this-to-something-random` with a secure random string
- You can generate one using: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`

### 6. Set Up Database

**Option A: Use SQLite (Easiest for testing)**

The project will automatically use SQLite (`db.sqlite3`) if MySQL is not configured. Just run:

```bash
python manage.py migrate
```

**Option B: Use MySQL (Production-like)**

1. Create a MySQL database:
   ```sql
   CREATE DATABASE zephron CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

2. Update your `.env` file with MySQL credentials

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

### 7. Create Admin User

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 8. Load Sample Data (Optional)

If you have sample data fixtures:
```bash
python manage.py loaddata fixtures/sample_data.json
```

### 9. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000**

---

## 🎯 Accessing the Application

### Customer-Facing Site
- Homepage/Shop: http://127.0.0.1:8000
- Product Details: Click any product
- Cart: http://127.0.0.1:8000/cart/
- Wishlist: http://127.0.0.1:8000/wishlist/

### Admin Dashboard
- Login: http://127.0.0.1:8000/dashboard/
- Use the superuser credentials you created earlier

### Django Admin
- Admin Panel: http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
Zephron/
├── Zephron/          # Main project configuration
├── products/         # Product catalog management
├── orders/           # Order processing
├── cart/             # Shopping cart
├── accounts/         # User authentication
├── dashboard/        # Admin dashboard
├── wishlist/         # Wishlist feature
├── core/             # Global utilities
├── support/          # Customer support
├── manage.py         # Django management script
├── .env              # Environment variables (create this)
└── README.md         # This file
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key (required) | - |
| `DEBUG` | Debug mode (True/False) | False |
| `ALLOWED_HOSTS` | Comma-separated hosts | 127.0.0.1,localhost |
| `DB_ENGINE` | Database engine | SQLite |
| `DB_NAME` | Database name | db.sqlite3 |
| `DB_USER` | Database user | - |
| `DB_PASSWORD` | Database password | - |
| `DB_HOST` | Database host | localhost |
| `DB_PORT` | Database port | 3306 |

---

## 🧪 Testing the Application

### 1. Create Test Products

1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Add Categories, Products, and Suppliers

Or use the dashboard:
1. Go to http://127.0.0.1:8000/dashboard/
2. Navigate to Catalog > Products
3. Click "Add New Product"

### 2. Place Test Orders

1. Browse products at http://127.0.0.1:8000
2. Add items to cart
3. Complete checkout process

### 3. Manage Orders in Dashboard

1. Go to http://127.0.0.1:8000/dashboard/
2. Navigate to Sales > Orders
3. View order details, update status, generate invoices

---

## 🛠️ Common Commands

### Run Development Server
```bash
python manage.py runserver
```

### Create Migrations
```bash
python manage.py makemigrations
```

### Apply Migrations
```bash
python manage.py migrate
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Collect Static Files (for production)
```bash
python manage.py collectstatic
```

### Run Django Shell
```bash
python manage.py shell
```

---

## 🔧 Troubleshooting

### Issue: Module not found errors
**Solution:** Make sure you've activated the virtual environment and installed all dependencies
```bash
pip install -r requirements.txt  # if requirements.txt exists
```

### Issue: Database errors
**Solution:** Run migrations
```bash
python manage.py migrate
```

### Issue: Static files not loading
**Solution:** 
1. For development, ensure `DEBUG=True` in `.env`
2. Run `python manage.py collectstatic` if needed

### Issue: Port already in use
**Solution:** Run on a different port
```bash
python manage.py runserver 8080
```

### Issue: MySQL connection errors
**Solution:** 
1. Ensure MySQL is running
2. Check credentials in `.env`
3. Or switch to SQLite by commenting out MySQL settings in `.env`

---

## 📚 Features

### Customer Features
- ✅ Product browsing with filtering
- ✅ Shopping cart
- ✅ Wishlist
- ✅ User registration & authentication
- ✅ Order placement
- ✅ Product search

### Admin Dashboard Features
- ✅ Product management (CRUD)
- ✅ Category management
- ✅ Order management with status tracking
- ✅ Invoice generation (PDF)
- ✅ Packing slip generation (PDF)
- ✅ Shipment tracking
- ✅ Returns (RMA) management
- ✅ Supplier management
- ✅ Analytics dashboard

---

## 🚀 Deployment

For production deployment, please refer to:
- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- Set `DEBUG=False`
- Configure proper database (PostgreSQL/MySQL)
- Set up static file serving (Nginx/Whitenoise)
- Configure email backend
- Enable HTTPS

---

## 📖 Documentation

- Full project report: See `project_report.md` in artifacts
- Technical documentation: Available in code comments
- API documentation: Coming soon

---

## 💡 Support

For issues or questions:
- Check the troubleshooting section above
- Review Django documentation: https://docs.djangoproject.com/
- Contact: pompout03

---

## 📄 License

This project is proprietary. All rights reserved.

---

## 🎉 Getting Started Checklist

- [ ] Clone repository
- [ ] Create virtual environment
- [ ] Install Python dependencies
- [ ] Install Node dependencies
- [ ] Create `.env` file with SECRET_KEY
- [ ] Run migrations
- [ ] Create superuser
- [ ] Start development server
- [ ] Access http://127.0.0.1:8000
- [ ] Login to dashboard at /dashboard/
- [ ] Create test products
- [ ] Test the application

---

**Happy coding! 🚀**
