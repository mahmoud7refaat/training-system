# Training System

A web application for managing trainees and the courses they take, built with Django.

## Features

- Add, view, edit and delete trainees (name, email, phone, age)
- Add, view, edit and delete courses (name, description, duration in hours)
- Assign each trainee to multiple courses
- Django admin panel

## Tech stack

Python, Django, SQLite, HTML, CSS, JavaScript

## Getting started

```bash
git clone https://github.com/mahmoud7refaat/training-system.git
cd training-system
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

## Project structure

- `trainee/` - trainee app
- `course/` - course app
- `templates/` - HTML templates
- `static/` - CSS and JavaScript
- `training_system/` - project settings and URLs

## Notes

The logo image used in the header is not included in this repository, so the logo shows as a missing image. Add your own image at `static/images/` and update `templates/base.html` to use it.

This is a learning project. `DEBUG` is on and the secret key is a placeholder, so change both before any real deployment.

## Author

Mahmoud Refaat, AI student at Assiut National University

## License

MIT
