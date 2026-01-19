class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.app_name = "Mini Cab Booking"
            cls._instance.currency = "₹"
        return cls._instance