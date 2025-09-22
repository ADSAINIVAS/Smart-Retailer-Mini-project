from app import app
from models import Product

def debug_web_interface():
    with app.app_context():
        # Test the dashboard route directly
        from flask import render_template
        
        try:
            products = Product.query.all()
            print(f"Products found in database: {len(products)}")
            
            # Simulate what the dashboard route does
            products_for_template = Product.query.all()
            print(f"Products for template: {len(products_for_template)}")
            
            for product in products_for_template:
                print(f"- {product.name}: ${product.price}, Qty: {product.quantity}")
                
            # Check if template rendering works
            try:
                rendered = render_template('dashboard.html', products=products_for_template)
                print("✅ Template rendering successful")
                if "No products available" in rendered:
                    print("❌ Template shows 'No products available'")
                else:
                    print("✅ Template should show products")
            except Exception as e:
                print(f"❌ Template rendering error: {e}")
                
        except Exception as e:
            print(f"❌ Database query error: {e}")

if __name__ == "__main__":
    debug_web_interface() 