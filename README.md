# Catholic Church Volunteer Management System (CCVMS)

A comprehensive Django-based web application for managing volunteer activities within Catholic parishes and church institutions.

## Features

### Core Modules

1. **Volunteer Registration Module**
   - Register and manage volunteer profiles
   - Track personal details, skills, interests, and availability
   - CRUD operations with search and filtering

2. **Ministry & Program Management**
   - Create and manage ministries
   - Assign ministry leaders and volunteers
   - Track ongoing parish programs

3. **Events & Scheduling**
   - Create parish events and programs
   - Assign volunteers to events
   - Calendar and table view of upcoming events

4. **Attendance & Performance Tracker**
   - Mark attendance for each event
   - Track volunteer participation history
   - Generate performance metrics

5. **Communication Center**
   - Send email notifications and announcements
   - Event reminders
   - Message center for parish leaders

6. **Reporting & Analytics**
   - Volunteer demographics and statistics
   - Participation rates and trends
   - Ministry performance reports
   - Active vs. inactive volunteer tracking

7. **Feedback & Evaluation**
   - Parish leader evaluations
   - Post-event feedback forms
   - Volunteer recognition system

8. **Role-Based Access Control**
   - **Administrator**: Full system privileges
   - **Priest**: View reports, oversee ministries
   - **Coordinator**: Manage volunteers, schedule, attendance
   - **Volunteer**: View assigned tasks and announcements

## Technology Stack

- **Backend**: Python 3.11, Django 5.2
- **Frontend**: HTML5, CSS3, TailwindCSS (CDN)
- **Database**: SQLite (development)
- **Authentication**: Django built-in authentication

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository** (if applicable)
   ```bash
   git clone <repository-url>
   cd ccvms
   ```

2. **Install dependencies**
   ```bash
   pip install django pillow
   ```

3. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (Administrator)**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create an administrator account.

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Open your browser and navigate to: `http://127.0.0.1:8000`
   - Admin panel: `http://127.0.0.1:8000/admin`
   - Login with your superuser credentials

## Usage

### First Steps

1. **Login** with your superuser account
2. **Configure Ministries**: Create ministries via the Ministries menu or Admin panel
3. **Add Volunteers**: Register volunteers through the Volunteers menu
4. **Create Events**: Schedule events and assign volunteers
5. **Track Attendance**: Mark attendance after events
6. **View Reports**: Access analytics and reports dashboard

### User Roles

- **Administrators** can access all features and manage users
- **Priests** can view all reports and oversee ministries
- **Coordinators** can manage volunteers, events, and attendance
- **Volunteers** can view their assigned events and announcements

## Project Structure

```
ccvms/
├── accounts/          # User authentication and role management
├── volunteers/        # Volunteer registration and management
├── ministries/        # Ministry and program management
├── events/            # Event scheduling and assignment
├── attendance/        # Attendance tracking
├── communications/    # Announcements and email notifications
├── reports/           # Analytics and reporting
├── feedback/          # Evaluations and feedback
├── templates/         # HTML templates
├── static/            # Static files (CSS, JS, images)
├── media/             # User-uploaded files
├── ccvms/             # Main project settings
└── manage.py          # Django management script
```

## Development Notes

- This is a development server. Do not use in production without proper configuration.
- For production deployment, configure a proper database (PostgreSQL/MySQL)
- Set up proper email backend for production use
- Update `SECRET_KEY` and set `DEBUG = False` for production
- Configure `ALLOWED_HOSTS` appropriately

## Email Configuration

The system uses Django's console email backend for development. Emails are printed to the console.

For production, update `ccvms/settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'your-smtp-host'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@example.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

## Contributing

This project is designed for Catholic parish volunteer management. Contributions and improvements are welcome.

## License

[Specify your license here]

## Support

For issues and questions, please contact the system administrator.
