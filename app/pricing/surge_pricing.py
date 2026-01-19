from .pricing_strategy import PricingStrategy

class SurgePricing(PricingStrategy):
    RATE_PER_KM = 25

    def calculate_fare(self, distance_km: float) -> float:
        return distance_km * self.RATE_PER_KM