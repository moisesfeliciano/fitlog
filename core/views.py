#from django.shortcuts import render

from django.views.generic import TemplateView

class IndexView(TemplateView):
    template_name = 'index.html'

class Blogview(TemplateView):
    template_name = 'blog.html'
    