from django.http import HttpResponse, Http404, JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm

User = get_user_model()


# Create your views here.
def register_view(request):
    # POST request
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
        return HttpResponse({'form': form})
    # GET request
    form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    # POST request
    if request.method == 'POST':
        print(dir(request))
        email = request.POST.get('email')
        try:
            userPreAuth = User.objects.get(email=email).get_username()
        except User.DoesNotExist:
            raise Http404('email does not exist')
        password = request.POST.get('password')
        user = authenticate(request, username=userPreAuth, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({'user': userPreAuth})
        else:
            return JsonResponse({'error': 'Invalid credentials'})
    # GET request
    return render(request, 'users/login.html')


@login_required
def index(request):
    user = request.user
    return render(request, 'users/index.html', context={'user': user})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')