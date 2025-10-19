from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    return render(request,'testapp/home.html')

def logout_view(request):
    return render(request,'testapp/logout.html')

from testapp.forms import SignUpForm
from django.http import HttpResponseRedirect
def signup_view(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        user = form.save()
        user.set_password(user.password)#To hash password
        user.save()
        return HttpResponseRedirect('/accounts/login')
    return render(request,'testapp/signup.html',{'form':form})




@login_required
def javapage(request):
    return render(request,'testapp/javapage.html')
@login_required
def pythonpage(request):
    return render(request,'testapp/pythonpage.html')


@login_required
def aptitude_page_view(request):
    return render(request,'testapp/aptitudeexams.html')



