"""
URL configuration for Jobportal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Job.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name = "index"),
    path('admin_login', admin_login, name = "admin_login"),
    path('user_login', user_login, name = "user_login"),
    path('recruiter_login', recruiter_login, name = "recruiter_login"),
    path('user_signup', user_signup, name = "user_signup"),
    path('user_home', user_home, name = "user_home"),
    path('recruiter_home', recruiter_home, name = "recruiter_home"),
    path('recruiter_signup', recruiter_signup, name = "recruiter_signup"),
    path('admin_home', admin_home, name = "admin_home"),
    path('Logout', Logout, name = "Logout"),
    path('view_users', view_users, name = "view_users"),
    path('recruiter_pending', recruiter_pending, name = "recruiter_pending"),
    path('delete_user/<int:pid>', delete_user, name = "delete_user"),
    path('change_status/<int:pid>', change_status, name = "change_status"),
    path('recruiter_accepted', recruiter_accepted, name = "recruiter_accepted"),
    path('recruiter_rejected', recruiter_rejected, name = "recruiter_rejected"),
    path('recruiter_all', recruiter_all, name = "recruiter_all"),
    path('delete_recruiter/<int:pid>', delete_recruiter, name = "delete_recruiter"),
    path('change_passwordadmin', change_passwordadmin, name = "change_passwordadmin"),
    path('change_passwordrecruiter', change_passwordrecruiter, name = "change_passwordrecruiter"),
    path('change_passworduser', change_passworduser, name = "change_passworduser"),
    path('add_job', add_job, name = "add_job"),
    path('job_list', job_list, name = "job_list"),
    path('latest_jobs', latest_jobs, name = "latest_jobs"),
    path('user_latest_jobs', user_latest_jobs, name = "user_latest_jobs"),
    path('edit_jobdetails/<int:pid>',edit_jobdetails, name = "edit_jobdetails"),
    path('job_details/<int:pid>',job_details, name = "job_details"),
    path('applyjob/<int:pid>',applyjob, name = "applyjob"),
    path('applied_candidate_list',applied_candidate_list, name = "applied_candidate_list"),
        
    
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  
