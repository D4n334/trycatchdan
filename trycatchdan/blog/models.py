from django.db import models
from django.utils.text import slugify
import markdown

class Category(models.Model):
    name = models.CharField(max_length=30)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    tags = models.CharField(max_length=180, blank=True)
    body_md = models.TextField()
    cover = models.ImageField(upload_to='covers/', blank=True, null=True)  # imagem opcional
    categories = models.ManyToManyField("Category", related_name="posts")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Post, self).save(*args, **kwargs)

    @property
    def body_html(self):
        return markdown.markdown(
            self.body_md,
            extensions=['fenced_code', 'codehilite', 'tables']
        )

    class Meta:
        ordering = ["-created_at"]


class Comment(models.Model):
    author = models.CharField(max_length=60)
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    post = models.ForeignKey("Post", on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.author} on '{self.post}'"