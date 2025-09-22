import requests
import time

def test_web_interface():
    print("Testing web interface...")
    
    # Wait a moment for Flask to start
    time.sleep(2)
    
    try:
        # Test the home page
        response = requests.get('http://localhost:5000')
        print(f"Home page status: {response.status_code}")
        
        # Test the dashboard (should redirect to login)
        response = requests.get('http://localhost:5000/dashboard')
        print(f"Dashboard status: {response.status_code}")
        
        print("\n✅ Application is running!")
        print("🌐 Access the application at: http://localhost:5000")
        print("\n📋 To place orders:")
        print("1. Go to http://localhost:5000")
        print("2. Login as 'retailer'")
        print("3. Click 'Order More' next to any product")
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to application. Make sure it's running on port 5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_web_interface() 