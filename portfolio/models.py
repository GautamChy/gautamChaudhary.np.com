from django.db import models

from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.CharField(max_length=250)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True)
    tags = models.CharField(max_length=200)
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def tag_list(self):
        return [t.strip() for t in self.tags.split(',') if t.strip()]


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('datascience', 'Data Science & ML'),
        ('genai', 'Generative AI'),
        ('backend', 'Backend & Tools'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='datascience')
    level = models.PositiveIntegerField(default=70, help_text="0 to 100")

    class Meta:
        ordering = ['category', '-level']

    def __str__(self):
        return self.name


class Experience(models.Model):
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    start = models.CharField(max_length=50, help_text='Jan 2024')
    end = models.CharField(max_length=50, default='Present')
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.role} at {self.company}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-sent_at']

    def __str__(self):
        return f"{self.name} - {self.subject or 'No subject'}"
