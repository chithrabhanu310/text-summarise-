# Text Summarizer API

A simple and efficient text summarization API built with Flask that uses state-of-the-art transformer models from Hugging Face.

## Features

- **Single Text Summarization**: Summarize individual texts via `/summarize` endpoint
- **Batch Summarization**: Summarize multiple texts at once via `/batch-summarize` endpoint
- **Configurable Output**: Control summary length with `min_length` and `max_length` parameters
- **CORS Enabled**: Ready for web frontend integration
- **Error Handling**: Comprehensive error messages and validation
- **Health Check**: Built-in `/health` endpoint for monitoring

## Installation

1. **Clone or navigate to the project directory:**
```bash
cd text-summarizer
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On macOS/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Server

```bash
python app.py
```

The API will be available at `http://localhost:5000`

### API Endpoints

#### 1. Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy"
}
```

#### 2. Summarize Single Text
```http
POST /summarize
Content-Type: application/json

{
  "text": "Your long text here...",
  "max_length": 150,
  "min_length": 50
}
```

**Response:**
```json
{
  "success": true,
  "original_text": "...",
  "summary": "...",
  "original_length": 500,
  "summary_length": 100
}
```

**Parameters:**
- `text` (required): The text to summarize (minimum 50 characters)
- `max_length` (optional): Maximum length of summary in words (default: 150)
- `min_length` (optional): Minimum length of summary in words (default: 50)

#### 3. Batch Summarize
```http
POST /batch-summarize
Content-Type: application/json

{
  "texts": ["text1", "text2", "text3"],
  "max_length": 150,
  "min_length": 50
}
```

**Response:**
```json
{
  "success": true,
  "results": [
    {
      "original_text": "...",
      "summary": "...",
      "error": null
    },
    ...
  ]
}
```

## Example Usage with cURL

### Single Text Summarization:
```bash
curl -X POST http://localhost:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to the natural intelligence displayed by humans or animals. Leading AI researchers define the field as the study of intelligent agents: any system that perceives its environment and takes actions that maximize its chance of achieving its goals.",
    "max_length": 100,
    "min_length": 30
  }'
```

### Batch Summarization:
```bash
curl -X POST http://localhost:5000/batch-summarize \
  -H "Content-Type: application/json" \
  -d '{
    "texts": [
      "Your first text...",
      "Your second text..."
    ],
    "max_length": 100,
    "min_length": 30
  }'
```

## Model Details

This API uses the **facebook/bart-large-cnn** model, which is:
- Pre-trained on news and other large text corpora
- Optimized for abstractive summarization
- Supports up to 1024 tokens of input text
- Generates high-quality, human-readable summaries

## Performance Notes

- **First Request**: May take 10-30 seconds (model loading)
- **Subsequent Requests**: Typically 2-5 seconds depending on text length
- **GPU**: Highly recommended for production use (uses CPU by default)

## Error Handling

Common errors and solutions:

| Error | Solution |
|-------|----------|
| `Missing 'text' field` | Ensure request JSON includes "text" key |
| `Text must be at least 50 characters` | Provide longer text input |
| `min_length must be less than max_length` | Adjust length parameters |

## Project Structure

```
text-summarizer/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Future Enhancements

- [ ] Add support for different summarization models
- [ ] Implement caching for frequent texts
- [ ] Add authentication/rate limiting
- [ ] Support for PDF/document extraction
- [ ] Web UI dashboard
- [ ] Docker containerization

## License

MIT License

## Support

For issues or questions, please check the documentation above or modify the code as needed.
