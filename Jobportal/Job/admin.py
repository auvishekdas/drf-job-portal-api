from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(CandidateUser)
admin.site.register(RecruiterUser)
admin.site.register(Job)
