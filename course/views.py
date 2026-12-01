from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import DetailView, DeleteView
from django.urls import reverse_lazy
from .models import Course
from .forms import CourseForm

# 1. List using Class Based View
class CourseListView(View):
    def get(self, request):
        courses = Course.objects.all()
        return render(request, 'course/list.html', {'courses': courses})

# 2. Add using Form
def course_add(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'course/form.html', {'form': form, 'title': 'Add Course'})

# 3. Update using ModelForm
def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)
    return render(request, 'course/form.html', {'form': form, 'title': 'Update Course'})

# 4. Show Details using Generic View (DetailView)
class CourseDetailView(DetailView):
    model = Course
    template_name = 'course/detail.html'
    context_object_name = 'course'

# 5. Delete using Generic View (DeleteView)
class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'course/delete.html'
    success_url = reverse_lazy('course_list')
