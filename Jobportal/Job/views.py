from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from datetime import date

# Create your views here.

def index(request):
    return render(request,'index.html')

def admin_login(request):
    error=""
    if request.method == "POST":
        u = request.POST['uname'];
        p = request.POST['pwd'];
        user = authenticate(username=u,password=p)
        try:
            if user.is_staff:
                login(request,user)
                error="no" 
            else:
                error="yes" 
        except:
            error="yes" 
    d = {'error':error}
    return render(request,'admin_login.html',d)

def user_login(request):
    error=""
    if request.method == "POST":
        u = request.POST['uname'];
        p = request.POST['pwd'];
        user = authenticate(username=u,password=p)
        if user:
            try:
                user1 = CandidateUser.objects.get(user=user)
                if user1.type == "candidate":
                    login(request,user)
                    error="no" 
                else:
                    error="yes"
            except:
                error="yes"
        else:
            error="yes"
    d = {'error':error}
    return render(request,'user_login.html',d)

def recruiter_login(request):
    error=""
    if request.method == "POST":
        u = request.POST['uname'];
        p = request.POST['pwd'];
        user = authenticate(username=u,password=p)
        if user:
            try:
                user1 = RecruiterUser.objects.get(user=user)
                if user1.type == "recruiter" and user1.status!="pending":
                    login(request,user)
                    error="no" 
                else:
                    error="not"
            except:
                    error="yes"
        else:
            error="yes"
    d = {'error':error}    
    return render(request,'recruiter_login.html' ,d)

def recruiter_signup(request):
    error = ""
    if request.method=='POST':
        f = request.POST.get('fname')
        l = request.POST.get('lname')
        i = request.FILES.get('img')
        p = request.POST.get('pwd')
        e = request.POST.get('email')
        c = request.POST.get('mobile')
        g = request.POST.get('gender')
        cp = request.POST.get('company')
        try:
            user = User.objects.create_user(first_name=f, last_name=l,username=e,password=p)
            RecruiterUser.objects.create(user=user,mobile=c,image=i,gender=g,company=cp, type="recruiter",status="pending")
            error="no"
        except:
            error="yes"
    d = {'error':error}   
    return render(request,'recruiter_signup.html',d)

def user_home(request):
    if not request.user.is_authenticated:
        return redirect('user_login')
    user = request.user
    candidate = CandidateUser.objects.filter(user=user).first()
    error = ""

    if request.method == 'POST':
        f = request.POST.get('fname')
        l = request.POST.get('lname')
        c = request.POST.get('mobile')
        g = request.POST.get('gender')

        candidate.user.first_name = f
        candidate.user.last_name = l
        candidate.mobile = c
        candidate.gender = g

        try:
            candidate.user.save()
            candidate.save()
            error = "no"
        except:
            error = "yes"

        try:
            i = request.FILES.get('img')
            if i:
                candidate.img = i
                candidate.save()
        except:
            pass

    d = {
        'candidate': candidate,
        'error': error
    }
    return render(request, 'user_home.html', d)
def admin_home(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    return render(request,'admin_home.html') 

def recruiter_home(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    user = request.user
    recruiter = RecruiterUser.objects.filter(user=user).first()
    error = ""
    if request.method=='POST':
        f = request.POST.get('fname')
        l = request.POST.get('lname')
        c = request.POST.get('mobile')
        g = request.POST.get('gender')
        recruiter.user.first_name = f
        recruiter.user.last_name = l
        recruiter.mobile = c
        recruiter.gender = g
        try:
            recruiter.user.save()
            error="no"
        except:
            error="yes"

        try:
            i = request.FILES.get('img')
            recruiter.img = i
            recruiter.save()
            error="no"
        except:
            pass
    d = {
        'recruiter': recruiter,
        'error': error
    }
    return render(request, 'recruiter_home.html', d)
def Logout(request):
    logout(request)
    return redirect('index')


def user_signup(request):
    error = ""
    if request.method=='POST':
        f = request.POST.get('fname')
        l = request.POST.get('lname')
        i = request.FILES.get('img')
        p = request.POST.get('pwd')
        e = request.POST.get('email')
        c = request.POST.get('mobile')
        g = request.POST.get('gender')
        try:
            user = User.objects.create_user(first_name=f, last_name=l,username=e,password=p)
            CandidateUser.objects.create(user=user,mobile=c,image=i,gender=g, type="candidate")
            error="no"
        except:
            error="yes"
    d = {'error':error}   
    return render(request, 'user_signup.html',d)

def view_users(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data = CandidateUser.objects.all()
    d = {'data':data}
    return render(request,'view_users.html',d)

def delete_user(request,pid):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    candidate = User.objects.get(id=pid)
    candidate.delete()
    return redirect('view_users')

def delete_recruiter(request,pid):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    recruiter = User.objects.get(id=pid)
    recruiter.delete()
    return redirect('recruiter_all')

def recruiter_pending(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data = RecruiterUser.objects.filter(status__iexact='pending')
    d = {'data':data}
    return render(request,'recruiter_pending.html',d)

def change_status(request,pid):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    error=""
    recruiter = RecruiterUser.objects.get(id=pid)
    if request.method=="POST":
        s = request.POST['status']
        recruiter.status=s
        try:
            recruiter.save()
            error="no"
        except:
            error="yes"
    d = {'recruiter':recruiter,'error':error}
    return render(request,'change_status.html',d)

def change_passwordadmin(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    error=""
    if request.method=="POST":
        c = request.POST['currentpassword']
        n = request.POST['newpassword']
        try:
            u = User.objects.get(id=request.user.id)
            if u.check_password(c):
                u.set_password(n)
                u.save()
                error="no"
            else:
                error="not"
        except:
            error="yes"
    d = {'error':error}
    return render(request,'change_passwordadmin.html',d)

def change_passworduser(request):
    if not request.user.is_authenticated:
        return redirect('user_login')
    error=""
    if request.method=="POST":
        c = request.POST['currentpassword']
        n = request.POST['newpassword']
        try:
            u = User.objects.get(id=request.user.id)
            if u.check_password(c):
                u.set_password(n)
                u.save()
                error="no"
            else:
                error="not"
        except:
            error="yes"
    d = {'error':error}
    return render(request,'change_passworduser.html',d)

def change_passwordrecruiter(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    error=""
    if request.method=="POST":
        c = request.POST['currentpassword']
        n = request.POST['newpassword']
        try:
            u = User.objects.get(id=request.user.id)
            if u.check_password(c):
                u.set_password(n)
                u.save()
                error="no"
            else:
                error="not"
        except:
            error="yes"
    d = {'error':error}
    return render(request,'change_passwordrecruiter.html',d)

def recruiter_accepted(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data = RecruiterUser.objects.filter(status='Accept')
    d = {'data':data}
    return render(request,'recruiter_accepted.html',d)

def recruiter_rejected(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data = RecruiterUser.objects.filter(status='Reject')
    d = {'data':data}
    return render(request,'recruiter_rejected.html',d)

def recruiter_all(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data = RecruiterUser.objects.all()
    d = {'data':data}
    return render(request,'recruiter_all.html',d)

def add_job(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    error = ""
    if request.method=='POST':
        jt = request.POST.get('jobtitle')
        sd = request.POST.get('startdate')
        ed = request.POST.get('enddate')
        sa = request.POST.get('salary')
        lo = request.FILES.get('logo')
        exp = request.POST.get('experience')
        loc = request.POST.get('location')
        sk = request.POST.get('skills')
        des = request.POST.get('description')
        user = request.user
        recruiter = RecruiterUser.objects.get(user=user)
        try:
            Job.objects.create(
                recruiter=recruiter,
                start_date=sd,
                end_date=ed,
                title=jt,
                salary=sa,
                image=lo,
                description=des,
                experience=exp,
                location=loc,
                skills=sk,
                creationdate=date.today(),
            )
            error = "no"
        except Exception as e:
            print("ADD JOB ERROR:", repr(e))
            error = "yes"
    d = {'error':error}   
    return render(request,'add_job.html',d)

def job_list(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    user = request.user
    recruiter = RecruiterUser.objects.get(user=user)
    job = Job.objects.filter(recruiter=recruiter)
    d = {'job':job}
    return render(request,'job_list.html',d)

def edit_jobdetails(request, pid):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')

    error = ""
    job = Job.objects.get(id=pid)

    if request.method == 'POST':
        jt = request.POST.get('jobtitle')
        sd = request.POST.get('startdate')
        ed = request.POST.get('enddate')
        sa = request.POST.get('salary')
        lo = request.FILES.get('logo')
        exp = request.POST.get('experience')
        loc = request.POST.get('location')
        sk = request.POST.get('skills')
        des = request.POST.get('description')

        try:
            job.title = jt
            if sd:
                job.start_date = sd
            if ed:
                job.end_date = ed
            job.salary = sa
            job.experience = exp
            job.location = loc
            job.skills = sk
            job.description = des

            if lo:
                job.image = lo

            job.save()
            error = "no"
        except Exception as e:
            print("EDIT JOB ERROR:", repr(e))
            error = "yes"

    d = {'error': error, 'job': job}
    return render(request, 'edit_jobdetails.html', d)

def latest_jobs(request):
    job = Job.objects.all().order_by('-start_date')
    d = {'job':job}
    return render(request,'latest_jobs.html',d)

def user_latest_jobs(request):
    job = Job.objects.all().order_by('-start_date')
    user = request.user
    candidate = CandidateUser.objects.get(user=user)
    data = Apply.objects.filter(candidate=candidate)
    li = []
    for i in data:
        li.append(i.job.id)
    d = {'job':job,'li':li}
    return render(request,'user_latest_jobs.html',d)

def job_details(request,pid):
    job = Job.objects.get(id=pid)
    d = {'job':job}
    return render(request,'job_details.html',d)

def applyjob(request,pid):
    if not request.user.is_authenticated:
        return redirect('user_login')
    error=""
    user = request.user
    candidate = CandidateUser.objects.get(user=user)
    job = Job.objects.get(id=pid)
    date1 = date.today()
    if job.end_date < date1:
        error = "close"
    elif job.start_date > date1:
        error="notopen"
    else:
        if request.method == 'POST':
            r = request.FILES['resume']
            Apply.objects.create(job=job,candidate=candidate,resume=r,applydate=date.today())
            error="done"
    d = {'error': error}
    return render(request,'applyjob.html',d)

def applied_candidate_list(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    data = Apply.objects.all()
    
    d = {'data': data}
    return render(request,'applied_candidate_list.html',d)
