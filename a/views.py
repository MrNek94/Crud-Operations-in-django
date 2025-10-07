from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentForm

# Create your views here.

def create(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        address=request.POST.get('address')
        phone=request.POST.get('phone')
        data=Student(name=name,email=email,address=address,phone=phone)
        data.save()
        return redirect('display')

    else:    
     return render(request,"create.html")
    

def display(request):
   data=Student.objects.all()
   context={'data':data}
   return render(request,"display.html",context)


def delete(request,id):
   
   data=Student.objects.get(id=id)
   data.delete()
   return redirect('display')


def update(request,id):
    if request.method=="POST":
        data=Student.objects.get(id=id)
        form=StudentForm(request.POST,instance=data)
        form.save()
        return redirect('display')
    else:
        
     data=Student.objects.get(id=id)
     form=StudentForm(instance=data)
     context={'form':form}
     return render(request,"update.html",context)



