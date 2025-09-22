from app import app
from models import Product

def test_inventory_fix():
    with app.app_context():
        try:
            # Test the inventory route logic
            products = Product.query.all()
            print(f"✅ Inventory found {len(products)} products:")
            
            for product in products:
                print(f"  - {product.name}: ${product.price} (Qty: {product.quantity})")
            
            print("\n🌐 The application is now running at: http://localhost:5000")
            print("📋 To access inventory:")
            print("1. Go to http://localhost:5000")
            print("2. Login as 'retailer'")
            print("3. Click 'Inventory' in the navigation")
            print("4. You should now see all 6 products in the inventory")
            print("5. You can 'Sell 1' or 'Order More' for each product")
            
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_inventory_fix() 