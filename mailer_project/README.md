# Django Mailer - Email Queue System

A complete Django-based email queue system with Excel file upload, personalized message templates, and background email sending.

## Features

✅ **User Authentication**
- Email-based login/registration
- Secure password hashing
- User session management
- Protected views (login required)

✅ **Excel File Upload**
- Support for .xlsx files
- Automatic validation of file format and data
- Extract names and email addresses
- Duplicate email prevention

✅ **Message Templates**
- Create reusable email templates
- Support for placeholders like `{{name}}`
- Automatic placeholder replacement
- Per-user templates

✅ **Email Queue Management**
- View all extracted recipients
- Create personalized emails from template
- Track email status (pending, sent, failed)
- Display message preview for each email

✅ **Background Email Sending**
- Celery integration for async tasks
- Redis as message broker
- Error handling and logging
- Email status tracking

✅ **PostgreSQL Database**
- Robust data persistence
- Support for concurrent users
- Transaction management

---

## System Requirements

### Required Software
- **Python 3.8+**
- **PostgreSQL 12+**
- **Redis** (for Celery)
- **Windows 10/11** (or compatible OS)

### Recommended
- 4GB RAM minimum
- 500MB free disk space

---

## Installation & Setup (Windows)

### Step 1: Download & Extract
1. Extract the mailer_project folder to your desired location
2. Open Command Prompt and navigate to the project folder:
   ```
   cd d:\mailer\mailer_project
   ```

### Step 2: Install PostgreSQL
1. Download PostgreSQL from: https://www.postgresql.org/download/windows/
2. During installation:
   - Keep default port: **5432**
   - Set a password for `postgres` user (remember this!)
   - Choose to install pgAdmin (optional)
3. Verify installation:
   ```
   psql --version
   ```

### Step 3: Create Database
1. Run the PostgreSQL setup guide:
   ```
   setup_postgresql.bat
   ```
2. Follow the instructions to create the `mailer_db` database

   OR manually:
   ```
   psql -U postgres
   CREATE DATABASE mailer_db;
   \q
   ```

### Step 4: Install Redis (Optional for Email Sending)
Redis is needed for background email sending. You can:

**Option A: Use Windows Subsystem for Linux (WSL2)**
```
wsl
sudo apt-get update
sudo apt-get install redis-server
redis-server
```

**Option B: Download Windows Redis**
https://github.com/microsoftarchive/redis/releases

**Option C: Skip for now** (emails will queue but not send)

### Step 5: Setup Django Project
1. Run the setup script:
   ```
   setup.bat
   ```
2. This will:
   - Create a Python virtual environment
   - Install all dependencies
   - Run database migrations
   - Prompt you to create a superuser (admin account)

3. Save the superuser credentials (you'll need them to access /admin/)

---

## Running the Application

### Start Django Development Server
```
run_server.bat
```
- Server starts at: **http://localhost:8000**
- Admin panel: **http://localhost:8000/admin/**

### Start Celery Worker (for email sending)
*Only needed if you want to send actual emails*

```
run_celery_worker.bat
```

Keep this running in a separate terminal.

---

## Usage Guide

### 1. Create User Account
1. Go to http://localhost:8000/auth/register/
2. Enter email and password
3. Click "Register"

### 2. Login
1. Go to http://localhost:8000/auth/login/
2. Enter your email and password
3. Click "Login"

### 3. Upload Recipients
1. Click "Upload Excel" in the navigation
2. Prepare an Excel file (.xlsx) with columns: `name`, `email`
3. Upload the file
4. Recipients will be imported and displayed

**Example Excel Format:**
```
| name        | email              |
|-------------|-------------------|
| John Doe    | john@example.com  |
| Jane Smith  | jane@example.com  |
| Bob Wilson  | bob@example.com   |
```

### 4. Create Email Template
1. Click "Create Template"
2. Enter subject and body
3. Use `{{name}}` placeholder for recipient names
4. Example:
   ```
   Subject: Hello {{name}}!
   
   Body:
   Dear {{name}},
   
   Welcome to our service. We're excited to have you on board!
   
   Best regards,
   The Team
   ```
5. Click "Create Template"

### 5. Compose & Queue Emails
1. Click "Compose Email"
2. Select recipients (all uploaded recipients shown)
3. Select the template to use
4. Preview shows how email will look with sample name
5. Click "Create & Send Emails"
6. Emails will be created in queue

### 6. Send Emails
1. Go to "Email Queue"
2. View all queued emails with status
3. Click "Send All Pending Emails"
4. Emails will start sending (if Celery is running)
5. Track status: Pending → Sent/Failed

### 7. View Dashboard
- See statistics (recipients, templates, email status)
- Quick access to main features
- Recent email activity

---

## Email Configuration

To actually send emails, update the settings in `mailer_project/settings.py`:

```python
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### For Gmail:
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use the App Password in settings

### For Other Email Providers:
Update `EMAIL_HOST` and `EMAIL_PORT` accordingly

---

## Troubleshooting

### PostgreSQL Connection Error
```
Error: could not connect to server: Connection refused
```
**Solution:**
- Ensure PostgreSQL is running (Services → PostgreSQL)
- Verify database exists: `psql -U postgres -l`
- Check connection in settings.py

### Redis Connection Error
```
Error: Cannot connect to Redis
```
**Solution:**
- Start Redis: `redis-server` (in WSL or separate terminal)
- Emails will queue but not send without Redis
- Optional: Can skip for testing (use `CELERY_ALWAYS_EAGER = True` in settings)

### Virtual Environment Not Found
```
ERROR: Virtual environment not found!
```
**Solution:**
- Run `setup.bat` again
- Or manually: `python -m venv venv`

### File Upload Error
```
Invalid email format
```
**Solution:**
- Check Excel file has correct format
- Emails must be valid (contain @)
- Column headers must be exactly: `name`, `email`

### Port 8000 Already in Use
```
Error: Address already in use (:8000)
```
**Solution:**
- Kill existing process: `netstat -ano | findstr :8000`
- Or use different port: `python manage.py runserver 8001`

---

## File Structure

```
mailer_project/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── setup.bat                # Initial setup script
├── run_server.bat           # Start Django server
├── run_celery_worker.bat    # Start background worker
├── run_celery_beat.bat      # Start task scheduler
│
├── mailer_project/          # Main project folder
│   ├── settings.py          # Django configuration
│   ├── urls.py              # URL routing
│   ├── wsgi.py              # WSGI app
│   └── celery.py            # Celery configuration
│
├── auth_system/             # Authentication app
│   ├── models.py            # User profile model
│   ├── views.py             # Login/Register views
│   ├── forms.py             # Authentication forms
│   └── urls.py              # Auth URLs
│
├── email_queue/             # Email queue app
│   ├── models.py            # MessageTemplate, Recipient, EmailQueue
│   ├── views.py             # Email management views
│   ├── forms.py             # Upload and template forms
│   ├── tasks.py             # Celery background tasks
│   └── urls.py              # Email queue URLs
│
├── templates/               # HTML templates
│   ├── base/base.html       # Base template
│   ├── auth_system/         # Login/Register templates
│   └── email_queue/         # Email management templates
│
└── media/                   # Uploaded files (auto-created)
```

---

## API & Database Models

### User Model
- Django's built-in User model
- Email-based authentication

### MessageTemplate Model
- `user`: ForeignKey to User
- `subject`: Email subject with placeholders
- `body`: Email body with placeholders
- `created_at`, `updated_at`: Timestamps

### Recipient Model
- `user`: ForeignKey to User
- `name`: Recipient name
- `email`: Email address
- `uploaded_at`: When added

### EmailQueue Model
- `user`: ForeignKey to User
- `recipient`: ForeignKey to Recipient
- `template`: ForeignKey to MessageTemplate
- `subject`, `body`: Personalized content
- `status`: pending, sent, or failed
- `error_message`: If failed
- `sent_at`: Timestamp of sending

---

## Development Notes

### Adding Email Providers
Edit `email_queue/views.py` → `send_email_task()` function

### Customizing Templates
Edit HTML files in `templates/` folder

### Adding Fields to Models
1. Edit `models.py`
2. Run: `python manage.py makemigrations`
3. Run: `python manage.py migrate`

### Admin Interface
- Access: http://localhost:8000/admin/
- Login with superuser credentials
- Manage users, templates, recipients, and emails

---

## Security Notes

⚠️ **For Production:**
1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Use environment variables for sensitive data
4. Set up HTTPS/SSL
5. Configure allowed hosts
6. Use strong passwords
7. Set up proper email authentication

---

## Support & Troubleshooting

**Common Issues:**
- Check `run_server.bat` output for errors
- Use Django admin to verify data
- Check email queue status before sending
- Ensure PostgreSQL and Redis are running

**Logs Location:**
- Django logs: Console output
- Celery logs: Worker terminal window

---

## License

This project is provided as-is for educational purposes.

---

## Contact & Updates

For issues or improvements, update the project code as needed.

Enjoy using Django Mailer! 🚀

