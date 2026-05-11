from flask import Flask, request, jsonify
from transformers import pipeline
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Initialize the summarization pipeline
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy"}), 200

@app.route('/summarize', methods=['POST'])
def summarize():
    """
    Summarize text endpoint
    
    Request JSON:
    {
        "text": "Your text to summarize here...",
        "max_length": 150,  # optional, default 150
        "min_length": 50    # optional, default 50
    }
    
    Response JSON:
    {
        "success": true,
        "original_text": "...",
        "summary": "...",
        "original_length": 500,
        "summary_length": 100
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                "success": False,
                "error": "Missing 'text' field in request"
            }), 400
        
        text = data['text'].strip()
        
        if len(text) < 50:
            return jsonify({
                "success": False,
                "error": "Text must be at least 50 characters long"
            }), 400
        
        max_length = data.get('max_length', 150)
        min_length = data.get('min_length', 50)
        
        # Validate lengths
        if min_length >= max_length:
            return jsonify({
                "success": False,
                "error": "min_length must be less than max_length"
            }), 400
        
        # Generate summary
        summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
        summary_text = summary[0]['summary_text']
        
        return jsonify({
            "success": True,
            "original_text": text,
            "summary": summary_text,
            "original_length": len(text),
            "summary_length": len(summary_text)
        }), 200
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/batch-summarize', methods=['POST'])
def batch_summarize():
    """
    Summarize multiple texts at once
    
    Request JSON:
    {
        "texts": ["text1", "text2", ...],
        "max_length": 150,
        "min_length": 50
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'texts' not in data:
            return jsonify({
                "success": False,
                "error": "Missing 'texts' field in request"
            }), 400
        
        texts = data['texts']
        
        if not isinstance(texts, list):
            return jsonify({
                "success": False,
                "error": "'texts' must be a list"
            }), 400
        
        if len(texts) == 0:
            return jsonify({
                "success": False,
                "error": "texts list cannot be empty"
            }), 400
        
        max_length = data.get('max_length', 150)
        min_length = data.get('min_length', 50)
        
        results = []
        for text in texts:
            text = text.strip()
            if len(text) < 50:
                results.append({
                    "original_text": text,
                    "summary": None,
                    "error": "Text too short (minimum 50 characters)"
                })
                continue
            
            try:
                summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
                results.append({
                    "original_text": text,
                    "summary": summary[0]['summary_text'],
                    "error": None
                })
            except Exception as e:
                results.append({
                    "original_text": text,
                    "summary": None,
                    "error": str(e)
                })
        
        return jsonify({
            "success": True,
            "results": results
        }), 200
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
