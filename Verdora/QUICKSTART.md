# Verdora - Quick Start Guide

Get Verdora up and running in 5 minutes! ⚡

## 🚀 Super Quick Setup

### 1️⃣ Install Dependencies (2 minutes)

```bash
# Install Python packages
cd backend
pip install Flask Flask-MySQLdb mysqlclient Werkzeug
```

### 2️⃣ Setup Database (2 minutes)

```bash
# Start MySQL and create database
mysql -u root -p

# In MySQL prompt:
CREATE DATABASE verdora_db;
source /path/to/verdora/backend/database_schema.sql;
EXIT;
```

### 3️⃣ Configure Database (30 seconds)

Edit `backend/app.py` line 17-20:
```python
app.config['MYSQL_PASSWORD'] = 'YOUR_MYSQL_PASSWORD'
```

### 4️⃣ Run Application (30 seconds)

```bash
cd backend
python app.py
```

### 5️⃣ Open Browser

Navigate to: **http://localhost:5000**

---

## ✨ That's it! You're ready to go!

### Quick Test:
1. Click "Login" → "Register here"
2. Create account: `test@example.com` / `test123`
3. Browse Shopping → Add items to cart
4. Explore Events → Register for events

---

## 🐛 Quick Troubleshooting

**MySQL Connection Error?**
→ Check password in `app.py`

**Port 5000 in use?**
→ Change to `port=5001` in `app.py`

**Can't import MySQLdb?**
→ Run: `pip install mysqlclient`

---

## 📚 Need More Details?

- Full documentation: See `README.md`
- Detailed setup: See `SETUP_GUIDE.md`

**Happy planting! 🌿**
