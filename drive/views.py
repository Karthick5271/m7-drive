from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.http import JsonResponse, FileResponse, Http404
from .models import File, Folder, UserStorage
import os

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserStorage.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Account created successfully! You have 2TB storage.')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def home_view(request):
    folder_id = request.GET.get('folder')
    current_folder = None
    
    storage, created = UserStorage.objects.get_or_create(user=request.user)
    if created:
        storage.update_used_storage()
    
    if folder_id:
        current_folder = get_object_or_404(Folder, id=folder_id, owner=request.user)
        folders = Folder.objects.filter(parent=current_folder, owner=request.user)
        files = File.objects.filter(folder=current_folder, owner=request.user)
    else:
        folders = Folder.objects.filter(parent=None, owner=request.user)
        files = File.objects.filter(folder=None, owner=request.user)
    
    return render(request, 'home.html', {
        'folders': folders,
        'files': files,
        'current_folder': current_folder,
        'storage': storage
    })

@login_required
def upload_file(request):
    if request.method == 'POST' and request.FILES.get('file'):
        uploaded_file = request.FILES['file']
        folder_id = request.POST.get('folder_id')
        
        storage, created = UserStorage.objects.get_or_create(user=request.user)
        
        if not storage.has_space(uploaded_file.size):
            available = storage.format_size(storage.get_available_storage())
            file_size = storage.format_size(uploaded_file.size)
            return JsonResponse({
                'success': False, 
                'message': f'Not enough storage! Available: {available}, File size: {file_size}'
            })
        
        folder = None
        if folder_id:
            folder = get_object_or_404(Folder, id=folder_id, owner=request.user)
        
        file_obj = File.objects.create(
            name=uploaded_file.name,
            file=uploaded_file,
            folder=folder,
            owner=request.user
        )
        
        storage.update_used_storage()
        
        return JsonResponse({
            'success': True, 
            'message': 'File uploaded successfully',
            'storage_used': storage.get_used_storage_display(),
            'storage_percentage': storage.get_usage_percentage()
        })
    return JsonResponse({'success': False, 'message': 'Invalid request'})

@login_required
def create_folder(request):
    if request.method == 'POST':
        folder_name = request.POST.get('folder_name')
        parent_id = request.POST.get('parent_id')
        
        parent = None
        if parent_id:
            parent = get_object_or_404(Folder, id=parent_id, owner=request.user)
        
        Folder.objects.create(
            name=folder_name,
            owner=request.user,
            parent=parent
        )
        
        return JsonResponse({'success': True, 'message': 'Folder created successfully'})
    return JsonResponse({'success': False, 'message': 'Invalid request'})

@login_required
def delete_file(request, file_id):
    file_obj = get_object_or_404(File, id=file_id, owner=request.user)
    file_obj.file.delete()
    file_obj.delete()
    
    storage, created = UserStorage.objects.get_or_create(user=request.user)
    storage.update_used_storage()
    
    return JsonResponse({
        'success': True, 
        'message': 'File deleted successfully',
        'storage_used': storage.get_used_storage_display(),
        'storage_percentage': storage.get_usage_percentage()
    })

@login_required
def delete_folder(request, folder_id):
    folder = get_object_or_404(Folder, id=folder_id, owner=request.user)
    folder.delete()
    return JsonResponse({'success': True, 'message': 'Folder deleted successfully'})

@login_required
def download_file(request, file_id):
    file_obj = get_object_or_404(File, id=file_id, owner=request.user)
    if os.path.exists(file_obj.file.path):
        response = FileResponse(open(file_obj.file.path, 'rb'))
        response['Content-Disposition'] = f'attachment; filename="{file_obj.name}"'
        return response
    raise Http404("File not found")
