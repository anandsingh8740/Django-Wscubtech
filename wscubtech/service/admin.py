from django.contrib import admin
from .models import Service

# Keep the standard admin registration
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_icon', 'service_title', 'service_des') # How many fields we want to display in the admin panel # displaying the data in the admin panel 


admin.site.register(Service, ServiceAdmin)
# Register your models here.
