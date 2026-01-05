
from django.contrib import admin
from django.urls import path
from myApp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('',homePage, name='home'),
    path('student/',studentPage, name='stu'),
    path('addstudent/',addstudentPage, name='addstu'),
    path('editstudent/<int:id>/',editstudentPage, name='editstu'),
    path('deletestudent/<int:id>/',deletestudentPage, name='deletestu'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
