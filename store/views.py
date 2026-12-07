from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .catalog import DEFAULT_SAVED_ITEMS, HERO_SLIDES, PRODUCTS, PRODUCTS_BY_SLUG
from .forms import LoginForm, RegistrationForm, SettingsForm, add_form_control_classes
from .models import Order, SavedItem


User = get_user_model()
PENDING_ORDER_SESSION_KEY = "amazing_mealz_pending_order"
DASHBOARD_SECTIONS = {"overview", "orders", "saved", "settings"}


def home(request):
    return render(
        request,
        "store/home.html",
        {
            "products": PRODUCTS,
            "hero_slides": HERO_SLIDES,
        },
    )


def _create_order(user, slug):
    product = PRODUCTS_BY_SLUG.get(slug)
    if product is None:
        return False
    Order.objects.create(
        user=user,
        name=product["name"],
        price=product["price"],
        image=product["image"],
    )
    return True


def _complete_pending_order(request, user):
    slug = request.session.pop(PENDING_ORDER_SESSION_KEY, None)
    if slug and _create_order(user, slug):
        messages.success(request, "Your order has been received.")


def register(request):
    if request.user.is_authenticated:
        return redirect("account")
    form = RegistrationForm(
        request.POST if request.method == "POST" else None
    )
    add_form_control_classes(form)
    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]
        user = User.objects.create_user(
            username=email,
            email=email,
            first_name=form.cleaned_data["name"].strip(),
            password=form.cleaned_data["password1"],
        )
        for item in DEFAULT_SAVED_ITEMS:
            SavedItem.objects.create(user=user, **item)
        login(request, user)
        _complete_pending_order(request, user)
        messages.success(request, "Welcome to Amazing Mealz.")
        return redirect("account")
    return render(
        request,
        "store/auth.html",
        {"form": form, "register": True},
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect("account")
    form = LoginForm(
        request,
        data=request.POST if request.method == "POST" else None,
    )
    add_form_control_classes(form)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        _complete_pending_order(request, request.user)
        return redirect("account")
    return render(
        request,
        "store/auth.html",
        {"form": form, "register": False},
    )


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been signed out.")
    return redirect("home")


@require_POST
def create_order(request, slug):
    if slug not in PRODUCTS_BY_SLUG:
        raise Http404("Product not found.")
    if not request.user.is_authenticated:
        request.session[PENDING_ORDER_SESSION_KEY] = slug
        return redirect("login")
    _create_order(request.user, slug)
    messages.success(request, "Your order has been received.")
    return redirect("dashboard", section="orders")


@login_required
def account(request):
    return _dashboard(request, "overview")


@login_required
def dashboard(request, section):
    if section not in DASHBOARD_SECTIONS:
        raise Http404("Dashboard section not found.")
    return _dashboard(request, section)


def _dashboard(request, section):
    orders = Order.objects.filter(user=request.user)
    saved_items = SavedItem.objects.filter(user=request.user)
    form = None

    if section == "settings":
        form = SettingsForm(
            request.POST if request.method == "POST" else None,
            initial={"name": request.user.first_name},
        )
        add_form_control_classes(form)
        if request.method == "POST" and form.is_valid():
            request.user.first_name = form.cleaned_data["name"].strip()
            request.user.save(update_fields=["first_name"])
            messages.success(request, "Your account details have been saved.")
            return redirect("dashboard", section="settings")

    return render(
        request,
        "store/dashboard.html",
        {
            "section": section,
            "orders": orders,
            "recent_orders": orders[:3],
            "saved_items": saved_items,
            "form": form,
            "dashboard": True,
        },
    )


@login_required
@require_POST
def clear_orders(request):
    Order.objects.filter(user=request.user).delete()
    messages.success(request, "Your order history has been cleared.")
    return redirect("dashboard", section="orders")
