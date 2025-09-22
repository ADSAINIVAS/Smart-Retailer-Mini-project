from app import app
from models import Product

def test_inventory():
    with app.app_context():
        try:
            # Test the inventory route logic
            products = Product.query.all()
            print(f"✅ Inventory found {len(products)} products:")
            
            for product in products:
                print(f"  - {product.name}: ${product.price} (Qty: {product.quantity})")
            
            # Test template rendering
            from flask import render_template
            try:
                rendered = render_template('inventory.html', products=products)
                if "No products in inventory" in rendered:
                    print("❌ Template shows 'No products in inventory'")
                else:
                    print("✅ Template should show products")
                    
                # Check if products are being passed correctly
                if "product.name" in rendered:
                    print("✅ Template contains product data")
                else:
                    print("❌ Template doesn't contain product data")
                    
            except Exception as e:
                print(f"❌ Template rendering error: {e}")
                
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_inventory() 