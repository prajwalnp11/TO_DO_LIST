from django.contrib import admin
from .models import Task  # Import your Task model

# Register your model so it shows up in the admin dashboard
admin.site.register(Task)