from app import app
from models import Product

def debug_inventory_route():
    with app.app_context():
        try:
            # Simulate the inventory route exactly
            products = Product.query.all()
            print(f"Products found: {len(products)}")
            
            # Check if products list is empty or None
            if products is None:
                print("❌ Products is None")
            elif len(products) == 0:
                print("❌ Products list is empty")
            else:
                print("✅ Products list has items")
                for product in products:
                    print(f"  - {product.name}")
            
            # Test the template condition
            if products:
                print("✅ Template condition 'if products' should be True")
            else:
                print("❌ Template condition 'if products' is False")
                
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    debug_inventory_route() 