from django.shortcuts import render
from django.shortcuts import get_object_or_404

from .models import JobPosting

# Create your views here.
def index(request):

    # jobs = JobPosting.objects.all()
    # jobs = JobPosting.objects.filter(is_active=True)
    # print(jobs)

    active_postings = JobPosting.objects.filter(is_active=True)
    context = {
        'job_posting': active_postings
    }

    return render(request, 'job_board/index.html', context)



def detail(request, pk):

    # jobs = JobPosting.objects.all()
    # jobs = JobPosting.objects.filter(is_active=True)
    # print(jobs)

    job = get_object_or_404(JobPosting, pk=pk, is_active=True)

    context = {
        'job': job
    }

    return render(request, 'job_board/detail.html', context)