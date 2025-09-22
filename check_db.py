from app import app, db
from models import Product, PurchaseOrder

def check_database():
    with app.app_context():
        # Check if tables exist
        try:
            products = Product.query.all()
            print(f"Found {len(products)} products in database:")
            for product in products:
                print(f"- {product.name}: ${product.price}, Quantity: {product.quantity}, Category: {product.category}")
            
            orders = PurchaseOrder.query.all()
            print(f"\nFound {len(orders)} orders in database:")
            for order in orders:
                print(f"- Order {order.id}: Product ID {order.product_id}, Status: {order.status}")
                
        except Exception as e:
            print(f"Error accessing database: {e}")
            print("Creating tables...")
            db.create_all()
            print("Tables created successfully!")

if __name__ == "__main__":
    check_database() 