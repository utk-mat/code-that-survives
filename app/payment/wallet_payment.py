from .payment_method import PaymentMethod

class WalletPayment(PaymentMethod):

    def pay(self, amount: float):
        print(f"Paid {amount} using Wallet Payment")