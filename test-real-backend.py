import urllib.request
import json

# Test the backend health endpoint
try:
    response = urllib.request.urlopen('http://localhost:8000/health')
    data = response.read().decode('utf-8')
    print("Health check:", data)
except Exception as e:
    print(f"Health check failed: {e}")

# Test the process endpoint with text
try:
    test_data = {
        "content": "A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently.",
        "input_type": "combined"
    }
    
    data = json.dumps(test_data).encode('utf-8')
    req = urllib.request.Request(
        'http://localhost:8000/api/process',
        data=data,
        headers={'Content-Type': 'application/json'}
    )
    
    response = urllib.request.urlopen(req)
    data = response.read().decode('utf-8')
    result = json.loads(data)
    
    print("Backend response:")
    print(json.dumps(result, indent=2))
    
except Exception as e:
    print(f"Backend test failed: {e}")
