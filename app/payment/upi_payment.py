from .payment_method import PaymentMethod

class UPIPayment(PaymentMethod):

    def pay(self, amount: float):
        print(f"Paid {amount} using UPI Payment")

