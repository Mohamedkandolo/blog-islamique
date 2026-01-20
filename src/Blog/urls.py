from django.urls import path

from Blog.views import loginUser, signup, index, loadViews,exprimezVous, comment,responseComment,search_post



urlpatterns = [
    path('index/', index, name = 'index'),
    path('login/', loginUser, name = 'login'),
    path('signup/', signup, name = 'signup'),
    path('', loadViews),
    path('comment/<int:id_post>/', comment, name = 'comment'),
    path('reponse/<int:id_comment>/', responseComment, name = 'reponse'),
    path('search/', search_post, name ="search")

]