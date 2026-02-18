function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function showUploadModal() {
    document.getElementById('uploadModal').style.display = 'block';
}

function closeUploadModal() {
    document.getElementById('uploadModal').style.display = 'none';
}

function showFolderModal() {
    document.getElementById('folderModal').style.display = 'block';
}

function closeFolderModal() {
    document.getElementById('folderModal').style.display = 'none';
}

window.onclick = function(event) {
    const uploadModal = document.getElementById('uploadModal');
    const folderModal = document.getElementById('folderModal');
    if (event.target == uploadModal) {
        closeUploadModal();
    }
    if (event.target == folderModal) {
        closeFolderModal();
    }
}

document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('uploadForm');
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const csrftoken = getCookie('csrftoken');
            
            fetch('/upload/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-CSRFToken': csrftoken
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    alert('File uploaded successfully!');
                    location.reload();
                } else {
                    alert('Upload failed: ' + data.message);
                }
            })
            .catch(error => {
                alert('Error uploading file');
                console.error('Error:', error);
            });
        });
    }

    const folderForm = document.getElementById('folderForm');
    if (folderForm) {
        folderForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const csrftoken = getCookie('csrftoken');
            
            fetch('/create-folder/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-CSRFToken': csrftoken
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    alert('Folder created successfully!');
                    location.reload();
                } else {
                    alert('Failed to create folder: ' + data.message);
                }
            })
            .catch(error => {
                alert('Error creating folder');
                console.error('Error:', error);
            });
        });
    }

    const fileInput = document.getElementById('fileInput');
    if (fileInput) {
        fileInput.addEventListener('change', function() {
            const fileName = this.files[0]?.name || 'Choose a file';
            const label = this.nextElementSibling.querySelector('span');
            if (label) {
                label.textContent = fileName;
            }
        });
    }
});

function deleteFile(fileId) {
    if (confirm('Are you sure you want to delete this file?')) {
        const csrftoken = getCookie('csrftoken');
        
        fetch(`/delete-file/${fileId}/`, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrftoken
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('File deleted successfully!');
                location.reload();
            } else {
                alert('Failed to delete file');
            }
        })
        .catch(error => {
            alert('Error deleting file');
            console.error('Error:', error);
        });
    }
}

function deleteFolder(folderId) {
    if (confirm('Are you sure you want to delete this folder and all its contents?')) {
        const csrftoken = getCookie('csrftoken');
        
        fetch(`/delete-folder/${folderId}/`, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrftoken
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('Folder deleted successfully!');
                location.reload();
            } else {
                alert('Failed to delete folder');
            }
        })
        .catch(error => {
            alert('Error deleting folder');
            console.error('Error:', error);
        });
    }
}
