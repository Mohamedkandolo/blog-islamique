from django.contrib.auth.models import User
from django.db import models

# Create your models here.




class Profil(models.Model):
    nom = models.CharField(max_length=30)
    prenom = models.CharField(max_length=30)
    date_creation = models.DateTimeField(auto_now_add=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class Post(models.Model):
    auteur = models.ForeignKey(Profil, on_delete=models.CASCADE)
    contenu = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='static/media/image/',null=True, blank=True)
    date_pub = models.DateTimeField(auto_now=True)

    def __str__(self):
        return  self.contenu

class Comment(models.Model):
    auteur = models.ForeignKey(Profil, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    comment = models.TextField()
    dat_comment = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.comment

class AnswerComment(models.Model):
    auteur = models.ForeignKey(Profil, on_delete=models.CASCADE)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE)
    ansuer = models.TextField()
    date_answer = models.DateTimeField(auto_now=True)

    def __str__(self):
        self.ansuer
