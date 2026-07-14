# CMD Master

## The bug you hit

```
ImportError: cannot import name 'create_app' from 'app'
```

Your files (`__init__.py`, `auth.py`, `commands.py`, `models.py`, `routes.py`,
`services.py`, `utils.py`) were sitting **flat**, next to `app.py`, instead of
inside a Python package folder named `app/`. So when `app.py` ran
`from app import create_app`, Python matched it to the *sibling file*
`app.py` itself (importing itself) instead of an `app` package — hence the
circular import failure.

**Fix:** move the package modules into an `app/` folder (with an
`__init__.py` inside it) so the import `from app import create_app`
resolves to that package. That's exactly how this project is now
structured:

```
CMD Master/
├── app.py                 # entry point — python app.py
├── config.py
├── requirements.txt
└── app/                   # the actual Flask package
    ├── __init__.py        # create_app() factory
    ├── auth.py
    ├── commands.py
    ├── models.py
    ├── routes.py
    ├── services.py
    ├── utils.py
    ├── templates/
    │   ├── base.html
    │   ├── index.html
    │   ├── dashboard.html
    │   ├── statistics.html
    │   ├── leaderboard.html
    │   ├── login.html
    │   ├── register.html
    │   ├── profile.html
    │   ├── 404.html
    │   └── 500.html
    └── static/
        ├── css/ (style.css, dark.css, animations.css, responsive.css)
        └── js/ (main.js, typing.js)
```

## What else was added

The templates and static assets referenced by `base.html`
(`index.html`, `dashboard.html`, `statistics.html`, `leaderboard.html`,
`login.html`, `register.html`, `profile.html`, `404.html`, `500.html`,
`dark.css`, `animations.css`, `responsive.css`, `main.js`) didn't exist
yet, so the app would have 500'd immediately on any route. They've been
built out to match the existing dark-terminal design language, including
a full typing engine (`typing.js`) that drives the practice arena,
live WPM/accuracy/combo tracking, and posts finished sessions to
`/api/session`.

One real bug was also fixed along the way: `/api/session` is a JSON
`fetch()` call, but Flask-WTF's CSRF protection applies to every POST by
default. `base.html` now exposes the CSRF token via a `<meta>` tag, and
`typing.js` sends it as an `X-CSRFToken` header so session submissions
succeed for logged-in users.

## Running it

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000. The SQLite database is created
automatically in `instance/database.db` on first run.
