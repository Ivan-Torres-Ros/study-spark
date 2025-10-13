import requests
import json

# Test the backend directly
try:
    # Test health endpoint
    response = requests.get('http://localhost:8000/health')
    print("Health check:", response.json())
    
    # Test process endpoint with data structure content
    data = {
        "content": "A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently. The choice of data structure affects the performance of algorithms.",
        "input_type": "combined"
    }
    
    response = requests.post('http://localhost:8000/api/process', json=data)
    result = response.json()
    
    print("\nFull response:")
    print(json.dumps(result, indent=2))
    
    print("\nBackend response:")
    print("Success:", result.get('success'))
    print("Data keys:", result.get('data', {}).keys() if result.get('data') else "No data")
    
    if result.get('data', {}).get('summary', {}).get('topics'):
        print("Summary topics:", len(result['data']['summary']['topics']))
        for i, topic in enumerate(result['data']['summary']['topics']):
            print(f"Topic {i+1}: {topic.get('title', 'No title')}")
            print(f"Summary: {topic.get('summary', 'No summary')[:100]}...")
    else:
        print("No summary topics found")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
