"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from paginas_de_inicio import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.v_paginadeinicio, name='paginainicial'),
    path('registro/',views.v_paginaderegistro, name='paginaregistrar'),
    path('tareas/', views.v_tareas, name='tareas'),
    path('tareas_completadas/', views.v_tareas_completadas, name='tareas_completadas'),
    path('tareas/crear/', views.v_crear_tarea, name='crear_tarea'),
    path('tareas/<int:task_id>/', views.v_detalle_tarea, name='detalle_tarea'),
    path('tareas/<int:task_id>/completar/', views.v_completar_tarea, name='completar_tarea'),
    path('tareas/<int:task_id>/eliminar/', views.v_eliminar_tarea, name='eliminar_tarea'),
    path('cerrarsesion/', views.v_cerrarsesion, name= 'cerrarsesion'),
    path('iniciarsesion/', views.v_iniciarsesion, name= 'iniciarsesion'),
]
