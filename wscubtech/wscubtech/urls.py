"""
URL configuration for wscubtech project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static  
from wscubtech import views

urlpatterns = [
    path('admin-panel/', admin.site.urls),

    # path('', views.homePage), #


    # # use path function to call aboutUs function
    # # for function call we can take views and aboutUs represent the Views inside function
    # path('about-us/', views.aboutUs),  # Home represents Views inside function

    # path('services/', views.services),
    # path('contact-us/', views.contact),

    # # after writing the aboutUs then about-us is my url name and  aboutUs function of views will connect.
    # path('course/', views.Course),

    

    # Route  -> int:courseid(These are the dynamic url/Route)
    # courseid -> we will pass the value in the function parameter
    #path('course/<str:courseid>', views.courseDetails), # it takes String(str) value in the url
    #path('course/<slug:courseid>', views.courseDetails), # In Slug, These type of value will not pass. -> django@123 -> in the url
    # This type 'django-ws" of value pass in the slug.


    path('', views.homePage, name = 'home'),
    path('about-us/', views.aboutUs, name='about'),
    path('services/', views.services, name='services'),
    path('submitform/', views.submitform, name='submitform'),
    path('contact-us/', views.contact, name='contact'),
    path('course/', views.Course),
    path('calculator/', views.calculator),
    path('saveenquiry/', views.saveEnquiry, name='saveenquiry'),
    # If we don't know which type of value(parameter) will pass in the path then we will not use any data type
    path('course/<courseid>', views.courseDetails), # it takes any type of value in the url
    path('   /', views.userForm, name='userform'),
    path('saveevenodd/', views.saveevenodd),
    path('marksheet/', views.marksheet),  
    path('newsdeatails/<slug>', views.newsDetails),  
    path('newsdeatails/', views.newsDetailsDefault),

    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
