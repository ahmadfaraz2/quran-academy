# Quran Academy - Django Project (ready-to-run)

This is a minimal Django 5+ project scaffold created for DivineVerse Academy.
It contains an app `main` with:
- `RegisteredUser` model (stores registrations separate from Django's built-in User)
- Contact form that sends email to console (console backend)
- Example SMTP (Gmail) settings commented in settings.py
- Thank You page after submission
- Tailwind via CDN in base template for styling

## Quick start (developer machine)

1. Create a virtual environment and activate it. The user asked to use `uv` so here's an example using the `uv` helper if you have it installed (this is optional):
   ```bash
   # example: initialize a project environment using the `uv` helper the user mentioned
   uv init quran_academy --python 3.12
   uv activate quran_academy
   ```

   If you don't have `uv`, use python's venv:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # mac/linux
   .venv\Scripts\activate    # windows
   ```

2. Install Django (tested with Django 5+):
   ```bash
   pip install Django
   ```

3. Run migrations and start server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

4. Open http://127.0.0.1:8000/

## Email
By default the project uses the console backend (so emails are printed to the terminal).
If you want to use Gmail SMTP, edit `quran_academy/settings.py` and configure the commented SMTP section.

## Notes
- This project is scaffolded and intended for local development. Replace SECRET_KEY and adjust DEBUG/ALLOWED_HOSTS for production.
- The project does not include compiled Tailwind; Tailwind is used via CDN in templates for quick setup.
