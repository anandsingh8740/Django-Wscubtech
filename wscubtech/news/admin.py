from django.contrib import admin
from .models import News


class NewsAdmin(admin.ModelAdmin):
    list_display = ('news_title', 'news_des', 'news_image')  # fields to display in admin list view


admin.site.register( News, NewsAdmin)
# Register your models here.
