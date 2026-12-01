from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import DetailView, DeleteView
from django.urls import reverse_lazy
from .models import Trainee
from .forms import TraineeForm

# 1. List using Class Based View
class TraineeListView(View):
    def get(self, request):
        trainees = Trainee.objects.all()
        return render(request, 'trainee/list.html', {'trainees': trainees})

# 2. Add using Form
def trainee_add(request):
    if request.method == 'POST':
        form = TraineeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('trainee_list')
    else:
        form = TraineeForm()
    return render(request, 'trainee/form.html', {'form': form, 'title': 'Add Trainee'})

# 3. Update using ModelForm
def trainee_update(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    if request.method == 'POST':
        form = TraineeForm(request.POST, instance=trainee)
        if form.is_valid():
            form.save()
            return redirect('trainee_list')
    else:
        form = TraineeForm(instance=trainee)
    return render(request, 'trainee/form.html', {'form': form, 'title': 'Update Trainee'})

# 4. Show Details using Generic View (DetailView)
class TraineeDetailView(DetailView):
    model = Trainee
    template_name = 'trainee/detail.html'
    context_object_name = 'trainee'

# 5. Delete using Generic View (DeleteView)
class TraineeDeleteView(DeleteView):
    model = Trainee
    template_name = 'trainee/delete.html'
    success_url = reverse_lazy('trainee_list')
