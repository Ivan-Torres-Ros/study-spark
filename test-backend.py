import requests
import json

# Test the backend directly
url = "http://localhost:8000/api/process-pdf"

# Create a simple test file
test_content = b"A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently."

# Test the endpoint
files = {'file': ('test.pdf', test_content, 'application/pdf')}

try:
    response = requests.post(url, files=files)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
