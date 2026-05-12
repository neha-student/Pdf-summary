document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const fileNameDisplay = document.getElementById('file-name');
    const uploadText = document.getElementById('upload-text');
    
    const loadingState = document.getElementById('loading-state');
    const resultContainer = document.getElementById('result-container');
    const errorMessage = document.getElementById('error-message');
    
    const summaryText = document.getElementById('summary-text');
    const previewText = document.getElementById('preview-text');
    const resetBtn = document.getElementById('reset-btn');

    // Drag and drop logic
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => {
            dropZone.classList.add('drag-over');
        }, false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => {
            dropZone.classList.remove('drag-over');
        }, false);
    });

    dropZone.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }, false);

    // Click to upload logic
    dropZone.addEventListener('click', (e) => {
        // Prevent click if they clicked the browse button specifically (handled by inline onclick)
        if (e.target.className !== 'browse-btn') {
            fileInput.click();
        }
    });

    fileInput.addEventListener('change', function() {
        handleFiles(this.files);
    });

    function handleFiles(files) {
        if (files.length === 0) return;
        
        const file = files[0];
        
        if (file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
            showError("Please upload a valid PDF file.");
            return;
        }

        fileNameDisplay.textContent = file.name;
        uploadText.textContent = "Uploading...";
        
        // Hide previous errors
        errorMessage.classList.add('hidden');
        
        uploadAndSummarize(file);
    }

    function uploadAndSummarize(file) {
        // UI State transition
        dropZone.classList.add('hidden');
        loadingState.classList.remove('hidden');
        
        const formData = new FormData();
        formData.append('pdf', file);

        fetch('/summarize', {
            method: 'POST',
            body: formData
        })
        .then(response => {
            if (!response.ok) {
                return response.json().then(data => {
                    throw new Error(data.error || 'Server error occurred');
                });
            }
            return response.json();
        })
        .then(data => {
            // Success
            loadingState.classList.add('hidden');
            resultContainer.classList.remove('hidden');
            
            // Render results
            summaryText.textContent = data.summary;
            previewText.textContent = data.extracted_preview;
        })
        .catch(error => {
            // Error
            loadingState.classList.add('hidden');
            dropZone.classList.remove('hidden');
            showError(error.message);
            uploadText.textContent = "Drag & Drop your PDF here";
            fileNameDisplay.textContent = "";
            fileInput.value = "";
        });
    }

    function showError(msg) {
        errorMessage.textContent = msg;
        errorMessage.classList.remove('hidden');
    }

    resetBtn.addEventListener('click', () => {
        resultContainer.classList.add('hidden');
        dropZone.classList.remove('hidden');
        errorMessage.classList.add('hidden');
        
        uploadText.textContent = "Drag & Drop your PDF here";
        fileNameDisplay.textContent = "";
        fileInput.value = "";
    });
});
