import requests
import json

BASE_URL = "http://localhost:5000"

def test_health():
    """Test the health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_single_summarize():
    """Test single text summarization"""
    print("Testing /summarize endpoint...")
    
    sample_text = """
    Artificial intelligence (AI) is transforming industries across the globe. From healthcare 
    to finance, AI-powered solutions are improving efficiency and decision-making. Machine learning 
    algorithms analyze vast amounts of data to identify patterns and make predictions. Natural language 
    processing enables computers to understand and generate human language. Computer vision allows 
    machines to interpret visual information. As AI technology continues to evolve, organizations 
    are investing heavily in AI research and development. However, concerns about privacy, security, 
    and ethics remain important considerations for responsible AI deployment.
    """
    
    payload = {
        "text": sample_text,
        "max_length": 100,
        "min_length": 30
    }
    
    response = requests.post(f"{BASE_URL}/summarize", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_batch_summarize():
    """Test batch text summarization"""
    print("Testing /batch-summarize endpoint...")
    
    texts = [
        "Python is a high-level programming language known for its simplicity and readability. It is widely used in web development, data science, and artificial intelligence. Python's extensive libraries and frameworks make it a popular choice for developers.",
        "Machine learning is a subset of artificial intelligence that enables computers to learn from data without being explicitly programmed. Supervised learning, unsupervised learning, and reinforcement learning are the main types of machine learning approaches."
    ]
    
    payload = {
        "texts": texts,
        "max_length": 80,
        "min_length": 30
    }
    
    response = requests.post(f"{BASE_URL}/batch-summarize", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_error_handling():
    """Test error handling"""
    print("Testing error handling...")
    
    # Test with missing text field
    print("1. Missing 'text' field:")
    response = requests.post(f"{BASE_URL}/summarize", json={})
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test with too short text
    print("2. Text too short:")
    response = requests.post(f"{BASE_URL}/summarize", json={"text": "Short"})
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("Text Summarizer API - Test Suite")
    print("=" * 60 + "\n")
    
    try:
        test_health()
        test_single_summarize()
        test_batch_summarize()
        test_error_handling()
        print("=" * 60)
        print("All tests completed!")
        print("=" * 60)
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to the API.")
        print("Make sure the Flask app is running on http://localhost:5000")
