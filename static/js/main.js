document.addEventListener('DOMContentLoaded', () => {
    // Image Preview Logic
    const fileInput = document.getElementById('imageUpload');
    const previewContainer = document.getElementById('imagePreview');
    const previewImage = previewContainer ? previewContainer.querySelector('img') : null;
    const uploadText = document.getElementById('uploadText');

    if (fileInput) {
        fileInput.addEventListener('change', function() {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();
                
                reader.onload = function(e) {
                    if (previewImage) {
                        previewImage.src = e.target.result;
                        previewImage.style.display = 'block';
                    }
                    if (uploadText) {
                        uploadText.style.display = 'none';
                    }
                }
                
                reader.readAsDataURL(file);
            }
        });
    }

    // Loading State for Predict Button
    const predictForm = document.getElementById('predictForm');
    if (predictForm) {
        predictForm.addEventListener('submit', function() {
            const btn = this.querySelector('button[type="submit"]');
            const originalText = btn.innerText;
            btn.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Processing...';
            btn.disabled = true;
        });
    }
});
