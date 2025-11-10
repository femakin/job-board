from django.contrib import admin
from .models import JobPosting

# Register your models here.



# class JobPostingAdmin(admin.ModelAdmin):
#     list_display = ('title', 'company', 'salary', 'is_active')
#     list_filter = ('is_active',)
#     search_fields = ('title', 'company', 'description')
#     list_editable = ('is_active',)
#     list_per_page = 10

admin.site.register(JobPosting)