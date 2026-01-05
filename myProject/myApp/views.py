from django.shortcuts import render,redirect
from myApp.models import *
# Create your views here.
def homePage(request):
    return render(request, 'home.html')

def studentPage(request):
    data=Student.objects.all()
    dictonary={
        'students':data
    }
    return render (request, 'student.html',dictonary)
def addstudentPage(request):
    if request.method=="POST":
        v_name=request.POST.get('hname')
        v_age=request.POST.get('hage')
        v_dept=request.POST.get('hdept')
        v_dob=request.POST.get('hdob')
        v_img=request.FILES.get('himg')

        vv_data=Student(
            name=v_name,
            age=v_age,
            dept=v_dept,
            date=v_dob,
            img=v_img,
        )
        vv_data.save()
        return redirect('stu')
    return render(request,'addstudent.html')

def editstudentPage(request,id):
    vvv_data=Student.objects.get(id=id)
    dict={
        'editstudents':vvv_data
    }
    if request.method=="POST":
        v_name=request.POST.get('hname')
        v_age=request.POST.get('hage')
        v_dept=request.POST.get('hdept')
        v_dob=request.POST.get('hdob')
        v_img=request.FILES.get('himg')
       

        if not v_img:
            v_img = vvv_data.img 


        vvv_data=Student(
            id=id,
            name=v_name,
            age=v_age,
            dept=v_dept,
            date=v_dob,
            img=v_img,
        )
        vvv_data.save()

        return redirect('stu')
    return render(request,'editstudent.html',dict)

def deletestudentPage(request,id):
    Student.objects.get(id=id).delete()

    return redirect('stu')