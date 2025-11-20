/**
 * Main JavaScript for AI Text Summarizer
 * Handles file upload, drag-and-drop, and UI interactions
 */

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const browseBtn = document.getElementById('browseBtn');
const removeBtn = document.getElementById('removeBtn');
const uploadBtn = document.getElementById('uploadBtn');
const selectedFile = document.getElementById('selectedFile');
const fileName = document.getElementById('fileName');
const errorMessage = document.getElementById('errorMessage');
const loading = document.getElementById('loading');
const resultsSection = document.getElementById('resultsSection');
const originalText = document.getElementById('originalText');
const summaryText = document.getElementById('summaryText');
const copyBtn = document.getElementById('copyBtn');
const copySuccess = document.getElementById('copySuccess');

let selectedFileObj = null;

// Event Listeners
browseBtn.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', handleFileSelect);
uploadBtn.addEventListener('click', handleUpload);
removeBtn.addEventListener('click', removeFile);
copyBtn.addEventListener('click', copySummary);

// Drag and Drop
uploadArea.addEventListener('dragover', handleDragOver);
uploadArea.addEventListener('dragleave', handleDragLeave);
uploadArea.addEventListener('drop', handleDrop);

/**
 * Handle file selection from input
 */
function handleFileSelect(e) {
    const file = e.target.files[0];
    if (file) {
        processFile(file);
    }
}

/**
 * Process selected file
 */
function processFile(file) {
    // Validate file type
    if (!file.name.toLowerCase().endsWith('.txt')) {
        showError('Invalid file type. Please select a .txt file.');
        return;
    }

    // Validate file size (10MB)
    const maxSize = 10 * 1024 * 1024; // 10MB in bytes
    if (file.size > maxSize) {
        showError('File is too large. Maximum size is 10MB.');
        return;
    }

    if (file.size === 0) {
        showError('File is empty. Please select a file with content.');
        return;
    }

    // Store file and update UI
    selectedFileObj = file;
    fileName.textContent = file.name;
    selectedFile.style.display = 'flex';
    uploadBtn.disabled = false;
    hideError();
    hideResults();
}

/**
 * Handle drag over event
 */
function handleDragOver(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.classList.add('drag-over');
}

/**
 * Handle drag leave event
 */
function handleDragLeave(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.classList.remove('drag-over');
}

/**
 * Handle drop event
 */
function handleDrop(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.classList.remove('drag-over');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        processFile(files[0]);
    }
}

/**
 * Remove selected file
 */
function removeFile() {
    selectedFileObj = null;
    fileInput.value = '';
    selectedFile.style.display = 'none';
    uploadBtn.disabled = true;
    hideError();
    hideResults();
}

/**
 * Handle file upload and summarization
 */
async function handleUpload() {
    if (!selectedFileObj) {
        showError('Please select a file first.');
        return;
    }

    // Show loading, hide other sections
    showLoading();
    hideError();
    hideResults();
    uploadBtn.disabled = true;

    // Create FormData
    const formData = new FormData();
    formData.append('file', selectedFileObj);

    try {
        // Send file to server
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'An error occurred');
        }

        if (data.success) {
            // Display results
            displayResults(data.original, data.summary);
        } else {
            throw new Error(data.error || 'Failed to generate summary');
        }

    } catch (error) {
        console.error('Upload error:', error);
        showError(error.message || 'An error occurred while processing your file. Please try again.');
    } finally {
        hideLoading();
        uploadBtn.disabled = false;
    }
}

/**
 * Display results
 */
function displayResults(original, summary) {
    originalText.textContent = original;
    summaryText.textContent = summary;
    resultsSection.style.display = 'block';
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/**
 * Copy summary to clipboard
 */
async function copySummary() {
    const summary = summaryText.textContent;
    
    try {
        await navigator.clipboard.writeText(summary);
        
        // Show success message
        copySuccess.style.display = 'block';
        setTimeout(() => {
            copySuccess.style.display = 'none';
        }, 2000);
    } catch (error) {
        console.error('Copy failed:', error);
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = summary;
        textArea.style.position = 'fixed';
        textArea.style.opacity = '0';
        document.body.appendChild(textArea);
        textArea.select();
        try {
            document.execCommand('copy');
            copySuccess.style.display = 'block';
            setTimeout(() => {
                copySuccess.style.display = 'none';
            }, 2000);
        } catch (err) {
            showError('Failed to copy to clipboard');
        }
        document.body.removeChild(textArea);
    }
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
}

/**
 * Hide error message
 */
function hideError() {
    errorMessage.style.display = 'none';
}

/**
 * Show loading indicator
 */
function showLoading() {
    loading.style.display = 'block';
}

/**
 * Hide loading indicator
 */
function hideLoading() {
    loading.style.display = 'none';
}

/**
 * Hide results section
 */
function hideResults() {
    resultsSection.style.display = 'none';
}
