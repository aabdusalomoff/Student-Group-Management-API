from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import GroupSerializer, StudentSerializer
from .models import Student, Group


class GroupListAPIView(APIView):
    def get(self, request):
        groups = Group.objects.all()
        serializer = GroupSerializer(groups, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = GroupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    

class GroupDetailAPIView(APIView):
    def get(self, request, pk):
        group = Group.objects.get(id=pk)
        serializer = GroupSerializer(group)
        return Response(serializer.data)
    
    def put(self, request, pk):
        group = Group.objects.get(id=pk)
        serializer = GroupSerializer(group, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    def delete(self, request, pk):
        group = Group.objects.get(id=pk)
        group.delete()
        return Response(status=204)
    

class StudentListAPIView(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    

class StudentDetailAPIView(APIView):
    def get(self, request, pk):
        student = Student.objects.get(id=pk)
        serializer = StudentSerializer(student)
        return Response(serializer.data)
    
    def put(self, request, pk):
        student = Student.objects.get(id=pk)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    def delete(self, request, pk):
        student = Student.objects.get(id=pk)
        student.delete()
        return Response(status=204)


class AssignGroupAPIView(APIView):
    def patch(self, request):
        student_id = request.data.get("student_id")
        group_ids = request.data.get("group_ids")

        student = Student.objects.get(id=student_id)
        student.groups.set(group_ids)

        return Response({"message": "Student gr-ga birikttirildi"})

        
        

        
