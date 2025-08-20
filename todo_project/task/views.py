from django.db import transaction
from django.shortcuts import  redirect
from django.urls import reverse_lazy
from django.views import generic

from .forms import TaskForm, TagForm
from .models import Task, Tag


class TaskListView(generic.ListView):
    model = Task
    template_name = "task/task_list.html"
    context_object_name = "tasks"
    ordering = ["is_done", "-datetime"]


class TaskCreateView(generic.CreateView):
    model = Task
    form_class = TaskForm
    template_name = "task/task_form.html"
    success_url = reverse_lazy("task:task-list")

class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "task/task_form.html"
    success_url = reverse_lazy("task:task-list")

class TaskDeleteView(generic.DeleteView):
    model = Task
    template_name = "task/task_confirm_delete.html"
    success_url = reverse_lazy("task:task-list")

@transaction.atomic
def toggle_task_status(request, pk):
    task = Task.objects.get(pk=pk)
    task.is_done = not task.is_done
    task.save()
    return redirect("task:task-list")


class TagListView(generic.ListView):
    model = Tag
    form_class = TagForm
    template_name = "task/tag_list.html"
    context_object_name = "tags"


class TagCreateView(generic.CreateView):
    model = Tag
    form_class = TagForm
    template_name = "task/tag_form.html"
    success_url = reverse_lazy("task:tags-list")

class TagUpdateView(generic.UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "task/tag_form.html"



class TagDeleteView(generic.DeleteView):
    model = Tag
    template_name = "task/tag_confirm_delete.html"
    success_url = reverse_lazy("task:tags-list")