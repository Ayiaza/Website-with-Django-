import os
import sys
from pathlib import Path
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import path

# 1. SETUP BASE DIRECTORY
BASE_DIR = Path(__file__).resolve().parent

# 2. DJANGO SETTINGS CONFIGURATION
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='django-insecure-local-development-key-only',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
        INSTALLED_APPS=[
            'django.contrib.staticfiles',
        ],
        TEMPLATES=[
            {
                'BACKEND': 'django.template.backends.django.DjangoTemplates',
                # This points Django directly to an inline dictionary template definition below
                'DIRS': [], 
                'APP_DIRS': False,
                'OPTIONS': {
                    'context_processors': [],
                },
            },
        ],
    )

# 3. VIEW DEFINITION
def home_page_view(request):
    context = {
        "title": "Welcome to Django",
        "message": "This website was built using Python!"
    }
    
    # Raw HTML template combined directly from your original frontend code
    html_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ title }}</title>
        <style>
            body { font-family: sans-serif; text-align: center; margin-top: 50px; }
            h1 { color: #092e20; } /* Django Green */
        </style>
    </head>
    <body>
        <h1>{{ title }}</h1>
        <p>{{ message }}</p>
    </body>
    </html>
    """
    
    # Compiles and renders the inline HTML string using the context variables
    from django.template import Template, Context
    t = Template(html_template)
    c = Context(context)
    return HttpResponse(t.render(c))

# 4. URL ROUTING
urlpatterns = [
    path('', home_page_view, name='home'),
]

# 5. EXECUTION BLOCK
if __name__ == '__main__':
    # Automatically appends 'runserver' if no arguments are passed
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    execute_from_command_line(sys.argv)
