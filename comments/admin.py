from django.contrib import admin
from .models import Comment

# Register your models here.
'''
class CommentAdmin(admin.ModelAdmin):
    
    list_display = ('user_id', 'user_username', 'email', 'doctor_id')
    list_display_links = ('user_id', 'user_username')
    search_fields = ('user_id','user_username')
    list_per_page = 25

admin.site.register(Comment, CommentAdmin) '''