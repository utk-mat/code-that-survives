from .upi_payment import UPIPayment
from .card_payment import CardPayment
from .wallet_payment import WalletPayment

class PaymentFactory:

    _payments  = {
        "upi": UPIPayment,
        "card": CardPayment,
        "wallet": WalletPayment
    }

    @staticmethod
    def get_payment_method(method: str):
        payment_class = PaymentFactory._payments.get(method.lower())
        if not payment_class:
            raise ValueError("Invaid Payment Method")
        return payment_class()
