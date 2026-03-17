from django.urls import path
from . import views

urlpatterns = [
    #add Task
    path('addTask', views.addTask, name='addTask'),

    #Mark as Done
    path('mark_as_done/<int:pk>/', views.mark_as_done, name='mark_as_done'),

    #Mark as Undone
    path('mark_as_undone/<int:pk>/', views.mark_as_undone, name='mark_as_undone'),

    #EDIT Feature
    path('Edit_task/<int:pk>/', views.Edit_task, name='Edit_task'),

    #Delete task
    path('delete_task/<int:pk>/', views.delete_task, name='delete_task')
]
