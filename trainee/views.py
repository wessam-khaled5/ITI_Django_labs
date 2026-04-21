from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView

from .models import Trainee
from .forms import TraineeForm



def trainee_list(request):
    trainees = Trainee.objects.all()
    return render(request, 'trainee/list.html', {'trainees': trainees})



def trainee_detail(request, id):
    trainee = get_object_or_404(Trainee, id=id)
    return render(request, 'trainee/detail.html', {'trainee': trainee})



class AddTraineeView(CreateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainee/add.html'
    success_url = reverse_lazy('trainee_list')  

   



class UpdateTraineeView(UpdateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainee/update.html'
    success_url = reverse_lazy('trainee_list')



class DeleteTraineeView(DeleteView):
    model = Trainee
    template_name = 'trainee/delete.html'
    success_url = reverse_lazy('trainee_list')