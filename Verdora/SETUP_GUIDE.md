# Verdora - Complete Setup Guide

This guide will walk you through setting up the Verdora application from scratch.

## 📋 Prerequisites

Before starting, ensure you have the following installed:

### Required Software
1. **Python 3.8 or higher**
   - Check version: `python --version` or `python3 --version`
   - Download: https://www.python.org/downloads/

2. **MySQL 8.0 or higher**
   - Check version: `mysql --version`
   - Download: https://dev.mysql.com/downloads/

3. **pip (Python Package Manager)**
   - Usually comes with Python
   - Check: `pip --version` or `pip3 --version`

4. **Git (Optional)**
   - For cloning the repository
   - Download: https://git-scm.com/downloads

## 🔧 Step-by-Step Installation

### Step 1: Download/Clone the Project

**Option A: Using Git**
```bash
git clone <repository-url>
cd verdora
```

**Option B: Download ZIP**
- Download the project as ZIP
- Extract to your desired location
- Navigate to the folder in terminal

### Step 2: Set Up Python Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

**If you encounter errors:**

On **Ubuntu/Debian**:
```bash
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
pip install mysqlclient
```

On **macOS**:
```bash
brew install mysql
pip install mysqlclient
```

On **Windows**:
- Download MySQL Connector from: https://dev.mysql.com/downloads/connector/python/
- Or use pre-built wheel:
```bash
pip install mysqlclient‑1.4.6‑cp38‑cp38‑win_amd64.whl
```

### Step 4: MySQL Database Setup

#### 4.1 Start MySQL Service

**Windows:**
- Open Services (Win + R, type `services.msc`)
- Find MySQL80 service and start it

**macOS:**
```bash
brew services start mysql
```

**Linux:**
```bash
sudo systemctl start mysql
sudo systemctl enable mysql
```

#### 4.2 Access MySQL

```bash
mysql -u root -p
```
Enter your MySQL root password when prompted.

#### 4.3 Create Database and User (Optional but Recommended)

```sql
-- Create database
CREATE DATABASE verdora_db;

-- Create dedicated user (optional but recommended)
CREATE USER 'verdora_user'@'localhost' IDENTIFIED BY 'secure_password';

-- Grant privileges
GRANT ALL PRIVILEGES ON verdora_db.* TO 'verdora_user'@'localhost';

-- Apply changes
FLUSH PRIVILEGES;

-- Exit MySQL
EXIT;
```

#### 4.4 Import Database Schema

**Option A: From MySQL prompt**
```bash
mysql -u root -p verdora_db
```
Then inside MySQL:
```sql
source /path/to/verdora/backend/database_schema.sql
```

**Option B: From command line**
```bash
mysql -u root -p verdora_db < backend/database_schema.sql
```

#### 4.5 Verify Database Setup

```bash
mysql -u root -p
```

```sql
USE verdora_db;
SHOW TABLES;
SELECT COUNT(*) FROM plants;  -- Should return 5
SELECT COUNT(*) FROM products;  -- Should return 5
SELECT COUNT(*) FROM events;  -- Should return 5
EXIT;
```

### Step 5: Configure Application

Edit `backend/app.py` and update the MySQL configuration:

```python
# Line 17-21 in app.py
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'  # or 'verdora_user'
app.config['MYSQL_PASSWORD'] = 'your_actual_password'  # Change this!
app.config['MYSQL_DB'] = 'verdora_db'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'
```

**Important:** Replace `'your_password'` with your actual MySQL password!

### Step 6: Run the Application

```bash
# Make sure you're in the backend directory
cd backend

# Run the Flask application
python app.py
```

You should see output similar to:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 7: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

## 🎉 Success! You should now see the Verdora homepage.

---

## 🧪 Testing the Application

### Create a Test Account

1. Click "Login" in the navigation
2. Click "Register here"
3. Fill in the registration form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `test123`
   - Full Name: `Test User`
   - Phone: `1234567890`
4. Click "Create Account"

### Test Shopping Flow

1. Browse the homepage
2. Navigate to "Shopping"
3. Click on a plant or product
4. Click "Add to Cart"
5. View your cart
6. Proceed to checkout
7. Fill in shipping details
8. Select a payment method
9. Place order

### Test Events

1. Navigate to "Events"
2. Click "Register Now" on an event
3. Verify registration success

### Test Contact Form

1. Navigate to "Contact"
2. Fill in the contact form
3. Submit the message

---

## 🐛 Troubleshooting

### Issue 1: "ModuleNotFoundError: No module named 'MySQLdb'"

**Solution:**
```bash
pip install mysqlclient
```

If still fails, install system dependencies first (see Step 3).

### Issue 2: "Access denied for user 'root'@'localhost'"

**Solution:**
- Check your MySQL password in `app.py`
- Reset MySQL root password if needed:
```sql
ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
```

### Issue 3: "Can't connect to MySQL server"

**Solution:**
- Ensure MySQL service is running
- Check if MySQL is running on default port 3306:
```bash
netstat -an | grep 3306
```

### Issue 4: "Template not found"

**Solution:**
- Verify the project structure is correct
- Make sure `template_folder` path in `app.py` is correct
- Check that all HTML files are in `frontend/templates/`

### Issue 5: CSS/JS not loading

**Solution:**
- Verify `static_folder` path in `app.py`
- Check that CSS is in `frontend/static/css/`
- Check that JS is in `frontend/static/js/`
- Clear browser cache (Ctrl+Shift+Delete)

### Issue 6: Port 5000 already in use

**Solution:**
- Change the port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```
Then access at: `http://localhost:5001`

---

## 🔐 Security Recommendations

### For Development
1. Keep debug mode ON for easier troubleshooting
2. Use simple passwords for testing

### For Production
1. **Change the secret key** in `app.py`:
```python
app.secret_key = 'generate-a-strong-random-key-here'
```
Generate a secure key:
```python
import secrets
print(secrets.token_hex(32))
```

2. **Disable debug mode:**
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

3. **Use environment variables for sensitive data:**
```python
import os
app.config['MYSQL_PASSWORD'] = os.environ.get('DB_PASSWORD')
```

4. **Use HTTPS** in production
5. **Set up firewall rules**
6. **Regular database backups**

---

## 📱 Mobile Testing

To test on mobile devices on the same network:

1. Find your computer's IP address:

**Windows:**
```bash
ipconfig
```
Look for "IPv4 Address"

**macOS/Linux:**
```bash
ifconfig | grep inet
```

2. Update `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

3. Access from mobile browser:
```
http://YOUR_IP_ADDRESS:5000
```
Example: `http://192.168.1.100:5000`

---

## 🚀 Production Deployment

### Using Gunicorn (Recommended for Production)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Run with Gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Nginx as Reverse Proxy

1. Install Nginx
2. Configure Nginx:
```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /path/to/verdora/frontend/static;
    }
}
```

---

## 📊 Database Management

### Backup Database

```bash
mysqldump -u root -p verdora_db > verdora_backup.sql
```

### Restore Database

```bash
mysql -u root -p verdora_db < verdora_backup.sql
```

### Add More Sample Data

Connect to MySQL and insert data:
```sql
USE verdora_db;

INSERT INTO plants (category_id, plant_name, scientific_name, price, stock_quantity) 
VALUES (1, 'Fiddle Leaf Fig', 'Ficus lyrata', 1299.00, 20);
```

---

## 🛠 Development Tips

### Auto-reload on Code Changes

Flask debug mode automatically reloads on changes. Make sure:
```python
app.run(debug=True)
```

### View All Routes

```python
from flask import Flask
app = Flask(__name__)
print(app.url_map)
```

### Database Debugging

Enable MySQL query logging in `app.py`:
```python
import logging
logging.basicConfig()
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)
```

---

## 📞 Getting Help

If you encounter issues:

1. **Check the error message** - Most errors are self-explanatory
2. **Google the error** - Likely someone has faced it before
3. **Check GitHub Issues** - See if it's a known issue
4. **Stack Overflow** - Search for similar problems
5. **Contact Support** - info@verdora.com

---

## ✅ Verification Checklist

Before considering setup complete:

- [ ] Python dependencies installed
- [ ] MySQL running and accessible
- [ ] Database created and schema imported
- [ ] Sample data visible in database
- [ ] Flask application starts without errors
- [ ] Homepage loads successfully
- [ ] Can register a new user
- [ ] Can login with created user
- [ ] Can view products and plants
- [ ] Can add items to cart
- [ ] Can view events
- [ ] Contact form submits successfully
- [ ] CSS styling appears correctly
- [ ] JavaScript animations working
- [ ] Responsive on mobile view

---

## 🎓 Next Steps

After successful setup:

1. **Explore the codebase** - Understand the structure
2. **Customize colors/design** - Edit `style.css`
3. **Add more products** - Insert into database
4. **Integrate payment APIs** - Add Razorpay/PayPal keys
5. **Deploy to production** - Follow deployment guide
6. **Set up monitoring** - Add error tracking
7. **Create admin panel** - For managing inventory

---

**Congratulations! 🎉 You've successfully set up Verdora!**

Happy coding and growing green! 🌿
