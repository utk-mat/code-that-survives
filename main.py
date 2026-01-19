from app.booking.cab_booking import CabBooking
from app.pricing.surge_pricing import SurgePricing
from app.decorators.auth_decorator import auth_required
from app.decorators.logging_decorator import log_action

CabBooking.book_ride = auth_required(log_action(CabBooking.book_ride))

pricing_strategy = SurgePricing()
booking = CabBooking(pricing_strategy)

booking.book_ride(distance_km=10, payment_method="upi")
