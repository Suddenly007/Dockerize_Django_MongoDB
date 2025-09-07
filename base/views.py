from django.shortcuts import render, redirect
from mongoengine import IntField, StringField
from django.shortcuts import render
from .models import User
from .models import User

# Create your views here.
def home(request):
    # Get all users from MongoDB
    users = User.objects.all()
    users_count = users.count()

    return render(request, 'home.html', {
        'users': users,
        'users_count': users_count
    })





def add_user(request):
    if request.method == 'POST':
        # Get data directly from request
        name = request.POST.get('name')
        age = request.POST.get('age')

        try:
            user = User(name=name, age=int(age))
            user.save()
            message = f'✅ User {user.id} added!'
            # Redirect to clear form and show success
            return redirect('/?success=1', {'message': message})
        except Exception as e:
            message = f'❌ Error: {str(e)}'

            # Get updated user list
            users = User.objects.all()
            users_count = users.count()

            return render(request, 'home.html', {
                'message': message,
                'users': users,
                'users_count': users_count
            })

    return redirect('/')