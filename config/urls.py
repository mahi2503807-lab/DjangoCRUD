from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.urls import reverse

urlpatterns = [
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('', lambda request: redirect(reverse('student_list'))),
]