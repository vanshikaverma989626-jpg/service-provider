#file usage:requests from URLs,processes data,interacts with models/forms,returns responses

from django.shortcuts import render, redirect
from .forms import RegisterForm, ProviderProfileForm
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import render, redirect
from .models import Profile
from django.contrib.auth.decorators import login_required

def register(request):              
    if request.method == 'POST':
        form = RegisterForm(request.POST)   #POST is used when sending data to the server securely 
        if form.is_valid():
            user= form.save()       #creates record in auth_user table
            role = form.cleaned_data['role']    #Gets validated role selected by user.
            # Create a profile for the user
            Profile.objects.create(
                #ser table doesn't have fields below so separately stored
                user=user,
                role=role,
                phone='',
                society=''
            )
            return redirect('/login/') #resirect to login page
    else:
        form = RegisterForm() #if form not submitted or filled an empty from displayed
    return render(
        request,
        'accounts/register.html',
        {
            'form': form #Passes form data to template.
        }
    ) 
#render(): template ko data dekke html ko browser ke bass dedeta h for users

#Authenticates and logs in users.
def user_login(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username') #gets username from form.
        password = request.POST.get('password') #gets password
        user = authenticate(
            request,
            username=username,
            password=password
        )                       #checks if name and pswd there if there then User object else None
        if user is not None:
            login(request, user)    #Creates user session.
            return redirect('/')
        else:
            error = "Invalid username or password."
    return render(
        request,
        'accounts/login.html',
        {
            'error': error
        }
    ) #at frist no error so login.html shown directly but if info filled is wrong error there now so show error then go to login page again

def user_logout(request):
    logout(request)  #Deletes current session. before=abcuser(username) after: anjaanperson
    return redirect('/login/')


@login_required #Only authenticated users can access this view.
def update_provider_profile(request):
    profile = getattr(request.user, 'profile', None) #Gets profile linked to the logged-in user.
    if not profile or profile.role != 'provider':
        return redirect('/')
    if request.method == 'POST':
        form = ProviderProfileForm(
            request.POST,
            instance=profile) #Update existing profile instead of creating a new one.
        
        if form.is_valid():
            form.save()
            return redirect(
                '/provider/dashboard/')
    else: # this else is used whenthe provider opens the page for viewing details not changing them
        form = ProviderProfileForm(
            instance=profile) #creates a form using instance=profile and loads the existing profile data
    return render(
        request,
        'accounts/provider_profile.html',
        {
            'form': form
        }
    )


"""
user -> website 
browser(sends HTTP Request) -> django server  
django stores that request into onject = request passes it to functions

eg:
http://localhost:8000/login/
browser:
GET /login/
django creates request obj hsving request.method = "GET/POST"
say def user_login(request): 
so that the view can use the info and see if it was psoted or get or what
rewuest.POST:html -> form info -> click submit : request.POST contains: the info
request.POST.get('username') -> returns the info safed in the field
request.user returns username
to access request info pass it to render()
for dj to knowsession,user and all pass it to login(request, user)
for dj to know session to be ended pass to logout(request)
"""