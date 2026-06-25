# 🌐 Django Single-File Web App

A minimal yet fully functional Django web application built inside a single Python file — proving that you don't need a complex project structure to get a real web server running. It's the perfect starting point for understanding how Django works under the hood.

---

## 🛠️ Technologies Used

- **Python 3** — The core language powering the entire application
- **Django** — A powerful Python web framework used here in its most stripped-down form
- **django.conf.settings** — Manually configured in code to replace the traditional `settings.py` file
- **django.http.HttpResponse** — Returns raw HTTP responses directly from the view
- **django.template (Template & Context)** — Renders inline HTML strings with dynamic context variables
- **django.urls** — Maps URL patterns to view functions via `urlpatterns`
- **django.core.management** — Runs the built-in Django development server via `execute_from_command_line`
- **pathlib.Path** — Used to resolve the base directory of the project in a cross-platform way

---

## ✨ Features

- **Zero project structure** — Entire Django app lives in one `.py` file, no folders or extra files needed
- **Inline settings configuration** — Django settings are configured directly in code using `settings.configure()`
- **Inline HTML templating** — HTML is written as a raw string and rendered using Django's `Template` and `Context` classes
- **Dynamic content rendering** — Context variables like `title` and `message` are injected into the HTML at runtime
- **Auto server startup** — Automatically appends `runserver` if no CLI arguments are passed, so the server starts with a simple `python file.py`
- **URL routing** — Clean URL pattern defined using Django's `path()` function pointing to the home view

---

## 🔄 How It Works — Step by Step

1. **Base directory is set** — `Path(__file__).resolve().parent` defines the root path of the project
2. **Django settings are configured** — `settings.configure()` sets up debug mode, secret key, templates, installed apps, and allowed hosts — all inline, no `settings.py` needed
3. **View function is defined** — `home_page_view()` creates a context dictionary with a title and message
4. **HTML template is written inline** — A raw HTML string uses Django template syntax (`{{ title }}`, `{{ message }}`) to display dynamic data
5. **Template is compiled and rendered** — `Template()` compiles the HTML string and `Context()` binds the variables; `t.render(c)` produces the final HTML
6. **Response is returned** — The rendered HTML is wrapped in `HttpResponse` and sent back to the browser
7. **URL is mapped** — `urlpatterns` maps the root URL `''` to the `home_page_view` function
8. **Server starts automatically** — The `if __name__ == '__main__'` block checks for arguments and runs `execute_from_command_line` to launch the Django dev server

---

## 📚 What I Learned

- How Django's core components — settings, views, templates, URL routing, and the dev server — all connect together, even without a traditional multi-file project structure
- How to manually configure Django settings in code and render HTML templates dynamically using `Template` and `Context` without any external template files

---

## ✅ Conclusion

This project breaks down the Django framework to its bare essentials, making it easy to understand what every component does without the noise of a full project setup. It's a powerful learning exercise that builds real confidence in how Django works at its core.

## Run the Project
https://github.com/user-attachments/assets/79e55bed-07b9-4909-85f5-452df9638207
