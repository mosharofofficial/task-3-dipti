from django.shortcuts import render
from myApp.models import *


def indexPage(req):

    if req.method == "POST":
        Student(
            name=req.POST.get('name'),
            dept=req.POST.get('dept'),
            gpa=req.POST.get('grade'),
            contact=req.POST.get('contact')
        ).save()

    # -------------------------------
    students = Student.objects.all()
    selectedDept = req.GET.get("dept")
    selectedGPA = req.GET.get("gpa")
    print(bool(selectedDept))
    print(bool(selectedGPA))

    if bool(selectedDept):
        students = students.filter(dept=selectedDept)
    if bool(selectedGPA):
        students = students.filter(gpa=selectedGPA)

    context = {
        "students": students,
        "filters": {"dept": Student.objects.values_list("dept", flat=True).distinct(),
                    "gpa": Student.objects.values_list("gpa", flat=True).distinct()},
        'selectedDept': selectedDept,
        'selectedGPA': selectedGPA,
    }

    return render(req, 'index.html', context)


def teacherPage(req):
    if req.method == "POST":
        Student(
            name=req.POST.get('name'),
            dept=req.POST.get('dept'),
            gpa=req.POST.get('grade'),
            contact=req.POST.get('contact')
        ).save()

    # -------------------------------
    students = Student.objects.all()
    selectedDept = req.GET.get("dept")
    selectedGPA = req.GET.get("gpa")
    print(bool(selectedDept))
    print(bool(selectedGPA))

    if bool(selectedDept):
        students = students.filter(dept=selectedDept)
    if bool(selectedGPA):
        students = students.filter(gpa=selectedGPA)

    context = {
        "students": students,
        "filters": {"dept": Student.objects.values_list("dept", flat=True).distinct(),
                    "gpa": Student.objects.values_list("gpa", flat=True).distinct()},
        'selectedDept': selectedDept,
        'selectedGPA': selectedGPA,
    }

    return render(req, 'teacher.html', context)


def employeepage(req):
    return render(req, 'index.html')


def coursePage(req):
    return render(req, 'index.html')


def examPage(req):
    return render(req, 'addData.html')
