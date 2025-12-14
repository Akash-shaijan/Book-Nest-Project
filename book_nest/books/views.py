from django.shortcuts import render

# Create your views here.

from django.views import View

class HomeView(View):
    
    template='books/home.html'
    
    def get(self,request,*args,**kwargs):
        
        return render(request,self.template)