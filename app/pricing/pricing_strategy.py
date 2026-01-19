from abc import ABC, abstractmethod

class PricingStrategy(ABC):
    
    @abstractmethod
    def calculate_fare(self, distaance_km: float) -> float:
        pass

