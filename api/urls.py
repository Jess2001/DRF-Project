from django.urls import path
from .import views 

urlpatterns =[
    #FUNCTION BASED VIEWS
    path('students/',views.studentsView),
    path('get_student/<int:pk>/', views.studentDetailView),

    #CLASS BASED VIEWS
    path('teachers/', views.Teachers.as_view()),
    path('teachers/<int:pk>/', views.TeachersDetail.as_view()),
    
]