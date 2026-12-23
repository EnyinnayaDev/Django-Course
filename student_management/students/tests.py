from django.test import TestCase
from rest_framework.test import APITestCase
from students.models import Student
from students.serializers import StudentSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class StudentAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_superuser(
            username='testuser',
            email='test@example.com',
            password='testpassword123'
        )
        
        self.student = Student.objects.create(
            first_name="Ada",
            last_name="Okafor",
            email="ada@example.com",
            age=22,
            level=300,
            is_active=True,
            created_by=self.user
        )
        
        self.client.force_authenticate(user=self.user)
        

    def test_student_list(self):
        response = self.client.get('/viewsets/students/')

        self.assertEqual(response.status_code, 200)
    
    def test_student_detail(self):
        response = self.client.get(f'/viewsets/students/{self.student.id}/')
        
        self.assertEqual(response.status_code, 200)
        
    def test_student_create(self):
        data = {
            "first_name":"Paschal",
            "last_name":"Mary",
            "email":"paschal@example.com",
            "age":18,
            "level":300
        }

        response = self.client.post('/viewsets/students/', data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Student.objects.count(), 2)
        self.assertEqual(response.data["email"], "paschal@example.com")
        
    def test_student_creation_invalid_data(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "invalid-email",
            "age": 24,
            "level": 300
        }

        response = self.client.post(
            '/viewsets/students/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(Student.objects.count(), 1)
        
    def test_student_update(self):
        data = {
            "age": 25
        }

        response = self.client.patch(
            f'/viewsets/students/{self.student.id}/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['age'], 25)
        
    def test_student_delete(self):
        response = self.client.delete(
            f'/viewsets/students/{self.student.id}/'
        )

        self.assertEqual(response.status_code, 204)
        self.assertEqual(Student.objects.count(), 0)
        
    def test_regular_user_cannot_delete_student(self):
        regular_user = User.objects.create_user(
            username='regularuser',
            password='testpassword123'
        )

        self.client.force_authenticate(user=regular_user)

        response = self.client.delete(
            f'/viewsets/students/{self.student.id}/'
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(Student.objects.count(), 1)
        
    def test_user_cannot_update_another_users_student(self):
        user_a = User.objects.create_user(
            username='user_a',
            password='testpassword123'
        )
        user_b = User.objects.create_user(
            username='user_b',
            password='testpassword123'
        )
        
        student = Student.objects.create(
            first_name="Joseph",
            last_name="MaRy",
            email="jaya@example.com",
            age=22,
            level=300,
            created_by=user_a
        )
        
        self.client.force_authenticate(user=user_b)
        
        data = {
                "age": 25
            }
        
        response = self.client.patch(
            f'/viewsets/students/{self.student.id}/',
            data,
            format='json'
        )
        
        self.assertEqual(response.status_code, 403)
        self.assertEqual(student.age, 22)
        
    def test_student_put(self):
        data = {
            "first_name": "Ada",
            "last_name": "Johnson",
            "email": "ada.johnson@example.com",
            "age": 25,
            "level": 400
        }
        
        response = self.client.put(f'/viewsets/students/{self.student.id}/', data, format='json')
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['age'], 25)
        self.assertEqual(response.data['level'], 400)
        
    def test_anonymous_user_cannot_create_student(self):
        self.client.force_authenticate(user=None)

        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "age": 24,
            "level": 300
        }

        response = self.client.post(
            '/viewsets/students/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, 401)
        self.assertEqual(Student.objects.count(), 1)
        
    def test_anonymous_user_cannot_update_student(self):
        self.client.force_authenticate(user=None)

        data = {
            "age": 25
        }

        response = self.client.patch(
            f'/viewsets/students/{self.student.id}/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, 401)

        self.student.refresh_from_db()
        self.assertEqual(self.student.age, 22)
        
    def test_user_can_update_own_student(self):
        user_a = User.objects.create_user(
                username='user_a',
                password='testpassword123'
            )
            
        student = Student.objects.create(
            first_name="Joseph",
            last_name="MaRy",
            email="jaya@example.com",
            age=22,
            level=300,
            created_by=user_a
        )
        
        self.client.force_authenticate(user=user_a)
        
        data = {
                "age": 25
            }
        
        response = self.client.patch(
            f'/viewsets/students/{student.id}/',
            data,
            format='json'
        )
        
        self.assertEqual(response.status_code, 200)
        student.refresh_from_db()
        self.assertEqual(student.age, 25)
        
    def test_filter_students_by_level(self):
        student = Student.objects.create(
            first_name="Joseph",
            last_name="MaRy",
            email="jaya@example.com",
            age=22,
            level=400
        )
        
        response = self.client.get('/viewsets/students/?level=400')
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            all(student['level'] == 400 for student in response.data['results']))
        
    def test_filter_students_by_active_status(self):
        student = Student.objects.create(
            first_name="Joseph",
            last_name="MaRy",
            email="jaya@example.com",
            age=22,
            level=400,
            is_active=False
        )
                
        response = self.client.get('/viewsets/students/?is_active=false')
        print(response.data)
                
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            all(not s['is_active'] for s in response.data['results']))
        
    def test_search_students_by_first_name(self):
        student = Student.objects.create(
            first_name="Joseph",
            last_name="Mary",
            email="joseph@example.com",
            age=22,
            level=400
        )

        response = self.client.get('/viewsets/students/?search=Joseph')

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            all(
                'joseph' in s['first_name'].lower()
                for s in response.data['results']
            )
        )

    def test_student_pagination(self):
        for i in range(15):
            Student.objects.create(
                first_name=f"Student{i}",
                last_name="Test",
                email=f"student{i}@example.com",
                age=20,
                level=300
            )

        response = self.client.get('/viewsets/students/?page=1')

        self.assertEqual(response.status_code, 200)
        self.assertIn('previous', response.data)
        self.assertIn('next', response.data)
        self.assertIn('results', response.data)
        self.assertTrue(len(response.data['results']) > 0)
        
        
        
class StudentSerializerTest(TestCase):
    def test_valid_student_data(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "age": 24,
            "level": 300
        }

        serializer = StudentSerializer(data=data)

        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['first_name'], 'John')
        self.assertEqual(serializer.validated_data['age'], 24)
        
    def test_invalid_student_email(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "invalid-email",
            "age": 24,
            "level": 300
        }

        serializer = StudentSerializer(data=data)

        self.assertFalse(serializer.is_valid())
        self.assertIn('email', serializer.errors)
        
    def test_invalid_student_age(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "age": 150,
            "level": 300
        }

        serializer = StudentSerializer(data=data)

        self.assertFalse(serializer.is_valid())
        self.assertIn('age', serializer.errors)
        
    def test_invalid_student_name(self):
        data = {
            "first_name": "John123",
            "last_name": "Doe",
            "email": "john@example.com",
            "age": 24,
            "level": 300
        }

        serializer = StudentSerializer(data=data)

        self.assertFalse(serializer.is_valid())
        self.assertIn('first_name', serializer.errors)
# Create your tests here.
