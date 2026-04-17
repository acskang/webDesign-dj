from django.test import TestCase


class DashboardViewTests(TestCase):
    def test_dashboard_renders_default_view(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Payment Approval")
        self.assertContains(response, "Computer maintenance expense payment request for the IT team")

    def test_theme_query_sets_cookie_and_renders_dark_shell(self):
        response = self.client.get("/", {"theme": "dark"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.cookies["dashboard_theme"].value, "dark")
        self.assertContains(response, "bg-slate-950 text-slate-100")

    def test_selected_query_updates_information_panel(self):
        response = self.client.get("/", {"selected": 1})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Google Cloud Korea LLC")
