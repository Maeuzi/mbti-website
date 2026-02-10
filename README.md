# MBTI Personality Test Website

A Django web application that predicts people's Myers-Briggs Type Indicator (MBTI) personality type through a 12-question questionnaire.

## Features

- 🧠 12-question personality assessment
- 📊 Real-time result calculation
- 🎨 Beautiful, responsive UI with gradient design
- 📈 Statistics page showing type distribution
- 💾 Database storage of results
- 🔍 Admin interface for managing results

## MBTI Types Covered

All 16 MBTI personality types:
- **Analysts**: INTJ, INTP, ENTJ, ENTP
- **Diplomats**: INFJ, INFP, ENFJ, ENFP
- **Sentinels**: ISTJ, ISFJ, ESTJ, ESFJ
- **Explorers**: ISTP, ISFP, ESTP, ESFP

## Installation & Setup

### 1. Install Django
```bash
pip install django
```

### 2. Navigate to Project Directory
```bash
cd mbti_project
```

### 3. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Admin User (Optional)
```bash
python manage.py createsuperuser
```

### 5. Run the Development Server
```bash
python manage.py runserver
```

### 6. Access the Website
Open your browser and go to:
- Main site: `http://127.0.0.1:8000/`
- Admin panel: `http://127.0.0.1:8000/admin/`

## Project Structure

```
mbti_project/
├── manage.py
├── mbti_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── mbti_app/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── tests.py
    └── templates/
        └── mbti_app/
            ├── base.html
            ├── home.html
            ├── quiz.html
            ├── result.html
            └── stats.html
```

## How It Works

1. **User takes the quiz**: 12 questions assess preferences across 4 dimensions
2. **Scoring system**: Each answer contributes to one of four dimensions:
   - E/I (Extroversion/Introversion)
   - S/N (Sensing/Intuition)
   - T/F (Thinking/Feeling)
   - J/P (Judging/Perceiving)
3. **Result calculation**: Scores determine the 4-letter MBTI type
4. **Result display**: User sees their type with description, strengths, and career suggestions

## Customization Tips

### Add More Questions
Edit `views.py` and add questions to the `QUESTIONS` list:
```python
{
    'id': 13,
    'text': 'Your question here?',
    'dimension': 'E_I',  # or 'S_N', 'T_F', 'J_P'
    'options': [
        {'text': 'Option A', 'value': 1},
        {'text': 'Option B', 'value': -1},
    ]
}
```

### Customize Styling
Edit the CSS in the template files in `mbti_app/templates/mbti_app/`

### Change Color Scheme
Update the gradient colors in `base.html`:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

## Database

The app uses SQLite by default. Test results are stored in the `TestResult` model with:
- MBTI type
- User name (optional)
- Individual dimension scores
- Timestamp

## Admin Interface

Access the admin panel to:
- View all test results
- Filter by MBTI type
- Search by name
- See timestamp data

## Production Deployment

Before deploying to production:

1. Change `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Add your domain to `ALLOWED_HOSTS`
4. Use a production database (PostgreSQL recommended)
5. Set up static files serving
6. Use a production server (Gunicorn, uWSGI)

## Technologies Used

- **Backend**: Django 4.x
- **Database**: SQLite (default)
- **Frontend**: HTML, CSS, JavaScript
- **Design**: Gradient UI with responsive layout

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, check the Django documentation at https://docs.djangoproject.com/
