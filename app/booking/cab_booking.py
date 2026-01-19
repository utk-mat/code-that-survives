from app.config.app_config import AppConfig
from app.payment.payment_factory import PaymentFactory

class CabBooking:

    def __init__(self, pricing_strategy):
        self.pricing_strategy = pricing_strategy
        self.app_config = AppConfig()

    def book_ride(self, distance_km: float, payment_method: str):
        fare = self.pricing_strategy.calculate_fare(distance_km)
        payment_method = PaymentFactory.get_payment_method(payment_method)
        
        print(f"{self.app_config.app_name}")
        print(f"Fare: {self.app_config.currency}{fare}")

        payment_method.pay(fare)