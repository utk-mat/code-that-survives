from .payment_method import PaymentMethod

class CardPayment(PaymentMethod):

    def pay(self, amount : float):
        print(f"Paid {amount} using Card Payment")