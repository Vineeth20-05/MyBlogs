from django.shortcuts import render,HttpResponse
from blog.models import Blog,Contact
from django.core.paginator import Paginator

def home(request):
    return render(request,'index.html')

def blog(request):
    no_of_post = 3
    blogs = Blog.objects.all().order_by('sno')
    paginator = Paginator(blogs, no_of_post)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {"blogs": page_obj, "page_obj": page_obj}
    return render(request, 'bloghome.html', context)

def blogpost(request,slug):
    blog=Blog.objects.filter(slug=slug).first()
    context={"blog":blog}
    return render(request,"blogpost.html",context)

def contact(request):
    
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        desc=request.POST.get("desc")
        contact=Contact(name=name,email=email,phone=phone,desc=desc)
        contact.save()
       
    return render(request,'contact.html')

def search(request):
    return render(request,'search.html')

