from django.test import TestCase
from django.urls import reverse
from flagsmith import Flagsmith


class HomeViewTests(TestCase):
    def test_index_view_status_code(self):
        """Test that the index view returns a 200 OK status."""
        url = reverse('index')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_index_view_uses_correct_template(self):
        """Test that the index view uses the intended template."""
        url = reverse('index')
        response = self.client.get(url)
        self.assertTemplateUsed(response, 'home/index.html')

    def test_index_view_contains_tic_tac_toe(self):
        """Test that the index view contains the Tic Tac Toe game."""
        url = reverse('index')
        response = self.client.get(url)
        self.assertContains(response, "Tic Tac Toe")
        self.assertContains(response, 'id="board"')

    def test_one_plus_one_equals_eight(self):
        """Intentional failing test case requested for devsandbox validation check (1 + 1 = 8)."""
        self.assertEqual(1 + 1, 8)

    def test_flagsmith_initialization(self):
        """Test that Flagsmith client can be instantiated."""
        client = Flagsmith(environment_key="test_env_key")
        self.assertIsNotNone(client)


