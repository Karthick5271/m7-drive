from django.db import models
from django.contrib.auth.models import User
from django.db.models import Sum
import os

class UserStorage(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='storage')
    storage_limit = models.BigIntegerField(default=2199023255552)  # 2TB in bytes
    used_storage = models.BigIntegerField(default=0)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_used_storage_display()}/{self.get_storage_limit_display()}"
    
    def get_storage_limit_display(self):
        return self.format_size(self.storage_limit)
    
    def get_used_storage_display(self):
        return self.format_size(self.used_storage)
    
    def get_available_storage(self):
        return self.storage_limit - self.used_storage
    
    def get_usage_percentage(self):
        if self.storage_limit == 0:
            return 0
        return (self.used_storage / self.storage_limit) * 100
    
    def has_space(self, file_size):
        return (self.used_storage + file_size) <= self.storage_limit
    
    def update_used_storage(self):
        total = File.objects.filter(owner=self.user).aggregate(Sum('size'))['size__sum'] or 0
        self.used_storage = total
        self.save()
    
    @staticmethod
    def format_size(size):
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} PB"

class Folder(models.Model):
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='subfolders')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class File(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='uploads/')
    folder = models.ForeignKey(Folder, null=True, blank=True, on_delete=models.CASCADE, related_name='files')
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    size = models.BigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.file:
            self.size = self.file.size
        super().save(*args, **kwargs)

    def get_file_extension(self):
        return os.path.splitext(self.name)[1].lower()

    def get_file_icon(self):
        ext = self.get_file_extension()
        icons = {
            '.pdf': 'fa-file-pdf',
            '.doc': 'fa-file-word', '.docx': 'fa-file-word',
            '.xls': 'fa-file-excel', '.xlsx': 'fa-file-excel',
            '.ppt': 'fa-file-powerpoint', '.pptx': 'fa-file-powerpoint',
            '.jpg': 'fa-file-image', '.jpeg': 'fa-file-image', '.png': 'fa-file-image', '.gif': 'fa-file-image',
            '.zip': 'fa-file-archive', '.rar': 'fa-file-archive',
            '.txt': 'fa-file-alt',
        }
        return icons.get(ext, 'fa-file')
