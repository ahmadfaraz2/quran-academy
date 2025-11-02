from django.contrib import admin
from .models import RegisteredUser

@admin.register(RegisteredUser)
class RegisteredUserAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone','course','created_at')
    search_fields = ('name','email','course')
