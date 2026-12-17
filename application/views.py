from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from .models import JobApplication

JobForm = forms.modelform_factory(
    JobApplication,
    fields=['company', 'role', 'status', 'applied_date'],
    widgets={
        'company': forms.TextInput(attrs={'class': 'form-control'}),
        'role': forms.TextInput(attrs={'class': 'form-control'}),
        'status': forms.Select(attrs={'class': 'form-select'}),
        'applied_date': forms.DateInput(
            attrs={'class': 'form-control', 'type': 'date'}, format='%Y-%m-%d'
        ),
    },
)


def dashboard(request):
    jobs = JobApplication.objects.all()
    context = {'total': jobs.count()}
    for status, _ in JobApplication.STATUS_CHOICES:
        context[status] = jobs.filter(status=status).count()
    return render(request, 'applications/dashboard.html', context)


def job_list(request):
    jobs = JobApplication.objects.all()
    return render(request, 'applications/list.html', {'jobs': jobs})


def job_add(request):
    form = JobForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'applications/form.html', {'form': form})


def job_edit(request, pk):
    job = get_object_or_404(JobApplication, pk=pk)
    form = JobForm(request.POST or None, instance=job)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'applications/form.html', {'form': form})


def job_delete(request, pk):
    job = get_object_or_404(JobApplication, pk=pk)
    if request.method == 'POST':
        job.delete()
        return redirect('list')
    return render(request, 'applications/confirm_delete.html', {'job': job})