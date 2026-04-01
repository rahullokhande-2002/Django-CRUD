from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from .models import Users_model

def Home(request):
    if(request.method=="POST"):
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        phone=request.POST.get('phone')
        
        
        
        Users_model.objects.create(
            username=username,
            email=email,
            password=password,
            phone=phone
        )
        
        return redirect('/users')
        
        
        # return render(request,'core/users.html',{"username":username,"email":email,password:"password","phone":phone})
    return render(request,'core/home.html')



def Delete(request, id):
    result = get_object_or_404(Users_model, id=id)
    result.delete()
    return redirect('/users')




def Edit(request, id):
    user_data = get_object_or_404(Users_model, id=id)

    if request.method == 'POST':
        user_data.username = request.POST.get('username')
        user_data.email = request.POST.get('email')
        user_data.password = request.POST.get('password')
        user_data.phone = request.POST.get('phone')

        user_data.save()
        return redirect('/users')

    return render(request, 'core/edit.html', {'data': user_data})





def Users(request):
    
    result=Users_model.objects.all()
    return render(request,'core/users.html',{'data':result})

def Services(request):
    return render(request,'core/services.html')

def Contact(request):
    return render(request,'core/contact.html')


