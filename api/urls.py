from django.urls import path
from . import views

urlpatterns = [
    path("students/", views.StudentListCreateView.as_view()),
    path("students/<int:pk>/", views.StudentDetailView.as_view()),
    path("students/<int:student_id>/courses/", views.StudentCoursesView.as_view()),
    path("students/<int:student_id>/performance/", views.StudentPerformanceView.as_view()),

    path("teachers/", views.TeacherListCreateView.as_view()),
    path("teachers/<int:pk>/", views.TeacherDetailView.as_view()),
    path("teachers/<int:teacher_id>/courses/", views.TeacherCoursesView.as_view()),

    path("departments/", views.DepartmentListCreateView.as_view()),
    path("departments/<int:pk>/", views.DepartmentDetailView.as_view()),
    path("departments/<int:department_id>/teachers/", views.DepartmentTeachersView.as_view()),

    path("courses/", views.CourseListCreateView.as_view()),
    path("courses/<int:pk>/", views.CourseDetailView.as_view()),
    path("courses/<int:course_id>/students/", views.CourseStudentsView.as_view()),

    path("enrollments/", views.EnrollmentListCreateView.as_view()),
    path("enrollments/<int:pk>/", views.EnrollmentDetailView.as_view()),
]
