import requests
import time

def test_web_access():
    print("Testing web application access...")
    
    try:
        # Test the home page
        response = requests.get('http://localhost:5000', timeout=5)
        print(f"✅ Home page accessible: {response.status_code}")
        
        # Test the inventory page directly
        response = requests.get('http://localhost:5000/inventory', timeout=5)
        print(f"✅ Inventory page accessible: {response.status_code}")
        
        # Check if the response contains products
        if "No products in inventory" in response.text:
            print("❌ Inventory page shows 'No products in inventory'")
        elif "product-card" in response.text:
            print("✅ Inventory page contains product cards")
        else:
            print("⚠️ Inventory page response unclear")
            
        print("\n🌐 Application is running at: http://localhost:5000")
        print("📋 Try accessing the inventory page directly:")
        print("1. Go to http://localhost:5000/inventory")
        print("2. Or login at http://localhost:5000 and click Inventory")
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to application. Make sure it's running on port 5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_web_access() 