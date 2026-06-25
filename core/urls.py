from django.urls import path

from .views import IndexView, Blogview


urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('blog/', Blogview.as_view(), name='blog'),

]