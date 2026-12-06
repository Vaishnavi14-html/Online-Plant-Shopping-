# Verdora - Online Plant Shopping and Nature Awareness System

![Verdora Logo](https://img.shields.io/badge/Verdora-Plant%20Shopping-2d6a4f?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=flat-square)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=flat-square)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square)

## 📋 Table of Contents
- [About](#about)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [API Integration](#api-integration)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

## 🌿 About

Verdora is a comprehensive online plant shopping platform with a focus on environmental awareness and sustainability. The system provides a beautiful, minimal, and aesthetic web interface with a soothing green-teal palette, smooth transitions, and nature-inspired design elements.

**Design Inspiration:** Ugaoo, PlantsGuru, PlantsOrbit, NurseryLive

## ✨ Features

### 🔐 User Management
- **Secure Registration & Login** - Password hashing with Werkzeug
- **User Profile Management** - Update address, phone, and personal details
- **Session Management** - Secure session handling with Flask

### 🛒 Shopping Experience
- **Plant Categories:**
  - Rare Plants
  - Ayurvedic Plants
  - Decorative Plants
  - Edible Plants
  - Stock Plants

- **Product Categories:**
  - Fertilizers
  - Seeds
  - Organic Fruits & Vegetables
  - Pots & Planters
  - Garden Décor

- **Advanced Features:**
  - Search and Filter functionality
  - Category-based filtering
  - Product detail pages with complete information
  - Shopping cart management
  - Bestseller carousel
  - Special offers and discounts

### 💳 Payment Integration
- **Multiple Payment Options:**
  - Razorpay (Credit/Debit Card, UPI, Net Banking)
  - PayPal
  - Card Payment
  - UPI Payment
  - Cash on Delivery

### 📅 Events & Awareness
- **Event Types:**
  - Plantation Drives
  - Donation Programs
  - Environmental Workshops
  - Plant Learning Sessions
  - Lab-Grown Plant Showcases

- **Event Registration** - Users can register for events
- **Animated Event Cards** - Beautiful presentation of events

### 📱 Responsive Design
- Fully responsive across all devices
- Mobile-first approach
- Smooth animations and transitions
- Nature-inspired UI elements

## 🛠 Tech Stack

### Backend
- **Python 3.8+**
- **Flask 3.0** - Web framework
- **Flask-MySQLdb 2.0** - MySQL database connector
- **Werkzeug** - Password hashing and security

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with custom green-teal theme
- **JavaScript (ES6+)** - Interactivity
- **Bootstrap 5.3** - Responsive framework
- **Font Awesome 6.5** - Icons
- **Google Fonts (Poppins)** - Typography

### Database
- **MySQL 8.0** - Primary database
- **MySQL Server** - Database server

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- MySQL 8.0 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd verdora
```

### Step 2: Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

Required packages:
- Flask==3.0.0
- Flask-MySQLdb==2.0.0
- mysqlclient==2.2.0
- Werkzeug==3.0.1

## 🗄 Database Setup

### Step 1: Install MySQL
Make sure MySQL is installed and running on your system.

### Step 2: Create Database
```bash
mysql -u root -p
```

### Step 3: Run Database Schema
```sql
source /path/to/verdora/backend/database_schema.sql
```

Or execute the SQL file manually:
```bash
mysql -u root -p < backend/database_schema.sql
```

### Step 4: Configure Database Connection
Edit `backend/app.py` and update MySQL configuration:

```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'your_password'  # Change this
app.config['MYSQL_DB'] = 'verdora_db'
```

### Database Schema Includes:
- **users** - User accounts and profiles
- **categories** - Plant and product categories
- **plants** - Plant inventory with detailed information
- **products** - Garden products (seeds, fertilizers, etc.)
- **cart** - Shopping cart items
- **orders** - Order records
- **order_items** - Order details
- **payments** - Payment transactions
- **events** - Environmental events
- **event_registrations** - Event participant records
- **contact_messages** - Contact form submissions

## 🚀 Running the Application

### Development Mode

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Run Flask application:**
```bash
python app.py
```

Or with Flask CLI:
```bash
export FLASK_APP=app.py
export FLASK_ENV=development
flask run
```

3. **Access the application:**
```
http://localhost:5000
```

### Production Mode

For production deployment, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📁 Project Structure

```
verdora/
│
├── backend/
│   ├── app.py                    # Main Flask application
│   ├── database_schema.sql       # MySQL database schema
│   └── requirements.txt          # Python dependencies
│
├── frontend/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # Custom CSS with green-teal theme
│   │   ├── js/
│   │   │   └── main.js          # JavaScript functionality
│   │   └── images/              # Image assets
│   │
│   └── templates/
│       ├── base.html            # Base template with header/footer
│       ├── index.html           # Homepage
│       ├── login.html           # Login page
│       ├── register.html        # Registration page
│       ├── shopping.html        # Shopping page
│       ├── plant_detail.html   # Plant detail page
│       ├── product_detail.html # Product detail page
│       ├── cart.html           # Shopping cart
│       ├── checkout.html       # Checkout page
│       ├── order_confirmation.html  # Order confirmation
│       ├── events.html         # Events page
│       ├── about.html          # About Us page
│       └── contact.html        # Contact page
│
└── README.md                    # This file
```

## 🔌 API Integration

### Payment Gateway APIs

#### 1. Razorpay Integration
```javascript
// Add Razorpay checkout script
<script src="https://checkout.razorpay.com/v1/checkout.js"></script>

// Initialize Razorpay
var options = {
    key: "YOUR_RAZORPAY_KEY",
    amount: finalAmount * 100, // Amount in paise
    currency: "INR",
    name: "Verdora",
    description: "Plant Shopping",
    handler: function (response) {
        // Handle successful payment
    }
};
```

#### 2. PayPal Integration
```javascript
// Add PayPal SDK
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID"></script>

// Render PayPal buttons
paypal.Buttons({
    createOrder: function(data, actions) {
        return actions.order.create({
            purchase_units: [{
                amount: { value: finalAmount }
            }]
        });
    },
    onApprove: function(data, actions) {
        // Handle successful payment
    }
}).render('#paypal-button-container');
```

### Additional API Opportunities

1. **Plant Information API**
   - Integrate Trefle API for plant data
   - Add plant care tips and growing guides

2. **Location Services**
   - Google Maps API for store locations
   - Delivery tracking integration

3. **Weather API**
   - OpenWeather API for plant care recommendations
   - Local weather-based gardening tips

## 🎨 Design Features

### Color Palette
- **Primary Green:** `#2d6a4f`
- **Primary Teal:** `#1b9988`
- **Light Green:** `#52b788`
- **Dark Green:** `#1b4332`
- **Accent Teal:** `#40916c`
- **Light Teal:** `#95d5b2`
- **Cream Background:** `#f1faee`

### Animations
- Smooth page transitions
- Hover effects on cards and buttons
- Animated icons and badges
- Carousel auto-play
- Scroll-triggered animations
- Floating elements

### Responsive Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

## 📊 Database Details

### Sample Data Included
- 5 Sample plants across different categories
- 5 Sample products (fertilizers, seeds, pots, etc.)
- 5 Upcoming events
- 10 Product/plant categories

### Key Features
- Foreign key relationships
- Indexed columns for performance
- Timestamp tracking
- Enum types for status fields

## 🔒 Security Features

1. **Password Security**
   - Werkzeug password hashing
   - Secure password storage

2. **Session Management**
   - Flask session handling
   - CSRF protection (can be added with Flask-WTF)

3. **SQL Injection Prevention**
   - Parameterized queries
   - MySQLdb escaping

4. **Input Validation**
   - Frontend validation
   - Backend validation
   - HTML sanitization

## 🧪 Testing

### Manual Testing Checklist
- [ ] User registration and login
- [ ] Browse products and plants
- [ ] Add items to cart
- [ ] Proceed to checkout
- [ ] Complete payment process
- [ ] View order confirmation
- [ ] Register for events
- [ ] Submit contact form
- [ ] Test on mobile devices
- [ ] Test all animations

## 🚀 Deployment

### Recommended Hosting Options

1. **Backend Deployment:**
   - Heroku
   - AWS EC2
   - DigitalOcean
   - Google Cloud Platform

2. **Database Hosting:**
   - AWS RDS
   - DigitalOcean Managed Databases
   - ClearDB (for Heroku)

3. **Static Files:**
   - AWS S3
   - Cloudflare CDN

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Future Enhancements

- [ ] Admin dashboard for inventory management
- [ ] User reviews and ratings
- [ ] Wishlist functionality
- [ ] Email notifications
- [ ] SMS alerts for order updates
- [ ] Blog section for plant care tips
- [ ] Mobile app (React Native)
- [ ] AI-powered plant recommendations
- [ ] Augmented Reality (AR) plant preview
- [ ] Subscription boxes
- [ ] Loyalty program

## 📧 Contact

For questions or support:
- Email: info@verdora.com
- Phone: +91 1234567890
- Website: www.verdora.com

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Design inspiration: Ugaoo, PlantsGuru, PlantsOrbit, NurseryLive
- Icons: Font Awesome
- Fonts: Google Fonts (Poppins)
- Framework: Bootstrap 5
- Community: Flask and Python developers

---

**Made with 💚 by Verdora Team** | *Growing Green, Living Clean*
