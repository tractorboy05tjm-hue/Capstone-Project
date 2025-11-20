# AI-Powered Text Summarizer Web Application

A Flask-based web application that allows users to upload text files and receive AI-generated summaries using the Groq LLM API.

## 🚀 Features

- **File Upload**: Simple drag-and-drop or click-to-browse file upload interface
- **AI Summarization**: Powered by Groq's LLM API for high-quality text summarization
- **Clean UI**: Modern, responsive design that works on all devices
- **Real-time Feedback**: Loading indicators and clear error messages
- **Copy to Clipboard**: Easy copy functionality for generated summaries

## 📋 Prerequisites

- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com/))
- pip (Python package manager)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd Capstone-Project
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=your_secret_key_here
```

**Important**: 
- Replace `your_groq_api_key_here` with your actual Groq API key
- Replace `your_secret_key_here` with a strong random secret key (for production)
- Never commit the `.env` file to version control (it's already in `.gitignore`)

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## 📁 Project Structure

```
Capstone-Project/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (create this)
├── .gitignore           # Git ignore rules
│
├── templates/           # HTML templates
│   ├── index.html      # Main upload page
│   └── result.html     # Results display page
│
├── static/             # Static files
│   ├── css/
│   │   └── style.css   # Stylesheet
│   └── js/
│       └── main.js     # JavaScript functionality
│
├── uploads/            # Uploaded files (auto-created, gitignored)
│
├── WIREFRAME.md        # Interface design document
├── PRD.md              # Product Requirements Document
└── README.md           # This file
```

## 🎯 Usage

1. **Start the Application**: Run `python app.py`
2. **Open Browser**: Navigate to `http://localhost:5000`
3. **Upload File**: Click "Choose TXT File" and select a `.txt` file
4. **Generate Summary**: Click "Upload & Summarize"
5. **View Results**: See original text and AI-generated summary
6. **Copy Summary**: Use the "Copy Summary" button to copy to clipboard

## 🔧 Configuration

### File Size Limit
Default maximum file size is 10MB. To change this, modify `MAX_FILE_SIZE` in `app.py`:

```python
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB in bytes
```

### Groq Model
Default model is `llama-3.1-8b-instant`. To use a different model, modify the `summarize_text()` function in `app.py`. Other available models include `llama-3.3-70b-versatile`, `mixtral-8x7b-32768`, and `gemma2-9b-it`.

### Port Configuration
Default port is 5000. To change this, modify the last line in `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 🐛 Troubleshooting

### Issue: "Groq API key not configured"
**Solution**: Make sure you've created a `.env` file with your `GROQ_API_KEY`

### Issue: "Invalid file type"
**Solution**: Only `.txt` files are supported. Make sure your file has the `.txt` extension

### Issue: "File too large"
**Solution**: Reduce file size or increase `MAX_FILE_SIZE` in `app.py`

### Issue: API errors
**Solution**: 
- Verify your Groq API key is valid
- Check your internet connection
- Ensure you haven't exceeded API rate limits

## 📚 Documentation

- **WIREFRAME.md**: Visual design and layout specifications
- **PRD.md**: Complete Product Requirements Document with technical details

## 🔒 Security Notes

- Never commit `.env` file to version control
- Use strong `SECRET_KEY` in production
- Validate and sanitize all file uploads (already implemented)
- Consider adding rate limiting for production use

## 🚢 Deployment

For production deployment:

1. Set `debug=False` in `app.py`
2. Use a production WSGI server (e.g., Gunicorn)
3. Configure proper environment variables
4. Set up HTTPS
5. Use a reverse proxy (e.g., Nginx)

Example with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📝 License

This project is part of a capstone course assignment.

## 🤝 Contributing

This is a capstone project. For questions or issues, please contact the development team.

## 📞 Support

For issues related to:
- **Groq API**: Visit [Groq Documentation](https://console.groq.com/docs)
- **Flask**: Visit [Flask Documentation](https://flask.palletsprojects.com/)

---

**Built with ❤️ using Flask and Groq LLM API**
