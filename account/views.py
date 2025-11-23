from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from account.form import UserForm,profile1, UpdateForm, UpdateProfileForm,forgotform
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from defects.models import develop,defectsdetails
from django.contrib.auth.models import User

# Create your views here.
def register(request):
    registered = False
    if request.method == 'POST':
        form=UserForm(request.POST)
        form1=profile1(request.POST,request.FILES)
        if form.is_valid() and form1.is_valid():
            user = form.save(commit=False)
            user.set_password(user.password)
            user.save()
            profile=form1.save(commit=False)
            profile.user=user
            profile.save()
            registered = True
    else:
        form=UserForm()
        form1=profile1()
    context={'form': form,
             'form1':form1,
             'registered': registered}
    return render(request,'btmpy/register.html', context)

def user_login(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(username=username,password=password)
        if user:
            if user.is_active:
                login(request,user)
                return redirect('home') 
            else:
                return HttpResponse("Your account not active.")       
        else:
            return HttpResponse("Invalid login details supplied.")
    return render(request,'btmpy/login.html',{})

@login_required(login_url='login')
def home(request):
    return render(request,'btmpy/home.html',{})

@login_required(login_url='login')
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')     
def user(request):
    defects = defectsdetails.objects.all()
    defects_count = defectsdetails.objects.all().count()
    # defects_count = len(list(map(Defect.objects.all())))
    pending = defectsdetails.objects.filter(defect_status='not').count()
    in_progress = defectsdetails.objects.filter(defect_status='in process').count()
    completed = defectsdetails.objects.filter(defect_status='completed').count()
    context = {
        'defects': defects,
        'defects_count': defects_count,
        'pending': pending,
        'in_progress': in_progress,
        'completed': completed
    }
    print(context)
    return render(request, 'btmpy/user.html', context)

@login_required(login_url='login')
def update(request):
    if request.method == 'POST':
        form = UpdateForm(request.POST, instance=request.user)
        form1 = UpdateProfileForm(request.POST,request.FILES,instance=request.user.userdata)
        if form.is_valid() and form1.is_valid():
            user1=form.save()
            user1.save()

            user2=form1.save(commit=False)
            user2.user=user1
            user2.save()
            return redirect('user')
    else:
        form= UpdateForm(instance=request.user)         #autofill details
        form1 = UpdateProfileForm(instance=request.user.userdata)
    return render(request, 'btmpy/update.html', {'form':form,'form1':form1})

def forget(request):
    if request.method == 'POST':
        form = forgotform(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            re_password = form.cleaned_data['password']
            try:
                user = User.objects.get(username=username)
                user.set_password(re_password)
                user.save()
            except User.DoesNotExist:
                return HttpResponse("User not found")

            return redirect('password')
    else:
        form = forgotform()

    return render(request, 'btmpy/forget.html', {'form': form})

def password(request):
    return render(request, 'btmpy/password.html', {})
