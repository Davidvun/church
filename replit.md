# Catholic Church Volunteer Management System (CCVMS)

## Project Overview
A comprehensive Django-based volunteer management system for Catholic parishes, built with Python, Django, and TailwindCSS.

## Current Status
**Status**: MVP Complete and Running  
**Server**: Django development server running on port 5000  
**Database**: SQLite with all migrations applied  
**Workflow**: Configured and running successfully  

## Architecture

### Django Apps
1. **accounts** - Custom User model with role-based access (Administrator, Priest, Coordinator, Volunteer)
2. **volunteers** - Full CRUD for volunteer management with search
3. **ministries** - Ministry and program management
4. **events** - Event scheduling with volunteer assignments
5. **attendance** - Attendance tracking and performance monitoring
6. **communications** - Announcements and email notifications
7. **reports** - Analytics dashboard with statistics
8. **feedback** - Volunteer evaluations and event feedback

### Technology Stack
- **Backend**: Django 5.2.8, Python 3.11
- **Frontend**: HTML5, TailwindCSS (CDN), Vanilla JavaScript
- **Database**: SQLite (development)
- **Authentication**: Django built-in auth with custom User model

## Features Implemented

### Core Functionality
✅ Custom User model with 4 role types  
✅ Full CRUD operations for volunteers, ministries, events  
✅ Role-based access control with permission checks  
✅ Admin panel for all models with customized displays  
✅ Responsive TailwindCSS UI with dashboard  
✅ Login/logout functionality  
✅ Search and filtering capabilities  
✅ Database relationships (ManyToMany, ForeignKey)  

### Security & Access
✅ LoginRequiredMixin on all views  
✅ UserPassesTestMixin for role-based permissions  
✅ CSRF protection  
✅ Session-based authentication  

## Known Limitations & Future Improvements

### Priority Items
1. **VolunteerForm** - Currently creates users without passwords. Need to add password field or implement invite system.
2. **CRUD Coverage** - Attendance and Feedback modules need full CRUD views (currently list-only).
3. **Enhanced Analytics** - Reports module shows counts; needs deeper analytics (participation rates, demographics breakdowns).
4. **Templates** - Need form/detail/delete templates for attendance and feedback modules.

### Enhancements
- Email backend configuration for production
- CSV/PDF export for reports
- Advanced filtering and search
- Volunteer recognition system with badges
- Calendar view for events
- SMS notifications (optional)

## Quick Start

### First Time Setup
```bash
# Install dependencies
pip install django pillow

# Run migrations (already done)
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver 0.0.0.0:5000
```

### Access Points
- **Main Dashboard**: http://localhost:5000/
- **Admin Panel**: http://localhost:5000/admin/
- **Login**: http://localhost:5000/accounts/login/

### Default Roles
- **Administrator**: Full system access
- **Priest**: View reports, oversee ministries
- **Coordinator**: Manage volunteers, events, attendance
- **Volunteer**: View assigned tasks and announcements

## File Structure
```
ccvms/
├── accounts/          # Authentication & user management
├── volunteers/        # Volunteer CRUD
├── ministries/        # Ministry management
├── events/           # Event scheduling
├── attendance/       # Attendance tracking
├── communications/   # Announcements
├── reports/          # Analytics
├── feedback/         # Evaluations
├── templates/        # HTML templates
├── static/           # Static files
├── ccvms/            # Project settings
├── README.md         # Installation guide
└── .gitignore       # Git ignore rules
```

## Development Notes

### Database Models
- All models have proper `__str__` methods
- Proper use of `related_name` for reverse relationships
- ManyToMany relationships where appropriate
- Timestamp fields (created_at, updated_at) where needed

### Forms
- ModelForms for all CRUD operations
- Custom widgets for better UX (Textarea, DateInput, etc.)
- Form validation included

### Views
- Class-based views (ListView, CreateView, UpdateView, DeleteView, DetailView)
- Permission mixins for access control
- Proper success redirects

### URL Configuration
- App-level URL namespacing
- RESTful URL patterns
- Hierarchical routing

## Maintenance

### Adding New Users
Use the Admin panel or Volunteers module to add users. Note: Volunteers created through the form need passwords set manually via Admin.

### Updating Roles
Change user roles in Admin panel under Users section.

### Backing Up Data
```bash
# Backup database
cp db.sqlite3 db.sqlite3.backup

# Backup media files
cp -r media media.backup
```

## Production Deployment Checklist
- [ ] Set `DEBUG = False`
- [ ] Configure `SECRET_KEY` from environment
- [ ] Update `ALLOWED_HOSTS`
- [ ] Configure production database (PostgreSQL/MySQL)
- [ ] Set up proper email backend
- [ ] Configure static files serving
- [ ] Set up HTTPS
- [ ] Configure CORS if needed
- [ ] Set up logging
- [ ] Configure backup strategy

## Support & Maintenance
For issues or questions, refer to the Django documentation or contact the system administrator.

---

**Last Updated**: November 19, 2025  
**Version**: 1.0 MVP  
**Django Version**: 5.2.8  
**Python Version**: 3.11
