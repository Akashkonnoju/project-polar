from datetime import timedelta
from django.contrib.auth.models import User
from django.core.cache import cache
from django.utils import timezone
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase, APIClient
from .models import Knowledge

class PortalTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user(username="reader", password="DemoReader!392")
        self.staff = User.objects.create_user(username="editor", password="DemoEditor!392", is_staff=True)
        self.payload = {"title":"Demo ice","description":"Sample record","category":"Ice","author":"Demo author","date":"2026-01-01"}

    def sign_in(self, username, password, client=None):
        return (client or self.client).post("/api/login/", {"username":username,"password":password}, format="json")

    def test_public_content_and_search(self):
        Knowledge.objects.create(**self.payload)
        self.assertEqual(self.client.get("/api/knowledge/").status_code, 200)
        response = self.client.get("/api/search/?q=ice")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["knowledge"]), 1)

    def test_anonymous_write_and_profiles_denied(self):
        self.assertEqual(self.client.post("/api/knowledge/", self.payload, format="json").status_code, 401)
        self.assertEqual(self.client.get("/api/users/").status_code, 401)

    def test_reader_cannot_write_or_view_profiles(self):
        response = self.sign_in("reader","DemoReader!392")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.data["user"]["is_staff"])
        self.client.credentials(HTTP_AUTHORIZATION="Token " + response.data["token"])
        self.assertEqual(self.client.get("/api/me/").status_code, 200)
        self.assertEqual(self.client.post("/api/knowledge/",self.payload,format="json").status_code,403)
        self.assertEqual(self.client.get("/api/users/").status_code,403)

    def test_staff_create_update_delete(self):
        response = self.sign_in("editor","DemoEditor!392")
        self.assertTrue(response.data["user"]["is_staff"])
        self.client.credentials(HTTP_AUTHORIZATION="Token " + response.data["token"])
        response = self.client.post("/api/knowledge/",self.payload,format="json")
        self.assertEqual(response.status_code,201)
        path = "/api/knowledge/%s/" % response.data["id"]
        self.assertEqual(self.client.patch(path,{"title":"Updated"},format="json").status_code,200)
        self.assertEqual(self.client.delete(path).status_code,204)
        self.assertEqual(self.client.get("/api/users/").status_code,200)

    def test_login_rejects_bad_password_and_missing_fields(self):
        self.assertEqual(self.sign_in("reader","wrong").status_code,401)
        self.assertEqual(self.client.post("/api/login/",{},format="json").status_code,400)

    def test_logout_revokes_token(self):
        response = self.sign_in("reader","DemoReader!392")
        self.client.credentials(HTTP_AUTHORIZATION="Token " + response.data["token"])
        self.assertEqual(self.client.post("/api/logout/").status_code,204)
        self.assertEqual(self.client.get("/api/me/").status_code,401)

    def test_login_rotates_previous_token(self):
        first=self.sign_in("reader","DemoReader!392").data["token"]
        second=self.sign_in("reader","DemoReader!392").data["token"]
        self.assertNotEqual(first,second)
        self.client.credentials(HTTP_AUTHORIZATION="Token " + first)
        self.assertEqual(self.client.get("/api/me/").status_code,401)

    def test_expired_token_rejected(self):
        token=self.sign_in("reader","DemoReader!392").data["token"]
        Token.objects.filter(key=token).update(created=timezone.now()-timedelta(hours=9))
        self.client.credentials(HTTP_AUTHORIZATION="Token " + token)
        self.assertEqual(self.client.get("/api/me/").status_code,401)

    def test_registration_password_validation(self):
        weak=self.client.post("/api/register/",{"username":"newperson","email":"new@example.test","password":"123456"},format="json")
        self.assertEqual(weak.status_code,400)
        good=self.client.post("/api/register/",{"username":"newperson","email":"new@example.test","password":"ExampleStrong!542"},format="json")
        self.assertEqual(good.status_code,201)
        user=User.objects.get(username="newperson")
        self.assertTrue(user.check_password("ExampleStrong!542"))
        self.assertFalse(user.is_staff)

    def test_no_unsafe_password_reset(self):
        self.assertEqual(self.client.post("/api/forgot-password/",{"username":"reader","new_password":"new"},format="json").status_code,404)
