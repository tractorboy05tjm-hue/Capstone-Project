"""
AI-Powered Text Summarizer Flask Application
Main application file for handling file uploads and Groq API integration
"""

import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
from dotenv import load_dotenv
from groq import Groq
import logging

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB max file size

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Get Groq API key (client will be initialized when needed)
groq_api_key = os.getenv('GROQ_API_KEY')


def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def read_file_content(filepath):
    """Read text content from file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except UnicodeDecodeError:
        # Try with different encoding
        try:
            with open(filepath, 'r', encoding='latin-1') as f:
                content = f.read()
            return content
        except Exception as e:
            logger.error(f"Error reading file: {e}")
            raise


def summarize_text(text, model="llama-3.1-8b-instant"):
    """
    Summarize text using Groq LLM API
    
    Args:
        text: Text content to summarize
        model: Groq model to use (default: llama-3.1-8b-instant)
    
    Returns:
        str: Summarized text
    """
    if not groq_api_key:
        raise ValueError("Groq API key not configured. Please set GROQ_API_KEY in .env file")
    
    if not text or not text.strip():
        raise ValueError("Text content is empty")
    
    # Initialize Groq client
    try:
        groq_client = Groq(api_key=groq_api_key)
    except Exception as e:
        logger.error(f"Error initializing Groq client: {e}")
        raise ValueError(f"Failed to initialize Groq client: {str(e)}")
    
    # Prepare the prompt for summarization
    prompt = f"""Please provide a clear and concise summary of the following text. 
Focus on the main points and key information. Keep the summary informative but brief.

Text to summarize:
{text}

Summary:"""
    
    try:
        # Call Groq API
        chat_completion = groq_client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that provides clear and concise summaries of text content."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model=model,
            temperature=0.3,
            max_tokens=1000
        )
        
        summary = chat_completion.choices[0].message.content
        return summary.strip()
    
    except Exception as e:
        logger.error(f"Error calling Groq API: {e}")
        raise


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and summarization"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Validate file type
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only .txt files are allowed'}), 400
        
        # Secure filename and save
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        # Save file
        file.save(filepath)
        
        try:
            # Read file content
            content = read_file_content(filepath)
            
            if not content or not content.strip():
                return jsonify({'error': 'File is empty or contains no readable text'}), 400
            
            # Generate summary
            try:
                summary = summarize_text(content)
            except ValueError as e:
                return jsonify({'error': str(e)}), 400
            except Exception as e:
                logger.error(f"Summarization error: {e}")
                return jsonify({'error': f'Error generating summary: {str(e)}'}), 500
            
            # Return results
            return jsonify({
                'success': True,
                'original': content,
                'summary': summary,
                'filename': filename
            })
        
        finally:
            # Clean up: delete uploaded file
            try:
                if os.path.exists(filepath):
                    os.remove(filepath)
            except Exception as e:
                logger.warning(f"Could not delete file {filepath}: {e}")
    
    except RequestEntityTooLarge:
        return jsonify({'error': 'File too large. Maximum size is 10MB'}), 413
    
    except Exception as e:
        logger.error(f"Upload error: {e}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file size too large error"""
    return jsonify({'error': 'File too large. Maximum size is 10MB'}), 413


@app.errorhandler(500)
def internal_error(error):
    """Handle internal server errors"""
    logger.error(f"Internal error: {error}")
    return jsonify({'error': 'An internal error occurred'}), 500


if __name__ == '__main__':
    # Check if Groq API key is configured
    if not groq_api_key:
        logger.warning("⚠️  WARNING: GROQ_API_KEY not found!")
        logger.warning("Please create a .env file with your Groq API key")
        logger.warning("See .env.example for reference")
    
    # Run application
    app.run(debug=True, host='0.0.0.0', port=5000)
