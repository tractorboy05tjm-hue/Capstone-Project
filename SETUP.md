# Quick Setup Guide

## Prerequisites
- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com/))

## Installation Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Environment File
Create a `.env` file in the project root with the following content:

```env
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=your_secret_key_here
```

**Important**: Replace `your_groq_api_key_here` with your actual Groq API key from [Groq Console](https://console.groq.com/).

### 3. Run the Application
```bash
python app.py
```

### 4. Open in Browser
Navigate to: `http://localhost:5000`

## Usage
1. Click "Choose TXT File" or drag and drop a `.txt` file
2. Click "Upload & Summarize"
3. View the original text and AI-generated summary
4. Use the "Copy" button to copy the summary to clipboard

## Troubleshooting

### "GROQ_API_KEY not found"
- Make sure you've created a `.env` file
- Verify the API key is correct (no extra spaces)
- Restart the application after creating/updating `.env`

### "Invalid file type"
- Only `.txt` files are supported
- Make sure your file has the `.txt` extension

### "File too large"
- Maximum file size is 10MB
- Split large files or reduce content

