# Django Blueprint Website

A minimal, clean single-page Django application implementing the Model-View-Template (MVT) pattern with isolated routing and dynamic context processing.

## 🚀 Installation & Setup

Follow these steps inside your terminal to run the project locally.

### 1. Activate the Environment
Navigate to your project folder (`Python Programs`) and activate your virtual environment:

.venv\Scripts\Activate.ps1

### 2. Install Dependencies & Migrate
Upgrade pip, install Django, and configure your initial SQLite
database schemas:

python -m pip install --upgrade pip
pip install django
python manage.py migrate

### 3. Run the Server
Launch the local development engine:
python manage.py runserver

## Project Architecture
Python Programs/
├── .venv/
├── config/ 
│ ├── settings.py 
│ └── urls.py 
├── pages/ 
│ ├── templates/pages/ 
│ │ └── home.html
│ ├── urls.py 
│ └── views.py 
|__ manage.py 
