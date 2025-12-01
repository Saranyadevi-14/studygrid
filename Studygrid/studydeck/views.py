# studydeck/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .models import Note, Comment, CustomUser
from django.http import HttpResponseForbidden
from .forms import NoteUploadForm  # ← import the form

def home(request):
    notes = Note.objects.order_by('-uploaded_at')[:6]
    return render(request, 'studydeck/home.html', {'notes': notes})

def note_list(request):
    notes = Note.objects.all()

    # Common filters only
    subject = request.GET.get('subject')
    department = request.GET.get('department')
    tags = request.GET.get('tags')
    year = request.GET.get('year')

    if subject:
        notes = notes.filter(subject__icontains=subject)
    if department:
        notes = notes.filter(department__icontains=department)
    if tags:
        notes = notes.filter(tags__icontains=tags)
    if year:
        notes = notes.filter(year__icontains=year)

    context = {
        'notes': notes,
        'request': request,  # to access GET params in template
    }
    return render(request, 'studydeck/note_list.html', context)


def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)

    note.view_count += 1
    note.save()

    if request.method == "POST":
        Comment.objects.create(
            note=note,
            author=request.user,
            text=request.POST.get("comment")
        )
        return redirect("studydeck:note_detail", pk=note.pk)

    return render(request, 'studydeck/note_detail.html', {'note': note})


@login_required
def note_upload(request):
    if request.method == "POST":
        form = NoteUploadForm(request.POST, request.FILES)

        if form.is_valid():
            note = form.save(commit=False)
            note.author = request.user
            note.save()

            request.user.total_uploads += 1
            request.user.save()

            return redirect("studydeck:note_list")
    else:
        form = NoteUploadForm()

    return render(request, "studydeck/note_upload.html", {"form": form})


@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk)

    if request.user != note.author:
        return redirect("studydeck:note_detail", pk=pk)

    note.delete()
    return redirect("studydeck:note_list")
    
def leaderboard(request):
    school_users = CustomUser.objects.filter(notes__student_type='school') \
        .distinct().order_by('-total_uploads', '-total_views')[:10]
    college_users = CustomUser.objects.filter(notes__student_type='college') \
        .distinct().order_by('-total_uploads', '-total_views')[:10]
    context = {
        'school_leaderboard': school_users,
        'college_leaderboard': college_users,
    }
    return render(request, 'studydeck/leaderboard.html', context)

@login_required
def profile(request):
    notes = request.user.notes.all()
    return render(request, 'studydeck/profile.html', {'notes': notes})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('studydeck:home')
    return render(request, 'studydeck/login.html')

def logout_view(request):
    logout(request)
    return redirect('studydeck:home')

def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profile_pic = request.FILES.get('profile_pic')
        user = CustomUser.objects.create_user(username=username, email=email, password=password)
        if profile_pic:
            user.profile_pic = profile_pic
        user.save()
        login(request, user)
        return redirect('studydeck:home')
    return render(request, 'studydeck/register.html')

@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if note.author != request.user:
        return HttpResponseForbidden("You are not allowed to delete this note.")
    if request.method == "POST":
        note.delete()
        request.user.total_uploads = request.user.notes.count()
        request.user.save()
        return redirect('studydeck:profile')
    return render(request, 'studydeck/note_confirm_delete.html', {'note': note})

def about(request):
    return render(request, 'studydeck/about.html')
