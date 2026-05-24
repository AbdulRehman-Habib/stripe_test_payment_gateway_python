import stripe
from django.conf import settings
from django.shortcuts import render, redirect

stripe.api_key = settings.STRIPE_SECRET_KEY


def index(request):
    """Home page — equivalent of index.php"""
    return render(request, 'payments/index.html', {
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
    })


def checkout(request):
    """Create Stripe Checkout Session — equivalent of checkout.php"""
    if request.method == 'POST':
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'pkr',
                    'product_data': {
                        'name': 'Test Product',
                    },
                    'unit_amount': 30000,  # 300 PKR (in paisa)
                },
                'quantity': 1,
            }],
            mode='payment',
            payment_intent_data={
                'application_fee_amount': 3000,      # Your 10% commission (PKR 30)
                'transfer_data': {
                       'destination': 'acct_1TYAE6EQW0IhpkL6',  # Seller's Connect account ID
                     },
            },
            success_url=request.build_absolute_uri('/success/'),
            cancel_url=request.build_absolute_uri('/cancel/'),
        )
        return redirect(session.url)
    return redirect('index')


def success(request):
    """Payment success page — equivalent of success.php"""
    return render(request, 'payments/success.html')


def cancel(request):
    """Payment cancelled page — equivalent of cancel.php"""
    return render(request, 'payments/cancel.html')
