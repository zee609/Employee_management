from unittest.mock import patch

from django.test import RequestFactory, SimpleTestCase, override_settings
from django.urls import reverse

from .views import login, logout, register


class RegisterViewTests(SimpleTestCase):
    @patch("employee.views.Employee.objects.select_related")
    def test_home_is_public(self, select_related):
        select_related.return_value.order_by.return_value = []

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Employees")

    def test_get_renders_registration_page(self):
        response = register(RequestFactory().get("/register"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create an account")

    def test_login_get_renders_bootstrap_login_form(self):
        response = login(RequestFactory().get("/login"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sign in")
        self.assertContains(response, "form-control")

    @patch("employee.views.auth_login")
    @patch("employee.views.AuthenticationForm")
    def test_login_redirects_to_safe_next_url(self, authentication_form, auth_login):
        authentication_form.return_value.fields = {}
        authentication_form.return_value.is_valid.return_value = True
        authentication_form.return_value.get_user.return_value = object()
        request = RequestFactory().post("/login", {"next": "/all_add_emp/"})

        response = login(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/all_add_emp/")
        auth_login.assert_called_once_with(request, authentication_form.return_value.get_user.return_value)

    @patch("employee.views.auth_login")
    @patch("employee.views.AuthenticationForm")
    def test_login_rejects_external_next_url(self, authentication_form, auth_login):
        authentication_form.return_value.fields = {}
        authentication_form.return_value.is_valid.return_value = True
        authentication_form.return_value.get_user.return_value = object()
        request = RequestFactory().post("/login", {"next": "https://example.com/"})

        response = login(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], reverse("home"))

    @patch("employee.views.auth_logout")
    def test_logout_clears_session_and_redirects_to_login(self, auth_logout):
        request = RequestFactory().get("/logout")

        response = logout(request)

        auth_logout.assert_called_once_with(request)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], reverse("login"))

