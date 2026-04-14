from django.http import HttpResponse
from .models import Project, Task
from django.shortcuts import redirect, render
from .forms import TaskForm, ProjectForm


# Create your views here.
def index(request):
    title = "Welcome to My Django App"
    return render(request, "index.html", {"title": title})


def hello(request, username=None):
    if username:
        return HttpResponse(f"<h1>Hello, {username}!</h1>")
    return HttpResponse("<h1>Hello, World!</h1>")


def about(request):
    username = "vanstrouble"
    return render(request, "about.html", {"username": username})


def projects(request):
    projects = list(Project.objects.values())
    return render(request, "projects/projects.html", {"projects": projects})


def tasks(request):
    tasks = Task.objects.select_related("project").all()
    return render(request, "tasks/tasks.html", {"tasks": tasks})


def create_task(request):
    if request.method == "POST":
        new_task = Task(
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            project_id=request.POST.get("project"),
        )
        new_task.save()
        return redirect("tasks")
    else:
        form = TaskForm()
        return render(request, "tasks/create_task.html", {"form": form})


def create_project(request):
    if request.method == "POST":
        new_project = Project(name=request.POST.get("name"))
        new_project.save()
        return redirect("projects")
    else:
        return render(request, "projects/create_project.html", {"form": ProjectForm()})


def project_detail(request, project_id):
    project = Project.objects.get(id=project_id)
    tasks = Task.objects.select_related("project").filter(project_id=project_id)
    return render(request, "projects/project_details.html", {"project": project, "tasks": tasks})
