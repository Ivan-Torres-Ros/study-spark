import urllib.request
import json

# Test the backend health endpoint
try:
    response = urllib.request.urlopen('http://localhost:8000/health')
    data = response.read().decode('utf-8')
    print("Health check:", data)
except Exception as e:
    print(f"Health check failed: {e}")

# Test the process-pdf endpoint with a simple request
try:
    # Create a simple test PDF content
    test_content = b"A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently."
    
    # Create multipart form data
    boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
    body = f'--{boundary}\r\n'
    body += f'Content-Disposition: form-data; name="file"; filename="test.pdf"\r\n'
    body += f'Content-Type: application/pdf\r\n\r\n'
    body = body.encode('utf-8') + test_content + f'\r\n--{boundary}--\r\n'.encode('utf-8')
    
    req = urllib.request.Request(
        'http://localhost:8000/api/process-pdf',
        data=body,
        headers={'Content-Type': f'multipart/form-data; boundary={boundary}'}
    )
    
    response = urllib.request.urlopen(req)
    data = response.read().decode('utf-8')
    result = json.loads(data)
    
    print("Backend response:")
    print(json.dumps(result, indent=2))
    
except Exception as e:
    print(f"Backend test failed: {e}")
