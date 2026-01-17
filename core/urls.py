from django.urls import path
from . import views

urlpatterns = [
    path("",views.home,name="home"),
    path("signup/",views.signup,name="signup"),
    path("login/",views.login_user,name="login"),
    path('update/<int:id>',views.update_todo,name="update"),
    path('delete/<int:id>',views.delete_todo,name="delete"),
    path("signout/",views.signout,name="signout")
]
