import random


from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from Blog.models import Profil, Post

from Blog.models import Comment,AnswerComment



# Create your views here.

def loadViews(request):
    if request.method == "POST":
        case1 = request.POST.get('case1')
        nabi = request.POST.get('case2')
        religion = request.POST.get('case3')

        if case1 == 'Allah' and nabi == 'nabi' and religion == "islam":
            return render(request, 'Blog/bienvenue.html')
        else:
            return HttpResponse("<h4>Vous n'êtes pas musulman, <br> si vous voulez bien vous convertir rendez-vous <br> à la mosquée la plus proche de chez vous</h4>")
    return render(request, 'Blog/load.html')


def index(request):
    if  request.user.is_authenticated and request.user.is_superuser:
        try:
            posts = Post.objects.all().order_by('-date_pub')

        except Profil.DoesNotExist :
            profil = None
            return render(request, 'Blog/Accueil.html', locals())

    else:

        profil = Profil.objects.get(user=request.user)

        if request.method == "POST":
            post = request.POST.get('post')
            image = request.FILES.get('image')

            pub = Post.objects.create(auteur=profil, contenu=post, image=image)
            return redirect('index')
        posts = Post.objects.all().order_by('-date_pub')

        for p in posts :
            p.nbr_comment = p.comments.count()
    pagination = Paginator(posts, 2)
    page_number = request.GET.get('page')
    pages = pagination.get_page(page_number)

    return render(request, 'Blog/Accueil.html',locals())

#ici nous avons une variable aléatoire pour permet lors de creation de username auto qui n'ait pas de conflit des nom
nbr_alect = random.randint(0,999)
def signup(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        mail = request.POST.get('mail')
        password1 = request.POST.get('pass1')
        password2 = request.POST.get('pass2')

        username = prenom + "@" + nom + str(nbr_alect)

        if username or password1 == password2 :
            user = User.objects.create_user(username = username, email=mail, password = password1)
            profil = Profil.objects.create(nom = nom, prenom = prenom, user = user)
            login(request, user)
            return redirect('index')
    return render(request, 'Blog/signup.html')


def loginUser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        users = authenticate(username = username, password = password)

        if users :
            login(request, users)
            return redirect('index')
    return render(request, 'Blog/login.html')


@login_required(login_url='login')
def exprimezVous(request):
    profil = Profil.objects.get(user = request.user)
    if request.method == "POST":
        post = request.POST.get('post')
        image = request.FILES.get('image')

        pub = Post.objects.create(auteur = profil, contenu = post, image = image)
        return redirect('index')
    return  render(request, 'Blog/post.html')

@login_required(login_url='login')
def comment(request, id_post):
    auteur = Profil.objects.get(user = request.user)
    post = get_object_or_404(Post, id = id_post)

    if post.image :
        if request.method == "POST":
            com = request.POST.get('comment')

            coment = Comment.objects.create(auteur = auteur, post = post, comment = com )
            return redirect('comment', id_post)

        comments = Comment.objects.filter(post = post)

        return render(request, 'Blog/Commentaire.html', {'post': post, 'comments': comments})
    else :
        if request.method == "POST":
            com = request.POST.get('comment')

            coment = Comment.objects.create(auteur=auteur, post=post, comment=com)
            return redirect('comment', id_post)

        comments = Comment.objects.filter(post=post)

        return render(request, 'Blog/com.html', {'post': post, 'comments': comments})

@login_required(login_url='login')
def responseComment(request, id_comment):
    rep_com = get_object_or_404(Comment, pk = id_comment)

    if request.method == 'POST':
        auteur = Profil.objects.get(user=request.user)
        rep_comment = request.POST.get('rep_comment')
        rep = AnswerComment.objects.create(auteur = auteur, comment = rep_com, ansuer = rep_comment)
    reponses = AnswerComment.objects.filter(comment = rep_com)
    return  render(request, 'Blog/rep_comment.html', {'reponses':reponses, 'comment': rep_com})

@login_required(login_url='login')
def search_post(request):
    if request.method == 'POST':
        search = request.POST.get('search')
        posts_search = Post.objects.filter(Q(contenu__icontains=search)|Q(auteur__user__username__contains=search))
    return render(request, 'Blog/search.html',locals())


