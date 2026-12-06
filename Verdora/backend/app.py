"""
Verdora - Online Plant Shopping and Nature Awareness System
Flask Backend Application
"""
import pymysql
pymysql.install_as_MySQLdb()
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
# Use a lightweight MySQL wrapper based on PyMySQL instead of the
# `flask_mysqldb` package (which depends on the mysqlclient C library
# and can be difficult to install on Windows). This wrapper exposes a
# `connection` property and a `commit()`-capable connection like
# `flask_mysqldb.MySQL`.
class MySQL:
    def __init__(self, app=None):
        self._conn = None
        self.app = None
        if app:
            self.init_app(app)

    def init_app(self, app):
        self.app = app
        self._connect()

    def _connect(self):
        cfg = self.app.config
        # Create a persistent connection for simple local/dev usage
        self._conn = pymysql.connect(
            host=cfg.get('MYSQL_HOST', 'localhost'),
            user=cfg.get('MYSQL_USER'),
            password=cfg.get('MYSQL_PASSWORD'),
            db=cfg.get('MYSQL_DB'),
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False,
        )

    @property
    def connection(self):
        # Ensure connection is alive, reconnect if necessary
        try:
            if self._conn is None:
                self._connect()
            else:
                self._conn.ping(reconnect=True)
        except Exception:
            self._connect()
        return self._conn
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
from datetime import datetime

app = Flask(__name__, 
            template_folder='../frontend/templates',
            static_folder='../frontend/static')

# Secret key for session management
app.secret_key = 'verdora_secret_key_2025'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'  # Update with your MySQL password
app.config['MYSQL_DB'] = 'verdora_db'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

try:
    mysql = MySQL(app)
except Exception as _e:
    # If DB connection fails at startup (wrong credentials or server down),
    # provide a clear runtime error when handlers attempt DB access rather
    # than crashing the whole process on import. This helps development
    # on machines where MySQL isn't configured yet.
    print("Warning: could not initialize MySQL connection - DB operations will fail until configured.")
    class _DBUnavailable:
        @property
        def connection(self):
            raise RuntimeError("Database not available. Check MySQL server and credentials in backend/app.py")

    mysql = _DBUnavailable()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Home Route
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    
    # Get featured plants
    cur.execute("""
        SELECT p.*, c.category_name 
        FROM plants p 
        LEFT JOIN categories c ON p.category_id = c.category_id 
        WHERE p.is_featured = TRUE 
        LIMIT 6
    """)
    featured_plants = cur.fetchall()
    
    # Get bestsellers
    cur.execute("""
        SELECT p.*, c.category_name 
        FROM plants p 
        LEFT JOIN categories c ON p.category_id = c.category_id 
        WHERE p.is_bestseller = TRUE 
        LIMIT 8
    """)
    bestsellers = cur.fetchall()
    
    # Get categories
    cur.execute("SELECT * FROM categories WHERE category_type = 'plant'")
    plant_categories = cur.fetchall()
    
    cur.execute("SELECT * FROM categories WHERE category_type = 'product'")
    product_categories = cur.fetchall()
    
    cur.close()
    
    return render_template('index.html', 
                         featured_plants=featured_plants,
                         bestsellers=bestsellers,
                         plant_categories=plant_categories,
                         product_categories=product_categories)

# Registration Route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        full_name = request.form.get('full_name', '')
        phone = request.form.get('phone', '')
        
        password_hash = generate_password_hash(password)
        
        cur = mysql.connection.cursor()
        
        # Check if user exists
        cur.execute("SELECT * FROM users WHERE email = %s OR username = %s", (email, username))
        existing_user = cur.fetchone()
        
        if existing_user:
            flash('Email or username already exists', 'danger')
            cur.close()
            return redirect(url_for('register'))
        
        # Insert new user
        cur.execute("""
            INSERT INTO users (username, email, password_hash, full_name, phone) 
            VALUES (%s, %s, %s, %s, %s)
        """, (username, email, password_hash, full_name, phone))
        
        mysql.connection.commit()
        cur.close()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        cur.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            session['email'] = user['email']
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('login.html')

# Logout Route
@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'info')
    return redirect(url_for('index'))

# About Route
@app.route('/about')
def about():
    return render_template('about.html')

# Contact Route
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form.get('phone', '')
        subject = request.form.get('subject', '')
        message = request.form['message']
        
        cur = mysql.connection.cursor()
        cur.execute("""
            INSERT INTO contact_messages (name, email, phone, subject, message) 
            VALUES (%s, %s, %s, %s, %s)
        """, (name, email, phone, subject, message))
        mysql.connection.commit()
        cur.close()
        
        flash('Thank you for contacting us! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

# Shopping Route
@app.route('/shopping')
def shopping():
    cur = mysql.connection.cursor()
    
    category_filter = request.args.get('category', '')
    search_query = request.args.get('search', '')
    
    # Get all plants
    query = """
        SELECT p.*, c.category_name 
        FROM plants p 
        LEFT JOIN categories c ON p.category_id = c.category_id 
        WHERE 1=1
    """
    params = []
    
    if category_filter:
        query += " AND c.category_name = %s"
        params.append(category_filter)
    
    if search_query:
        query += " AND (p.plant_name LIKE %s OR p.scientific_name LIKE %s OR p.description LIKE %s)"
        search_param = f"%{search_query}%"
        params.extend([search_param, search_param, search_param])
    
    query += " ORDER BY p.created_at DESC"
    
    cur.execute(query, tuple(params))
    plants = cur.fetchall()
    
    # Get all products
    query = """
        SELECT p.*, c.category_name 
        FROM products p 
        LEFT JOIN categories c ON p.category_id = c.category_id 
        WHERE 1=1
    """
    params = []
    
    if category_filter:
        query += " AND c.category_name = %s"
        params.append(category_filter)
    
    if search_query:
        query += " AND (p.product_name LIKE %s OR p.description LIKE %s)"
        search_param = f"%{search_query}%"
        params.extend([search_param, search_param])
    
    query += " ORDER BY p.created_at DESC"
    
    cur.execute(query, tuple(params))
    products = cur.fetchall()
    
    # Get categories
    cur.execute("SELECT DISTINCT category_name FROM categories")
    categories = cur.fetchall()
    
    cur.close()
    
    return render_template('shopping.html', 
                         plants=plants, 
                         products=products,
                         categories=categories)

# Plant Detail Route
@app.route('/plant/<int:plant_id>')
def plant_detail(plant_id):
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT p.*, c.category_name 
        FROM plants p 
        LEFT JOIN categories c ON p.category_id = c.category_id 
        WHERE p.plant_id = %s
    """, (plant_id,))
    plant = cur.fetchone()
    cur.close()
    
    if not plant:
        flash('Plant not found', 'danger')
        return redirect(url_for('shopping'))
    
    return render_template('plant_detail.html', plant=plant)

# Product Detail Route
@app.route('/product/<int:product_id>')
def product_detail(product_id):
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT p.*, c.category_name 
        FROM products p 
        LEFT JOIN categories c ON p.category_id = c.category_id 
        WHERE p.product_id = %s
    """, (product_id,))
    product = cur.fetchone()
    cur.close()
    
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('shopping'))
    
    return render_template('product_detail.html', product=product)

# Add to Cart Route
@app.route('/add-to-cart', methods=['POST'])
@login_required
def add_to_cart():
    item_type = request.form['item_type']
    item_id = request.form['item_id']
    quantity = int(request.form.get('quantity', 1))
    
    user_id = session['user_id']
    
    cur = mysql.connection.cursor()
    
    # Check if item already in cart
    cur.execute("""
        SELECT * FROM cart 
        WHERE user_id = %s AND item_type = %s AND item_id = %s
    """, (user_id, item_type, item_id))
    existing_item = cur.fetchone()
    
    if existing_item:
        # Update quantity
        new_quantity = existing_item['quantity'] + quantity
        cur.execute("""
            UPDATE cart SET quantity = %s 
            WHERE cart_id = %s
        """, (new_quantity, existing_item['cart_id']))
    else:
        # Add new item
        cur.execute("""
            INSERT INTO cart (user_id, item_type, item_id, quantity) 
            VALUES (%s, %s, %s, %s)
        """, (user_id, item_type, item_id, quantity))
    
    mysql.connection.commit()
    cur.close()
    
    flash('Item added to cart!', 'success')
    return redirect(request.referrer or url_for('shopping'))

# View Cart Route
@app.route('/cart')
@login_required
def cart():
    user_id = session['user_id']
    cur = mysql.connection.cursor()
    
    # Get cart items
    cur.execute("""
        SELECT c.*, 
               CASE 
                   WHEN c.item_type = 'plant' THEN p.plant_name
                   WHEN c.item_type = 'product' THEN pr.product_name
               END as item_name,
               CASE 
                   WHEN c.item_type = 'plant' THEN p.price
                   WHEN c.item_type = 'product' THEN pr.price
               END as price,
               CASE 
                   WHEN c.item_type = 'plant' THEN p.discount_percent
                   WHEN c.item_type = 'product' THEN pr.discount_percent
               END as discount_percent,
               CASE 
                   WHEN c.item_type = 'plant' THEN p.image_url
                   WHEN c.item_type = 'product' THEN pr.image_url
               END as image_url
        FROM cart c
        LEFT JOIN plants p ON c.item_type = 'plant' AND c.item_id = p.plant_id
        LEFT JOIN products pr ON c.item_type = 'product' AND c.item_id = pr.product_id
        WHERE c.user_id = %s
    """, (user_id,))
    cart_items = cur.fetchall()
    cur.close()
    
    # Calculate totals
    total = 0
    for item in cart_items:
        item_price = float(item['price'])
        discount = float(item['discount_percent'])
        discounted_price = item_price * (1 - discount / 100)
        item['discounted_price'] = discounted_price
        item['subtotal'] = discounted_price * item['quantity']
        total += item['subtotal']
    
    return render_template('cart.html', cart_items=cart_items, total=total)

# Remove from Cart
@app.route('/remove-from-cart/<int:cart_id>')
@login_required
def remove_from_cart(cart_id):
    user_id = session['user_id']
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM cart WHERE cart_id = %s AND user_id = %s", (cart_id, user_id))
    mysql.connection.commit()
    cur.close()
    
    flash('Item removed from cart', 'info')
    return redirect(url_for('cart'))

# Checkout Route
@app.route('/checkout')
@login_required
def checkout():
    user_id = session['user_id']
    cur = mysql.connection.cursor()
    
    # Get user details
    cur.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
    user = cur.fetchone()
    
    # Get cart items
    cur.execute("""
        SELECT c.*, 
               CASE 
                   WHEN c.item_type = 'plant' THEN p.plant_name
                   WHEN c.item_type = 'product' THEN pr.product_name
               END as item_name,
               CASE 
                   WHEN c.item_type = 'plant' THEN p.price
                   WHEN c.item_type = 'product' THEN pr.price
               END as price,
               CASE 
                   WHEN c.item_type = 'plant' THEN p.discount_percent
                   WHEN c.item_type = 'product' THEN pr.discount_percent
               END as discount_percent
        FROM cart c
        LEFT JOIN plants p ON c.item_type = 'plant' AND c.item_id = p.plant_id
        LEFT JOIN products pr ON c.item_type = 'product' AND c.item_id = pr.product_id
        WHERE c.user_id = %s
    """, (user_id,))
    cart_items = cur.fetchall()
    cur.close()
    
    if not cart_items:
        flash('Your cart is empty', 'warning')
        return redirect(url_for('shopping'))
    
    # Calculate totals
    total = 0
    discount_amount = 0
    for item in cart_items:
        item_price = float(item['price'])
        discount = float(item['discount_percent'])
        discounted_price = item_price * (1 - discount / 100)
        discount_amount += (item_price - discounted_price) * item['quantity']
        total += item_price * item['quantity']
    
    final_amount = total - discount_amount
    
    return render_template('checkout.html', 
                         user=user,
                         cart_items=cart_items,
                         total=total,
                         discount_amount=discount_amount,
                         final_amount=final_amount)

# Process Order Route
@app.route('/process-order', methods=['POST'])
@login_required
def process_order():
    user_id = session['user_id']
    payment_method = request.form['payment_method']
    address = request.form['address']
    
    cur = mysql.connection.cursor()
    
    # Get cart items
    cur.execute("""
        SELECT c.*, 
               CASE 
                   WHEN c.item_type = 'plant' THEN p.price
                   WHEN c.item_type = 'product' THEN pr.price
               END as price,
               CASE 
                   WHEN c.item_type = 'plant' THEN p.discount_percent
                   WHEN c.item_type = 'product' THEN pr.discount_percent
               END as discount_percent
        FROM cart c
        LEFT JOIN plants p ON c.item_type = 'plant' AND c.item_id = p.plant_id
        LEFT JOIN products pr ON c.item_type = 'product' AND c.item_id = pr.product_id
        WHERE c.user_id = %s
    """, (user_id,))
    cart_items = cur.fetchall()
    
    if not cart_items:
        flash('Your cart is empty', 'warning')
        return redirect(url_for('shopping'))
    
    # Calculate totals
    total = 0
    discount_amount = 0
    for item in cart_items:
        item_price = float(item['price'])
        discount = float(item['discount_percent'])
        discounted_price = item_price * (1 - discount / 100)
        discount_amount += (item_price - discounted_price) * item['quantity']
        total += item_price * item['quantity']
    
    final_amount = total - discount_amount
    
    # Create order
    cur.execute("""
        INSERT INTO orders (user_id, total_amount, discount_amount, final_amount, shipping_address) 
        VALUES (%s, %s, %s, %s, %s)
    """, (user_id, total, discount_amount, final_amount, address))
    order_id = cur.lastrowid
    
    # Add order items
    for item in cart_items:
        item_price = float(item['price'])
        discount = float(item['discount_percent'])
        discounted_price = item_price * (1 - discount / 100)
        subtotal = discounted_price * item['quantity']
        
        cur.execute("""
            INSERT INTO order_items (order_id, item_type, item_id, quantity, price, discount_percent, subtotal) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (order_id, item['item_type'], item['item_id'], item['quantity'], 
              item_price, discount, subtotal))
    
    # Create payment record
    cur.execute("""
        INSERT INTO payments (order_id, payment_method, amount, payment_status) 
        VALUES (%s, %s, %s, %s)
    """, (order_id, payment_method, final_amount, 'completed'))
    
    # Clear cart
    cur.execute("DELETE FROM cart WHERE user_id = %s", (user_id,))
    
    # Update order status
    cur.execute("UPDATE orders SET order_status = 'confirmed' WHERE order_id = %s", (order_id,))
    
    mysql.connection.commit()
    cur.close()
    
    flash('Order placed successfully!', 'success')
    return redirect(url_for('order_confirmation', order_id=order_id))

# Order Confirmation Route
@app.route('/order-confirmation/<int:order_id>')
@login_required
def order_confirmation(order_id):
    user_id = session['user_id']
    cur = mysql.connection.cursor()
    
    # Get order details
    cur.execute("""
        SELECT * FROM orders WHERE order_id = %s AND user_id = %s
    """, (order_id, user_id))
    order = cur.fetchone()
    
    if not order:
        flash('Order not found', 'danger')
        return redirect(url_for('index'))
    
    # Get order items
    cur.execute("""
        SELECT oi.*, 
               CASE 
                   WHEN oi.item_type = 'plant' THEN p.plant_name
                   WHEN oi.item_type = 'product' THEN pr.product_name
               END as item_name,
               CASE 
                   WHEN oi.item_type = 'plant' THEN p.image_url
                   WHEN oi.item_type = 'product' THEN pr.image_url
               END as image_url
        FROM order_items oi
        LEFT JOIN plants p ON oi.item_type = 'plant' AND oi.item_id = p.plant_id
        LEFT JOIN products pr ON oi.item_type = 'product' AND oi.item_id = pr.product_id
        WHERE oi.order_id = %s
    """, (order_id,))
    order_items = cur.fetchall()
    
    cur.close()
    
    return render_template('order_confirmation.html', order=order, order_items=order_items)

# Events Route
@app.route('/events')
def events():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM events ORDER BY event_date ASC")
    events_list = cur.fetchall()
    cur.close()
    
    return render_template('events.html', events=events_list)

# Register for Event
@app.route('/register-event/<int:event_id>')
@login_required
def register_event(event_id):
    user_id = session['user_id']
    cur = mysql.connection.cursor()
    
    # Check if already registered
    cur.execute("""
        SELECT * FROM event_registrations 
        WHERE event_id = %s AND user_id = %s
    """, (event_id, user_id))
    existing = cur.fetchone()
    
    if existing:
        flash('You are already registered for this event', 'info')
    else:
        cur.execute("""
            INSERT INTO event_registrations (event_id, user_id) 
            VALUES (%s, %s)
        """, (event_id, user_id))
        mysql.connection.commit()
        flash('Successfully registered for the event!', 'success')
    
    cur.close()
    return redirect(url_for('events'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
