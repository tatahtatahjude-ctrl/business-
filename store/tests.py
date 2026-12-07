from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Order, SavedItem


User = get_user_model()


class StoreViewsTests(TestCase):
    def test_homepage_renders_product_catalog(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["products"]), 8)
        self.assertContains(response, "Birthday cake")

    def test_auth_pages_render(self):
        self.assertEqual(self.client.get(reverse("register")).status_code, 200)
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)

    def test_registration_creates_hashed_user_and_default_saved_items(self):
        response = self.client.post(
            reverse("register"),
            {
                "name": "Mealz Customer",
                "email": "CUSTOMER@example.com",
                "password1": "A-strong-password-123",
                "password2": "A-strong-password-123",
                "accept_terms": "on",
            },
        )

        self.assertRedirects(response, reverse("account"))
        user = User.objects.get(username="customer@example.com")
        self.assertTrue(user.check_password("A-strong-password-123"))
        self.assertEqual(SavedItem.objects.filter(user=user).count(), 2)

    def test_order_from_guest_is_saved_after_sign_in(self):
        user = User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="valid-password-123",
        )
        self.client.post(
            reverse("create_order", args=["birthday-cake"]),
        )
        response = self.client.post(
            reverse("login"),
            {"username": user.email, "password": "valid-password-123"},
        )

        self.assertRedirects(response, reverse("account"))
        self.assertEqual(Order.objects.filter(user=user).count(), 1)

    def test_order_requires_post_and_is_account_scoped(self):
        user = User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="valid-password-123",
        )
        self.client.force_login(user)

        response = self.client.get(
            reverse("create_order", args=["birthday-cake"]),
        )

        self.assertEqual(response.status_code, 405)
        self.assertFalse(Order.objects.exists())

    def test_dashboard_redirects_guests_to_login(self):
        response = self.client.get(reverse("account"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('account')}",
        )

    def test_clearing_order_history_only_deletes_current_users_orders(self):
        first_user = User.objects.create_user(
            username="first@example.com",
            email="first@example.com",
            password="valid-password-123",
        )
        second_user = User.objects.create_user(
            username="second@example.com",
            email="second@example.com",
            password="valid-password-123",
        )
        Order.objects.create(
            user=first_user,
            name="Cake",
            price="18000 FCFA",
            image="Birthdaycake.jpeg",
        )
        other_order = Order.objects.create(
            user=second_user,
            name="Fish pie",
            price="500 FCFA",
            image="Fishpie.jpeg",
        )
        self.client.force_login(first_user)

        response = self.client.post(reverse("clear_orders"))

        self.assertRedirects(
            response,
            reverse("dashboard", kwargs={"section": "orders"}),
        )
        self.assertEqual(list(Order.objects.values_list("pk", flat=True)), [other_order.pk])
