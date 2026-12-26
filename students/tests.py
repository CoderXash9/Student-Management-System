from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APIClient, APITestCase

from .models import Course, Enrollment, Student


class StudentManagementAPITests(APITestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="api-tester",
            password="Strong-test-password-123",
        )

        token_response = self.client.post(
            "/api/token/",
            {"username": "api-tester", "password": "Strong-test-password-123"},
            format="json",
        )
        self.assertEqual(token_response.status_code, status.HTTP_200_OK)
        self.assertIn("access", token_response.data)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token_response.data['access']}"
        )

    def student_payload(self, **overrides):
        payload = {
            "first_name": "Asha",
            "last_name": "Sharma",
            "email": "asha@example.com",
            "phone": "9876543210",
            "date_of_birth": "2004-05-12",
            "gender": "Female",
            "address": "Jaipur, Rajasthan",
        }
        payload.update(overrides)
        return payload

    def course_payload(self, **overrides):
        payload = {
            "course_name": "Computer Networks",
            "course_code": "CS301",
            "description": "Networking fundamentals",
            "credits": 4,
        }
        payload.update(overrides)
        return payload

    def test_student_course_and_enrollment_endpoints_require_authentication(self):
        anonymous = APIClient()
        for url in (
            "/api/students/",
            "/api/courses/",
            "/api/enrollments/",
        ):
            with self.subTest(url=url):
                response = anonymous.get(url)
                self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_jwt_user_can_create_student_course_and_enrollment(self):
        student_response = self.client.post(
            "/api/students/", self.student_payload(), format="json"
        )
        self.assertEqual(student_response.status_code, status.HTTP_201_CREATED)

        course_response = self.client.post(
            "/api/courses/", self.course_payload(), format="json"
        )
        self.assertEqual(course_response.status_code, status.HTTP_201_CREATED)

        enrollment_response = self.client.post(
            "/api/enrollments/",
            {
                "student": student_response.data["id"],
                "course": course_response.data["id"],
                "status": "Active",
            },
            format="json",
        )
        self.assertEqual(enrollment_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Enrollment.objects.count(), 1)

    def test_student_phone_must_contain_exactly_ten_ascii_digits(self):
        response = self.client.post(
            "/api/students/",
            self.student_payload(phone="abcdefghij"),
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("phone", response.data)

    def test_student_phone_rejects_short_numbers(self):
        response = self.client.post(
            "/api/students/",
            self.student_payload(phone="98765"),
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_student_email_is_rejected(self):
        Student.objects.create(**self.student_payload())
        response = self.client.post(
            "/api/students/",
            self.student_payload(first_name="Another"),
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_course_code_is_rejected(self):
        Course.objects.create(**self.course_payload())
        response = self.client.post(
            "/api/courses/",
            self.course_payload(course_name="Different Course"),
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_student_course_enrollment_is_rejected(self):
        student = Student.objects.create(**self.student_payload())
        course = Course.objects.create(**self.course_payload())
        Enrollment.objects.create(student=student, course=course)

        response = self.client.post(
            "/api/enrollments/",
            {"student": student.pk, "course": course.pk, "status": "Active"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Enrollment.objects.count(), 1)

    def test_student_search_and_gender_filter(self):
        Student.objects.create(**self.student_payload())
        response = self.client.get("/api/students/?search=Asha&gender=Female")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
