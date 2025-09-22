from flask import Flask, render_template, redirect, url_for, request, flash, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "smart-retail"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smartretail.db'

# Import models first
from models import db, Product, PurchaseOrder, User

# Initialize db with app
db.init_app(app)

# Helper function to check if user is logged in
def login_required(role=None):
    def decorator(f):
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Please log in to access this page.', 'error')
                return redirect(url_for('login_page'))
            user = User.query.get(session['user_id'])
            if role and user.role != role:
                flash(f'Access denied. {role.title()} role required.', 'error')
                return redirect(url_for('dashboard'))
            return f(*args, **kwargs)
        decorated_function.__name__ = f.__name__
        return decorated_function
    return decorator

@app.route('/')
def homepage():
    return render_template('homepage.html')

@app.route('/login')
def login_page():
    return render_template('login_page.html')

@app.route('/auth/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    user = User.query.filter_by(username=username).first()
    
    if user and user.check_password(password):
        session['user_id'] = user.id
        session['username'] = user.username
        session['role'] = user.role
        flash(f'Welcome back, {user.username}!', 'success')
        if user.role == "retailer":
            return redirect(url_for('dashboard'))
        else:
            return redirect(url_for('distributor_panel'))
    else:
        flash('Invalid username or password.', 'error')
        return redirect(url_for('login_page'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        role = request.form['role']
        
        # Validation
        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return redirect(url_for('register'))
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'error')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists.', 'error')
            return redirect(url_for('register'))
        
        # Create new user
        user = User(username=username, email=email, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Account created successfully! Please log in.', 'success')
        return redirect(url_for('login_page'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('homepage'))

@app.route('/dashboard')
@login_required(role='retailer')
def dashboard():
    products = Product.query.all()
    return render_template('dashboard.html', products=products)

@app.route('/inventory')
@login_required(role='retailer')
def inventory():
    products = Product.query.all()
    print(f"DEBUG: Inventory route found {len(products)} products")
    for product in products:
        print(f"DEBUG: Product - {product.name}: ${product.price}, Qty: {product.quantity}")
    return render_template('inventory.html', products=products)

@app.route('/sell/<int:id>')
@login_required(role='retailer')
def sell(id):
    product = Product.query.get(id)
    if product.quantity > 0:
        product.quantity -= 1
        db.session.commit()
        flash(f'Sold 1 {product.name}. Remaining: {product.quantity}', 'success')
    else:
        flash(f'{product.name} is out of stock!', 'error')
    return redirect(url_for('inventory'))

@app.route('/distributor')
@login_required(role='distributor')
def distributor_panel():
    orders = PurchaseOrder.query.all()
    return render_template('distributor.html', orders=orders)

@app.route('/order/<int:product_id>')
@login_required(role='retailer')
def order_product(product_id):
    order = PurchaseOrder(product_id=product_id, status='Pending')
    db.session.add(order)
    db.session.commit()
    flash('Order placed successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/approve/<int:order_id>')
@login_required(role='distributor')
def approve_order(order_id):
    order = PurchaseOrder.query.get(order_id)
    product = Product.query.get(order.product_id)
    product.quantity += 10 # Refill 10 units
    order.status = "Approved"
    db.session.commit()
    flash(f'Order approved! Added 10 {product.name} to inventory.', 'success')
    return redirect(url_for('distributor_panel'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
