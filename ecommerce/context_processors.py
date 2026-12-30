import logging

from carts.models import Cart, CartItem

logger = logging.getLogger(__name__)


def google_auth_settings(request):
    from django.conf import settings

    return {
        "GOOGLE_CLIENT_ID": getattr(settings, "GOOGLE_CLIENT_ID", ""),
    }


def footer_settings(request):
    from store.models import FooterSettings, PaymentMethod

    try:
        footer = FooterSettings.get()
        payment_methods = PaymentMethod.objects.filter(is_active=True)

        return {
            "footer": footer,
            "footer_payment_methods": payment_methods,
        }

    except Exception:
        logger.exception("Failed to load footer settings")

        return {
            "footer": None,
            "footer_payment_methods": [],
        }


def cart_counter(request):
    if request.path.startswith("/secureadmin/"):
        return {}

    try:
        if request.user.is_authenticated:
            cart_items = CartItem.objects.filter(
                user=request.user,
                is_active=True,
            )

        else:
            cart_id = _cart_id(request)

            cart = Cart.objects.filter(cart_id=cart_id).first()

            if cart is None:
                return {"cart_count": 0}

            cart_items = CartItem.objects.filter(
                cart=cart,
                is_active=True,
            )

        cart_count = sum(
            item.quantity for item in cart_items
        )

        return {"cart_count": cart_count}

    except Exception:
        logger.exception("Failed to calculate cart count")
        return {"cart_count": 0}


def _cart_id(request):
    if not request.session.session_key:
        request.session.create()

    return request.session.session_key