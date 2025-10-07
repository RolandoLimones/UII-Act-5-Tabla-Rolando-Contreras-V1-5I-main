from django.shortcuts import render

from .models import Proveedor
# Create your views here.
def index(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'index.html',{'proveedores': proveedores})