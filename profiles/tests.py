from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase
from django.test import override_settings
from django.urls import reverse

from allauth.account.models import EmailAddress, EmailConfirmationHMAC
from recipes.models import Recipe


class ProfilePageTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='profile-user',
            password='password',
            email='profile@example.com',
        )
        self.client.force_login(self.user)

    def test_profile_page_shows_vertical_navigation(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'profile-nav')
        self.assertContains(response, reverse('profile-settings'))
        self.assertContains(response, reverse('home'))

    def test_mobile_header_has_distinct_account_dropdown_id(self):
        response = self.client.get(reverse('profile'))

        self.assertContains(response, 'aria-label="Mobile navigation"')
        self.assertContains(response, 'id="mobile-user-options"')
        self.assertNotContains(response, 'aria-labelledby="mobile-user-options"')
        self.assertContains(response, 'id="user-options"')

    def test_profile_page_shows_all_of_the_users_recipes(self):
        private_recipe = Recipe.objects.create(
            title='Private Recipe',
            slug='private-recipe',
            description='Not public',
            author=self.user,
            status=0,
            is_public=False,
        )
        other_user = get_user_model().objects.create_user(
            username='another-user',
            password='password',
        )
        Recipe.objects.create(
            title='Another User Recipe',
            slug='another-user-recipe',
            description='Not owned by the profile user',
            author=other_user,
            status=1,
        )

        response = self.client.get(reverse('profile'))

        self.assertContains(response, private_recipe.title)
        self.assertContains(response, 'Private')
        self.assertNotContains(response, 'Another User Recipe')

    def test_profile_recipes_are_paginated(self):
        for recipe_number in range(6):
            Recipe.objects.create(
                title=f'Recipe {recipe_number}',
                slug=f'recipe-{recipe_number}',
                description='A profile recipe',
                author=self.user,
                status=1,
                is_public=True,
            )

        first_page = self.client.get(reverse('profile'))
        second_page = self.client.get(reverse('profile'), {'page': '2'})

        self.assertEqual(first_page.context['recipes'].number, 1)
        self.assertEqual(len(first_page.context['recipes']), 5)
        self.assertContains(first_page, '?page=2')
        self.assertEqual(second_page.context['recipes'].number, 2)
        self.assertEqual(len(second_page.context['recipes']), 1)
        self.assertContains(second_page, '?page=1')


class ProfileSettingsTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='profile-user',
            password='Original-Password-927!',
            email='profile@example.com',
        )
        self.client.force_login(self.user)

    def test_settings_page_renders_account_and_delete_fields(self):
        response = self.client.get(reverse('profile-settings'))

        self.assertEqual(response.status_code, 200)
        for field_name in (
            'username',
            'email',
            'new_password',
            'confirm_new_password',
            'current_password',
            'confirm_delete',
        ):
            self.assertContains(response, f'name="{field_name}"')
        self.assertContains(response, 'Update information')
        self.assertContains(response, 'Delete account')

    @override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
    def test_email_change_waits_for_verification_and_blank_password_is_unchanged(self):
        response = self.client.post(
            reverse('profile-settings'),
            {
                'username': 'updated-user',
                'email': 'updated@example.com',
                'new_password': '',
                'confirm_new_password': '',
            },
        )

        self.user.refresh_from_db()
        pending_email = EmailAddress.objects.get_new(self.user)

        self.assertRedirects(response, reverse('profile-settings'))
        self.assertEqual(self.user.username, 'updated-user')
        self.assertEqual(self.user.email, 'profile@example.com')
        self.assertTrue(self.user.check_password('Original-Password-927!'))
        self.assertEqual(pending_email.email, 'updated@example.com')
        self.assertFalse(pending_email.verified)
        self.assertEqual(len(mail.outbox), 1)

    def test_new_password_is_updated_and_session_remains_authenticated(self):
        response = self.client.post(
            reverse('profile-settings'),
            {
                'username': self.user.username,
                'email': self.user.email,
                'new_password': 'A-Very-Different-Password-827!',
                'confirm_new_password': 'A-Very-Different-Password-827!',
            },
        )

        self.user.refresh_from_db()
        self.assertRedirects(response, reverse('profile-settings'))
        self.assertTrue(self.user.check_password('A-Very-Different-Password-827!'))
        self.assertEqual(self.client.get(reverse('profile-settings')).status_code, 200)

    def test_account_deletion_requires_correct_password_and_confirmation(self):
        recipe = Recipe.objects.create(
            title='Owned recipe',
            slug='owned-recipe',
            description='Will be removed with the account',
            author=self.user,
        )

        response = self.client.post(
            reverse('profile-settings'),
            {
                'delete_account': '1',
                'current_password': 'wrong-password',
                'confirm_delete': 'on',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(get_user_model().objects.filter(pk=self.user.pk).exists())
        self.assertTrue(Recipe.objects.filter(pk=recipe.pk).exists())

        response = self.client.post(
            reverse('profile-settings'),
            {
                'delete_account': '1',
                'current_password': 'Original-Password-927!',
                'confirm_delete': 'on',
            },
        )

        self.assertRedirects(response, reverse('home'))
        self.assertFalse(get_user_model().objects.filter(pk=self.user.pk).exists())
        self.assertFalse(Recipe.objects.filter(pk=recipe.pk).exists())


class AllauthTemplateTests(TestCase):
    def test_shared_header_search_button_has_accessible_name_without_icon_kit(self):
        response = self.client.get(reverse('home'))

        self.assertContains(response, 'aria-label="Search recipes"')
        self.assertNotContains(response, 'kit.fontawesome.com')

    def test_login_and_signup_use_the_site_layout(self):
        for route_name in ('account_login', 'account_signup'):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'auth-card')
                self.assertContains(response, 'My Cook Book')
                self.assertNotContains(response, 'Menu:')

    def test_verification_sent_page_uses_the_site_layout(self):
        response = self.client.get(reverse('account_email_verification_sent'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'auth-card')
        self.assertContains(response, 'Verify Your Email Address')
        self.assertContains(response, 'Follow the link provided')
        self.assertNotContains(response, 'Menu:')

    def test_email_confirmation_page_uses_the_site_layout(self):
        user = get_user_model().objects.create_user(
            username='email-confirm-user',
            email='email-confirm@example.com',
            password='password',
        )
        email_address = EmailAddress.objects.create(
            user=user,
            email=user.email,
            primary=True,
        )
        key = EmailConfirmationHMAC(email_address).key

        response = self.client.get(
            reverse('account_confirm_email', args=[key])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'auth-card')
        self.assertContains(response, 'Confirm Email Address')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, 'email-confirm@example.com')
        self.assertContains(response, 'Confirm')
        self.assertNotContains(response, 'Menu:')

    @override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
    def test_signup_sends_mandatory_email_verification(self):
        response = self.client.post(
            reverse('account_signup'),
            {
                'username': 'new-signup-user',
                'email': 'new-signup@example.com',
                'email2': 'new-signup@example.com',
                'password1': 'Safe-Test-Password-928!',
                'password2': 'Safe-Test-Password-928!',
            },
        )

        user = get_user_model().objects.get(username='new-signup-user')
        email_address = EmailAddress.objects.get(user=user)

        self.assertEqual(response.status_code, 302)
        self.assertFalse(email_address.verified)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('new-signup@example.com', mail.outbox[0].to)

    def test_logout_uses_the_site_layout_and_post_form(self):
        user = get_user_model().objects.create_user(
            username='logout-user',
            password='password',
        )
        self.client.force_login(user)

        response = self.client.get(reverse('account_logout'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'auth-card')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, 'Sign Out')
        self.assertNotContains(response, 'Menu:')
