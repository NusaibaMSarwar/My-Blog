# My Django Blog

A working blog built with Django to learn the framework's core pieces: models,
the admin panel, views, templates, forms, and authentication.

## What's included

- **Posts** with categories, slugs, excerpts, and draft/published status
- **Comments** (logged-in users only)
- **User accounts** — sign up, log in, log out
- **Search** by title/content, and **filter by category**
- **Pagination** (6 posts per page)
- **Django admin** fully wired up for managing posts/categories/comments
- A small, clean stylesheet (no framework, just plain CSS) so it doesn't look bare

## Project structure

```
myblog/
├── manage.py
├── myblog/              # project settings, root urls.py
└── blog/                # the actual blog app
    ├── models.py         # Category, Post, Comment
    ├── views.py          # post_list, post_detail, signup_view
    ├── urls.py
    ├── admin.py
    ├── forms.py          # SignUpForm, CommentForm
    ├── seed.py           # optional sample-data script
    └── templates/blog/   # base.html, post_list.html, post_detail.html, login.html, signup.html
static/css/style.css       # all the styling
```

## Setup (run this on your own machine)

1. **Unzip the project** and `cd` into it.

2. **Create a virtual environment** (keeps Django isolated from your system Python):
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # on Windows: venv\Scripts\activate
   ```

3. **Install Django**:
   ```bash
   pip install django
   ```

4. **Move into the project folder and apply migrations**:
   ```bash
   cd myblog
   python manage.py migrate
   ```

5. **Create your own admin account**:
   ```bash
   python manage.py createsuperuser
   ```
   (Follow the prompts — pick any username/password.)

6. *(Optional)* **Seed some sample posts** so the blog isn't empty.
   First open `blog/seed.py` and change `username="admin"` to whatever
   username you used above, then run:
   ```bash
   python manage.py shell < blog/seed.py
   ```

7. **Run the dev server**:
   ```bash
   python manage.py runserver
   ```

8. Open your browser to **http://127.0.0.1:8000/** — that's your blog.
   Go to **http://127.0.0.1:8000/admin/** and log in to add/edit posts
   through Django's built-in admin panel.

## A demo account already exists in this copy

Since I (Claude) seeded this copy for you to try immediately, it already has:
- **Admin username:** `admin`
- **Admin password:** `admin12345`
- 4 sample posts across 3 categories

**Change this password before deploying anywhere public** — it's only safe for local testing.

## Where to go next (good next learning steps)

1. Add a "like" button on posts (small model change + view)
2. Add post images (`ImageField` + Pillow)
3. Add tags (many-to-many relationship instead of single category)
4. Style it with Bootstrap or Tailwind instead of plain CSS
5. Deploy it for free on **Render**, **Railway**, or **PythonAnywhere**
6. Switch comments to allow replies (self-referencing ForeignKey)

## Key files to read first to understand how it works

- `blog/models.py` — start here, defines your database tables
- `blog/views.py` — the logic that decides what data each page shows
- `blog/urls.py` — maps URLs to views
- `blog/templates/blog/post_list.html` — see how Django templates use `{{ }}` and `{% %}`
