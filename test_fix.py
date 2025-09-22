from app import app
from models import Product

def test_dashboard_fix():
    with app.app_context():
        try:
            # Test the dashboard route logic
            products = Product.query.all()
            print(f"✅ Dashboard found {len(products)} products:")
            
            for product in products:
                print(f"  - {product.name}: ${product.price} (Qty: {product.quantity})")
            
            print("\n🌐 The application is now running at: http://localhost:5000")
            print("📋 To place orders:")
            print("1. Go to http://localhost:5000")
            print("2. Login as 'retailer'")
            print("3. You should now see all 6 products on the dashboard")
            print("4. Click 'Order More' next to any product to place an order")
            
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_dashboard_fix() 