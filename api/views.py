from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Student, Teacher, Department, Course, Enrollment
from .serializers import (
    StudentSerializer, TeacherSerializer, DepartmentSerializer,
    CourseSerializer, EnrollmentSerializer,
)


class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentCoursesView(generics.ListAPIView):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(
            student_id=self.kwargs["student_id"]
        ).select_related("student", "course")


class StudentPerformanceView(APIView):
    def get(self, request, student_id):
        enrollments = Enrollment.objects.filter(
            student_id=student_id
        ).select_related("course")
        data = [{
            "course": item.course.name,
            "grade": item.grade,
            "status": item.status,
            "enrollment_date": item.enrollment_date,
        } for item in enrollments]
        return Response(data)


class TeacherListCreateView(generics.ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class TeacherDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class TeacherCoursesView(generics.ListAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        return Course.objects.filter(teacher_id=self.kwargs["teacher_id"])


class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class DepartmentTeachersView(generics.ListAPIView):
    serializer_class = TeacherSerializer

    def get_queryset(self):
        return Teacher.objects.filter(
            department_id=self.kwargs["department_id"]
        )


class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.select_related("teacher", "department").all()
    serializer_class = CourseSerializer
    filterset_fields = ["department"]
    search_fields = ["name"]


class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class CourseStudentsView(generics.ListAPIView):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(
            course_id=self.kwargs["course_id"]
        ).select_related("student", "course")


class EnrollmentListCreateView(generics.ListCreateAPIView):
    queryset = Enrollment.objects.select_related("student", "course").all()
    serializer_class = EnrollmentSerializer


class EnrollmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
