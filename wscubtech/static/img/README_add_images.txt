Place your screenshot(s) in this folder for use by the templates.

Filename expected by template: services-screenshot.png

Steps:
1. Save the screenshot image from your attachments as `services-screenshot.png`.
2. Put the file at: `wscubetech/static/img/services-screenshot.png` (project-relative path).
3. Ensure `DEBUG = True` or that `django.contrib.staticfiles` is configured so `static` files are served in development.
4. Reload the page that renders `templates/services.html`.

If you want a different filename, update the `src` in `templates/services.html` accordingly:
    <img src="{% static 'img/your-filename.png' %}" alt="...">