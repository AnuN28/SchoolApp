
from django.shortcuts import render,redirect

from django.views import View

class Home(View):
    def get(self,request):
        return render(request,"home.html")

from app.forms import SignupForm
class Register(View):
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,"register.html",context)
    def post(self,request):
        form_instance = SignupForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('app:home')


from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from app.forms import LoginForm
class Login(View):
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,"login.html",context)
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)

            if user and user.is_superuser==True:
                login(request,user)
                return redirect('app:adminhome')
            elif user and user.is_superuser==False:
                login(request, user)
                return redirect('app:studenthome')
            else:
                messages.error(request,'Invalid user credentials')
                return redirect('app:login')

class Adminhome(View):
    def get(self,request):
        return render(request,"adminhome.html")

class Studenthome(View):
    def get(self,request):
        return render(request,"studenthome.html")


class Logout(View):
    def get(self,request):
        logout(request)
        return redirect("app:login")

from app.forms import AddSchoolForm
class AddSchools(View):
    def get(self,request):
        form_instance=AddSchoolForm()
        context={'form':form_instance}
        return render(request,"Addschool.html",context)
    def post(self,request):
        form_instance=AddSchoolForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect("app:viewschools")

from app.models import School
class ViewSchools(View):
    def get(self,request):
        d=School.objects.all()     #return sequence of db objects/records
        print(d)
        context={'schools':d}
        return render(request,"viewschool.html",context)

from app.models import Student
class SchoolDetails(View):
    def get(self,request,i):
        can_join = True
        is_student = False
        u = request.user
        s = School.objects.get(id=i)
        try:
            st = Student.objects.get(user=u)
            can_join = False
            if st.school == s:
                is_student = True
        except:
            pass

        context = {'school': s, 'can_join': can_join, 'is_student': is_student}
        return render(request,"schooldetail.html",context)

from app.forms import StudentForm
class Studentjoin(View):
    def post(self,request,i):
        form_instance=StudentForm(request.POST)
        u=request.user
        sc=School.objects.get(id=i)
        if form_instance.is_valid():
            s=form_instance.save(commit=False)
            s.school=sc
            s.user=u
            s.save()
            return redirect('app:viewschools')
    def get(self,request,i):
        form_instance=StudentForm()
        context={'form':form_instance}
        return render(request,"studentjoin.html",context)



class StudentLeave(View):
    def get(self,request):
        u=request.user
        try:
            s=Student.objects.get(user=u)
            s.delete()
        except:
            pass
        return redirect('app:viewschools')

