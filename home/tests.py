from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from recipes.models import Recipe


class HomeAccessibilityTests(TestCase):
    def test_homepage_uses_a_page_heading_and_sequential_recipe_headings(self):
        author = User.objects.create_user(username='home-test-author')
        Recipe.objects.create(
            title='A public recipe',
            slug='a-public-recipe',
            description='A public recipe for heading checks.',
            author=author,
            is_public=True,
            status=1,
        )

        response = self.client.get(reverse('home'))

        self.assertContains(response, '<h1 class="h3 text-black">')
        self.assertContains(response, '<h2 class="h5 card-title">')
