from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from . models import Category, Course , Lesson, Material, Enrollment, QuestionAnswer
from . serializers import CategorySerializer, CourseSerializer, LessonSerializer, MaterialSerializer, EnrollmentSerializer, QuestionAnswerSerializer
@api_view(['GET', 'POST'])

@permission_classes([IsAuthenticated])
def category_list_create(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        if request.user.role != 'admin':
            return Response({'detail' : 'only admin can Create'}, status = 403)
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)



@api_view(['GET', 'POST'])

@permission_classes([IsAuthenticated])
def course_list_create(request):
    if request.method == 'GET':

        if request.user.role in ['admin', 'student']:
            course = Course.objects.all()
        elif request.user.role == 'teacher':
            coures = Course.objects.filter(instructor_id=request.user)
        else:
            return Response({'details' : 'Unauthorized role'},status=403)
        serializer = CourseSerializer(coures, many = True)
        return Response(serializer.data)

    elif request.method == 'POST':
        if request.user.role != 'admin':
            return Response({'detail' : 'only Teachers can Create Courses'}, status = 403)
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(teacher=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)



@api_view(['GET', 'PUT','DELETE'])
@permission_classes([IsAuthenticated])
def course_detail(request, pk):
    try:
        course = Course.objects.get(pk)
    except Course.DoesNotExist:
        return Response({'detail' : 'Course Not found'},)
    if request.method == 'GET':
        if request.user.role == 'admin' or request.user.role == 'teacher':
            serializer= CourseSerializer(course)
            return Response(serializer.data)
        return Response({'detail' : 'Permission Denined!'}, status=403)
    
    elif request.method =="PUT":
        if request.user.role != 'teacher' and request.user != course.instructor_id:
            return Response({'detail' : 'Only Course teacher can update this course',}, status=403)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save(instructor_id = request.user)
            return Response (serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method =="DETETE":
        if request.user.role != 'teacher' and request.user != course.instructor_id:
            return Response({'detail' : 'Only Course teacher can Delete this course',}, status=403)

        course.delete()
        return Response({'detail' : " course deleted"}, status=status.HTTP_204_NO_CONTENT)
        

@api_view(['GET', 'POST'])

@permission_classes([IsAuthenticated])
def lesson_list_create(request):
    if request.method == 'GET':
        categories = Lesson.objects.all()
        serializer = LessonSerializer(categories, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = LessonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)



@api_view(['GET', 'POST'])

@permission_classes([IsAuthenticated])
def Meterial_list_create(request):
    if request.method == 'GET':
        categories = Material.objects.all()
        serializer = MaterialSerializer(categories, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = MaterialSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET', 'POST'])

@permission_classes([IsAuthenticated])
def enrollment_list_create(request):
    if request.method == 'GET':
        categories = Enrollment.objects.all()
        serializer = EnrollmentSerializer(categories, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = EnrollmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET', 'POST'])

@permission_classes([IsAuthenticated])
def questionanswer_list_create(request):
    if request.method == 'GET':
        categories = QuestionAnswer.objects.all()
        serializer = QuestionAnswerSerializer(categories, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = QuestionAnswerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)

