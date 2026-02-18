from django.contrib import admin
from .models import File, Folder, UserStorage

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'folder', 'size', 'created_at']
    list_filter = ['created_at', 'owner']
    search_fields = ['name', 'owner__username']

@admin.register(Folder)
class FolderAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'parent', 'created_at']
    list_filter = ['created_at', 'owner']
    search_fields = ['name', 'owner__username']

@admin.register(UserStorage)
class UserStorageAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_used_storage_display', 'get_storage_limit_display', 'get_usage_percentage']
    list_filter = ['user']
    search_fields = ['user__username']
    
    def get_usage_percentage(self, obj):
        return f"{obj.get_usage_percentage():.2f}%"
    get_usage_percentage.short_description = 'Usage %'
