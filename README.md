# Django Polls

A small polls app with two sample polls. Pick an answer, press **Vote** and see the results as bars.

- **On desktop:** `pip install -r requirements.txt`, `python manage.py migrate`, `python manage.py runserver`.
- **Admin:** there is no account. To use the admin on your PC, run `python manage.py createsuperuser`.

**Tests in Olive:** a **Django app** (OLV-02.6). It covers migrations (one adds the sample polls), `{% url %}`
links and redirects under `/p/<id>/`, a CSRF-protected form, class-based views, and CSS served without
`STATIC_ROOT` in the settings. Votes are saved in SQLite: they stay when the server stops and reset when the
post is updated. Voting without picking an answer shows "Pick an answer first."
