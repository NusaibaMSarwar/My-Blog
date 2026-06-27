"""
Seed script — run with: python manage.py shell < blog/seed.py
Populates the database with sample categories and posts so the blog
isn't empty the first time you run it.
"""
from django.contrib.auth.models import User
from blog.models import Category, Post

admin = User.objects.get(username="admin")

categories = {}
for name in ["Django Tips", "Web Dev", "Personal"]:
    cat, _ = Category.objects.get_or_create(name=name)
    categories[name] = cat

posts_data = [
    {
        "title": "Welcome to My Django Blog",
        "category": "Personal",
        "excerpt": "The first post on my brand new blog, built entirely with Django.",
        "content": (
            "This is my very first post! I built this blog using Django to learn "
            "more about web development with Python. Over the next few weeks I'll "
            "be writing about what I learn, the bugs I run into, and the small wins "
            "along the way. Stay tuned!"
        ),
    },
    {
        "title": "Understanding Django Models",
        "category": "Django Tips",
        "excerpt": "A beginner-friendly look at how Django models map to database tables.",
        "content": (
            "Django models are Python classes that map directly to database tables. "
            "Each attribute on the model represents a database field. Once you define "
            "a model, Django's ORM lets you query, create, and update records using "
            "plain Python instead of writing raw SQL. Combined with migrations, this "
            "makes evolving your database schema over time pretty painless."
        ),
    },
    {
        "title": "Why I Chose Django Over Flask",
        "category": "Web Dev",
        "excerpt": "Comparing two popular Python web frameworks and why Django won for this project.",
        "content": (
            "Flask is great for small, flexible projects, but Django's 'batteries "
            "included' philosophy won me over for this blog. The built-in admin "
            "panel, authentication system, and ORM meant I could focus on the actual "
            "content of the site instead of wiring up basic infrastructure myself."
        ),
    },
    {
        "title": "Five Things I Wish I Knew Before Learning Django",
        "category": "Django Tips",
        "excerpt": "Lessons learned the hard way while getting started with Django.",
        "content": (
            "1. Always run makemigrations after changing a model.\n"
            "2. The admin panel is your best friend for debugging data.\n"
            "3. Templates inherit from a base template using {% extends %}.\n"
            "4. Static files need their own settings in production.\n"
            "5. Reading the official docs beats most tutorials."
        ),
    },
]

for data in posts_data:
    Post.objects.get_or_create(
        title=data["title"],
        defaults={
            "author": admin,
            "category": categories[data["category"]],
            "excerpt": data["excerpt"],
            "content": data["content"],
            "status": "published",
        },
    )

print(f"Seeded {Post.objects.count()} posts across {Category.objects.count()} categories.")
