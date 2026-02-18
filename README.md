# M7 Drive - Google Drive Clone

A simple Google Drive-like file storage application built with Django, HTML, CSS, and JavaScript.

## Features

- User Registration & Authentication
- File Upload & Download
- Folder Creation & Management
- File & Folder Deletion
- Nested Folder Structure
- Responsive Design
- File Type Icons
- User-specific Storage

## Technologies Used

- **Backend**: Python Django
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Icons**: Font Awesome

## Setup Instructions

### 1. Activate Virtual Environment (if not already activated)
```cmd
venv\Scripts\activate
```

### 2. Install Dependencies
```cmd
pip install django
```

### 3. Run Migrations
```cmd
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional - for admin access)
```cmd
python manage.py createsuperuser
```

### 5. Run Development Server
```cmd
python manage.py runserver
```

### 6. Access the Application
- Main App: http://127.0.0.1:8000/
- Admin Panel: http://127.0.0.1:8000/admin/

## Usage

1. **Register**: Create a new account at `/register/`
2. **Login**: Sign in with your credentials
3. **Upload Files**: Click "Upload File" button and select a file
4. **Create Folders**: Click "New Folder" button and enter folder name
5. **Navigate**: Click on folders to open them
6. **Download**: Click download icon on files
7. **Delete**: Click trash icon to delete files or folders

## Project Structure

```
m7_drive/
├── drive/                  # Main app
│   ├── models.py          # Database models (File, Folder)
│   ├── views.py           # View functions
│   ├── urls.py            # URL routing
│   └── admin.py           # Admin configuration
├── m7_drive/              # Project settings
│   ├── settings.py        # Django settings
│   └── urls.py            # Main URL configuration
├── templates/             # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   └── register.html
├── static/                # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── media/                 # Uploaded files (created automatically)
```

## Features Explained

### File Management
- Upload any file type
- Automatic file size tracking
- File type detection with appropriate icons
- Download files with original names

### Folder Management
- Create nested folder structures
- Navigate through folders with breadcrumb
- Delete folders (cascading delete of contents)

### Security
- User authentication required
- Users can only access their own files
- CSRF protection on all forms
- Secure file storage

## Database Models

### File Model
- name: File name
- file: Actual file storage
- folder: Parent folder (optional)
- owner: User who uploaded
- size: File size in bytes
- created_at: Upload timestamp

### Folder Model
- name: Folder name
- owner: User who created
- parent: Parent folder (for nesting)
- created_at: Creation timestamp

## Customization

You can customize the application by:
- Modifying colors in `static/css/style.css`
- Adding file type restrictions in views
- Implementing file sharing features
- Adding search functionality
- Implementing file preview

## Notes

- SQLite database is used (suitable for development)
- Files are stored in `media/uploads/` directory
- Static files are served from `static/` directory
- Debug mode is ON (turn off for production)

## Future Enhancements

- File sharing between users
- File preview for images/PDFs
- Search functionality
- Storage quota management
- File versioning
- Trash/Recycle bin
- Bulk operations
