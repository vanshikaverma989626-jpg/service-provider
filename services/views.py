from django.shortcuts import render #send an HTML page to the browser.
from accounts.models import Profile, Category #mports the database tables/models
from django.shortcuts import get_object_or_404 #retrun 404 page not found if id or user not found
from bookings.models import Booking
def home(request):
    providers = Profile.objects.all() # give me every profile stored in database
    return render(
        request,
        'services/home.html',
        {'providers': providers}  #Send the Python variable providers to the HTML page under the name providers
    ) 

def provider_list(request):
    providers = Profile.objects.filter(
        role='provider'
    )
    #searches for providers or categories like WHERE QUERY
    search = request.GET.get(
        'search'
    ) #Get the value 'rahul' so  search ki jagah image rahul
    category = request.GET.get(
        'category'
    )
    if search: #Checks if the user entered a search term.
        providers = providers.filter(
            user__username__icontains=search #Case-insensitive contains RA=ra=Ra=rA
        )#__ makes a relation like profile->user->username a proper ordered flow connection
    if category:
        providers = providers.filter(
            category__name=category
        )
    categories = Category.objects.all()
    return render(
        request,
        'services/provider_list.html',
        {
            'providers': providers, # displays all providers 
            'categories': categories, # display all categories
            'search_query': search,     # display the searched o/p
            'selected_category': category   # display the searched o/p
        }
    )

def provider_detail(request, id):
    provider = get_object_or_404(
        Profile,
        id=id
    )
    reviews = Booking.objects.filter(
        provider=provider,
        status='completed'
    )
    return render(
        request,
        'services/provider_detail.html',
        {
            'provider': provider, #This sends data from the view to the HTML template
            'reviews': reviews # {"template_name": python_variable}
        }
    )
#provider is a Profile object passed from the view. 
#The Profile model has a OneToOneField to User, so provider.user accesses the related User object and .username retrieves the username field

# ORM (Object Relational Mapper) allows us to interact with the database using Python code

#Profile is the child model because it contains a OneToOneField referencing User. 
#However, Django automatically provides relationships in both directions. 
#From a Profile object we can access the related User using profile.user, 
#and from a User object we can access the related Profile using user.profile.