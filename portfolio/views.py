from django.shortcuts import render

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Experience, Project, Skill


EXPERTISE = [
    {
        'icon': '&#931;',
        'title': 'Data Science & Analytics',
        'text': 'Cleaning, exploring and visualising data with Pandas, NumPy and Seaborn '
                'to find patterns and turn them into clear, useful insights.',
    },
    {
      'icon': '&#9881;',
        'title': 'Machine Learning & NLP',
        'text': 'Building and evaluating models with Scikit-learn, from classification and '
                'regression to text analysis, like my Email/SMS Spam Classifier.',
    },
    
    {
        'icon': '&#10022;',
        'title': 'Generative AI & LLMs',
        'text': 'Creating AI-powered apps with LLMs, prompt engineering and RAG, using '
                'tools like LangChain, OpenAI and Hugging Face.',
    },
    
    {
     'icon': '{ }',
        'title': 'Backend & REST APIs',
        'text': 'Developing secure, scalable APIs with Django and Django REST Framework, '
                'like my Learning Management System backend.',
    },
    
    {
        'icon': '&#9636;',
        'title': 'Databases & SQL',
        'text': 'Designing data models and writing efficient queries with PostgreSQL, '
                'MySQL and SQLite.'
    },
    {
        'icon': '&#9729;',
        'title': 'Deployment & Tools',
        'text': 'Shipping apps with Streamlit, Docker, Git and GitHub, and putting '
                'models and APIs into production.',
    }
]

PROCESS = [
    {'step': '01', 'title': 'Discover', 'text': 'Understand your goals, users and requirements.'},
    {'step': '02', 'title': 'Design', 'text': 'Plan the structure, pages and database.'},
    {'step': '03', 'title': 'Develop', 'text': 'Write clean, tested code and share progress.'},
    {'step': '04', 'title': 'Deliver', 'text': 'Launch, monitor and keep improving.'},
]


def home(request):
    featured = Project.objects.filter(featured=True)[:3]
    if not featured:
        featured = Project.objects.all()[:3]
    return render(request, 'portfolio/home.html', {
        'projects': featured,
        'expertise': EXPERTISE,
        'process': PROCESS,
    })


def about(request):
    return render(request, 'portfolio/about.html', {
        'experiences': Experience.objects.all(),
    })


def skills(request):
    groups = []
    for key, label in Skill.CATEGORY_CHOICES:
        items = Skill.objects.filter(category=key)
        if items:
            groups.append({'label': label, 'skills': items})
    return render(request, 'portfolio/skills.html', {'groups': groups})


def projects(request):
    return render(request, 'portfolio/projects.html', {
        'projects': Project.objects.all(),
    })


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'portfolio/project_detail.html', {'project': project})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your message has been sent. I'll reply soon.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})
