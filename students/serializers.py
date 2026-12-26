from rest_framework import serializers

from .models import Student, Course, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

    def validate_phone(self, value):
        if len(value) != 10 or not value.isascii() or not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain exactly 10 digits."
            )
        return value


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"

    def validate_credits(self, value):
        if value < 1:
            raise serializers.ValidationError("Credits must be at least 1.")
        return value


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = "__all__"

    def validate(self, attrs):
        student = attrs.get("student", getattr(self.instance, "student", None))
        course = attrs.get("course", getattr(self.instance, "course", None))

        duplicates = Enrollment.objects.filter(student=student, course=course)
        if self.instance is not None:
            duplicates = duplicates.exclude(pk=self.instance.pk)

        if student is not None and course is not None and duplicates.exists():
            raise serializers.ValidationError(
                "This student is already enrolled in this course."
            )
        return attrs
