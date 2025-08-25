from django.http import HttpResponse
from django.shortcuts import render
from .forms import CustomUserCreationForm

# Create your views here.
def register_view(request):
    # POST request
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        # if form.is_valid():
        #     form.save()
        print(form)
        return HttpResponse({'form': form})
    # GET request
    form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})