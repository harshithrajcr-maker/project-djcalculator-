from django.shortcuts import render

# Create your views here.


from django.views.generic import View

from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt

from django.utils.decorators import method_decorator

from json import loads


@method_decorator(csrf_exempt,name="dispatch")
class AdditionView(View):
    
    def post (self,request,*args,**kwargs):

        data =loads(request.body)

        n1 = data.get("num1")
        n2 = data.get("num2")

        result = n1+n2

        output = {"Addition result":result}

        return JsonResponse(output)

@method_decorator(csrf_exempt,name="dispatch")
class MultiplicationView(View):
     
    
     def post(self,request,*args,**kwargs):

        data =loads(request.body)

        n1 =data.get("num1")
        n2 =data.get("num2")

        result =n1*n2

        output ={"multiplication result":result}

        return JsonResponse(output)

@method_decorator(csrf_exempt,name="dispatch")
class SubstractionView(View):

     def post(self,request,*args,**kwargs):

        data =loads(request.body)

        n1 =data.get("num1")
        n2 =data.get("num2")

        result =n1-n2

        output ={"substraction result":result}

        return JsonResponse(output)
     

@method_decorator(csrf_exempt,name="dispatch")
class DivisionView(View):
    
    def post(self,request,*args,**kwargs):

        data =loads(request.body)

        n1 =data.get("num1")
        n2 =data.get("num2")

        result =n1/n2

        output ={"Division result":result}

        return JsonResponse(output)
    
@method_decorator(csrf_exempt,name="dispatch")
class CubeView(View):
    
    def post(self,request,*args,**kwargs):

        data =loads(request.body)

        n =data.get("num")

        result =n**3

        output ={"Cube result":result}

        return JsonResponse(output)
    
@method_decorator(csrf_exempt,name="dispatch")
class FactorialView(View):
    
    def post(self,request,*args,**kwargs):

        data =loads(request.body)

        result = 1


        n =data.get("num")

        for i in range(1, n + 1):
            
            result *= i

        output ={"factorial result":result}

        return JsonResponse(output)