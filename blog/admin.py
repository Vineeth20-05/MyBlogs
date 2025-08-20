from django.contrib import admin
from blog.models import Blog,Contact


class BlogAdmin(admin.ModelAdmin):
    class Media:
        css={"all":("css/style.css",)}
        js=("js/blog.js",)

admin.site.register(Blog,BlogAdmin)
admin.site.register(Contact)
# Register your models here.
