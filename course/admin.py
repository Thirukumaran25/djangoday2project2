from django.contrib import admin
from .models import Course

# Register your models here.

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display= ('title','instructor','level','duration')
    list_filter=('level',)
    search_fields=('title','level',)
