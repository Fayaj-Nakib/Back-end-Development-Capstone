from django.contrib import admin

# Register your models here.
from .models import Concert

# This line exposes the Concert model to the Django Admin Panel interface
admin.site.register(Concert)