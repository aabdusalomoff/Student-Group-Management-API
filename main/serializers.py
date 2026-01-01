from rest_framework import serializers
from .models import Group, Student


class GroupSerializer(serializers.ModelSerializer):
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = Group
        fields = ['id', 'name', 'start_date', 'student_count']
    
    def get_student_count(self, obj):
        return obj.student_set.count()
    

class StudentSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    group_names = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'full_name', 'age', 'email', 'joined_at', 'groups', 'group_names']

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    
    def get_group_names(self, obj):
        names = []
        for group in obj.groups.all():
            names.append(group.name)
        return names
    
    def validate_age(self, age):
        if age < 10:
            raise serializers.ValidationError("Yosh 10 dan kichik bulmasligi kerak!")
        return age

