import requests
import json

# Test the backend directly
try:
    # Test health endpoint
    response = requests.get('http://localhost:8000/health')
    print("Health check:", response.json())
    
    # Test process endpoint
    data = {
        "content": "A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently.",
        "input_type": "combined"
    }
    
    response = requests.post('http://localhost:8000/api/process', json=data)
    result = response.json()
    
    print("\nBackend response:")
    print("Success:", result.get('success'))
    print("Summary topics:", len(result.get('data', {}).get('summary', {}).get('topics', [])))
    
    if result.get('data', {}).get('summary', {}).get('topics'):
        for i, topic in enumerate(result['data']['summary']['topics']):
            print(f"Topic {i+1}: {topic.get('title', 'No title')}")
            print(f"Summary: {topic.get('summary', 'No summary')[:100]}...")
    
except Exception as e:
    print(f"Error: {e}")
