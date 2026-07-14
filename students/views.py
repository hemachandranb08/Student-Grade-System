from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Student
from .forms import StudentForm


def home(request):
    return render(request, 'home.html')


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_records')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('view_records')

    else:
        form = StudentForm(instance=student)

    return render(request, 'add_student.html', {'form': form})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('view_records')


def view_records(request):
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(
            Q(name__icontains=query)
        )
    else:
        students = Student.objects.all()

    context = {
        'students': students,
        'query': query,
    }

    return render(request, 'view_records.html', context)