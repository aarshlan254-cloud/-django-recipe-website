from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.paginator import Paginator

from .models import Receipe, Profile


# HOME PAGE
def home(request):

    receipes = Receipe.objects.all().order_by('-id')
    paginator=Paginator(receipes,6)

    page_number = request.GET.get('page')
    page_obj= paginator.get_page(page_number)

    search=request.GET.get('search','').strip()
    
    if search:
       page_obj  = receipes.filter(receipe_name__icontains = search)


    return render(request, 'home.html', {
        'receipes': receipes ,'page_obj': page_obj
    })


# REGISTER
def register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(user=user)

        messages.success(request, 'Account created successfully!')
        return redirect('login')

    return render(request, 'register.html')


# LOGIN
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            Profile.objects.get_or_create(user=user)

            return redirect('home')

        messages.error(request, 'Invalid username or password!')

    return render(request, 'login.html')


# LOGOUT
@login_required
def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return redirect('home')


# MY RECIPES
@login_required
def my_receipes(request):

    receipes = Receipe.objects.filter(
        user=request.user
    ).order_by('-id')

    return render(request, 'my_receipes.html', {
        'receipes': receipes
    })


# ADD RECIPE
@login_required
def add_receipe(request):

    if request.method == 'POST':

        Receipe.objects.create(
            user=request.user,
            receipe_name=request.POST.get('receipe_name'),
            receipe_description=request.POST.get(
                'receipe_description'
            ),
            receipe_image=request.FILES.get('receipe_image')
        )

        messages.success(request, 'Recipe added successfully!')

        return redirect('my_receipes')

    return render(request, 'add_receipe.html')


# EDIT RECIPE
@login_required
def edit_receipe(request, id):

    receipe = get_object_or_404(
        Receipe,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        receipe.receipe_name = request.POST.get('receipe_name')

        receipe.receipe_description = request.POST.get(
            'receipe_description'
        )

        if request.FILES.get('receipe_image'):
            receipe.receipe_image = request.FILES.get(
                'receipe_image'
            )

        receipe.save()

        messages.success(request, 'Recipe updated successfully!')

        return redirect('my_receipes')

    return render(request, 'edit_receipe.html', {
        'receipe': receipe
    })


# DELETE RECIPE
@login_required
def delete_receipe(request, id):

    if request.method == 'POST':

        receipe = get_object_or_404(
            Receipe,
            id=id,
            user=request.user
        )

        receipe.delete()

        messages.success(request, 'Recipe deleted successfully!')

    return redirect('my_receipes')


# PROFILE
@login_required
def profile(request):

    profile_obj, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        if request.FILES.get('image'):

            profile_obj.image = request.FILES.get('image')
            profile_obj.save()

            messages.success(
                request,
                'Profile photo updated!'
            )

            return redirect('profile')

    receipe_count = Receipe.objects.filter(
        user=request.user
    ).count()

    return render(request, 'profile.html', {
        'receipe_count': receipe_count
    })

