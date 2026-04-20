from django.shortcuts import render, redirect
from .models import Trainee
# Create your views here.
def trainee_list(request):
    trainees = Trainee.objects.all()
    return render(request, 'trainee/list.html', {'trainees': trainees})


def add_trainee(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        email = request.POST['email']

      
        if not name or not email:
            return render(request, 'trainee/add.html', {'error': 'All fields required'})

        Trainee.objects.create(name=name, age=age, email=email)

        return redirect('/trainee/')

    return render(request, 'trainee/add.html')


def delete_trainee(request, id):
    trainee = Trainee.objects.get(id=id)
    trainee.delete()
    return redirect('/trainee/')



def update_trainee(request, id):
    trainee = Trainee.objects.get(id=id)

    if request.method == 'POST':
        trainee.name = request.POST['name']
        trainee.age = request.POST['age']
        trainee.email = request.POST['email']
        trainee.save()

        return redirect('/trainee/')

    return render(request, 'trainee/update.html', {'trainee': trainee})


def trainee_detail(request, id):
    trainee = Trainee.objects.get(id=id)
    return render(request, 'trainee/detail.html', {'trainee': trainee})