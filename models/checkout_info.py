from dataclasses import dataclass


@dataclass(frozen=True)
class CheckoutInfo:

    first_name: str
    last_name: str
    zip_code: str