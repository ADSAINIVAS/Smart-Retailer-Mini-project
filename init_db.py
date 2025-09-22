from app import app, db
from models import Product

def init_database():
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Check if products already exist
        if Product.query.count() == 0:
            # Add sample products
            products = [
                Product(name="Laptop", price=999.99, quantity=5, category="Electronics"),
                Product(name="Smartphone", price=599.99, quantity=10, category="Electronics"),
                Product(name="Coffee Maker", price=89.99, quantity=3, category="Appliances"),
                Product(name="Running Shoes", price=129.99, quantity=8, category="Sports"),
                Product(name="Backpack", price=49.99, quantity=12, category="Accessories"),
                Product(name="Wireless Headphones", price=199.99, quantity=6, category="Electronics")
            ]
            
            for product in products:
                db.session.add(product)
            
            db.session.commit()
            print("Sample products added to database!")
        else:
            print("Database already has products.")

if __name__ == "__main__":
    init_database() 