import pytest


@pytest.mark.mobile
def test_android_payment_placeholder():
    pytest.skip("Android payment flow is not configured yet.")