from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "smart-retail"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smartretail.db'

# Import models first
from models import db, Product, PurchaseOrder

# Initialize db with app
db.init_app(app)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    user = request.form['username']
    role = request.form['role']
    if role == "retailer":
        return redirect(url_for('dashboard'))
    else:
        return redirect(url_for('distributor_panel'))

@app.route('/dashboard')
def dashboard():
    products = Product.query.all()
    return render_template('dashboard.html', products=products)

@app.route('/inventory')
def inventory():
    products = Product.query.all()
    print(f"DEBUG: Inventory route found {len(products)} products")
    for product in products:
        print(f"DEBUG: Product - {product.name}: ${product.price}, Qty: {product.quantity}")
    return render_template('inventory.html', products=products)

@app.route('/sell/<int:id>')
def sell(id):
    product = Product.query.get(id)
    if product.quantity > 0:
        product.quantity -= 1
        db.session.commit()
    return redirect(url_for('inventory'))

@app.route('/distributor')
def distributor_panel():
    orders = PurchaseOrder.query.all()
    return render_template('distributor.html', orders=orders)

@app.route('/order/<int:product_id>')
def order_product(product_id):
    order = PurchaseOrder(product_id=product_id, status='Pending')
    db.session.add(order)
    db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/approve/<int:order_id>')
def approve_order(order_id):
    order = PurchaseOrder.query.get(order_id)
    product = Product.query.get(order.product_id)
    product.quantity += 10  # Refill 10 units
    order.status = "Approved"
    db.session.commit()
    return redirect(url_for('distributor_panel'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
