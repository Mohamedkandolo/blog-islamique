

from django.contrib import admin

from Blog.models import Post, Profil, AnswerComment, Comment

# Register your models here.
admin.site.register(Post)
admin.site.register(Profil)
admin.site.register(Comment)
admin.site.register(AnswerComment)
