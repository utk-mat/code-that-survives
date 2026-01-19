from .pricing_strategy import PricingStrategy

class NormalPricing(PricingStrategy):
    RATE_PER_KM = 10

    def calculate_fare(self, distance_km: float) -> float:
        return distance_km * self.RATE_PER_KM