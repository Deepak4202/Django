from django.shortcuts import render, redirect
from  .models import Director,Movieslist,MoveForm
# Create your views here.

def home(request):
    movies = Movieslist.objects.all()

    return render(request,'home.html',context={'movies':movies})
def moviedetails(request,id):
    name = Movieslist.objects.get(id=id)
    return render(request, 'details.html',context={'details':name})

def add_movie(request):
    form = MoveForm()
    if request.method == 'POST':
        form = MoveForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")
    return render(request,"form.html",{"form":form})

def edit_details(request,id):
    movie = Movieslist.objects.get(id=id)

    form = MoveForm(instance=movie)
    if request.method == "POST":
        form = MoveForm(request.POST,instance=movie)

        if form.is_valid():
            form.save()
            return redirect("home")
    return render(request,"form.html",{'form':form})

def delete_movie(request,id):
    movie = Movieslist.objects.get(id=id)
    movie.delete()
    return redirect("home")
