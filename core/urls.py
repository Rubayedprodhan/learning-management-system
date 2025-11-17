from django.urls import path
from . import views
urlpatterns = [
    path('categories/',views.category_list_create, name='category_list_create'),
    path('courses/',views.course_list_create, name='course_list_create'),
    path('courses/<int:pk>/',views.course_detail, name='course_detail'),
    path('lessons/',views.lesson_list_create, name='lesson_list_create'),
    path('meterials/',views.Meterial_list_create, name='Meterial_list_create'),
    path('enrollment/',views.enrollment_list_create, name='enrollment_list_create'),
    path('questions/',views.questionanswer_list_create, name='questionanswer_list_create'),
]