"""The recording fixture. The clock and orders are fixed so a rerun is repeatable."""

from datetime import date

from rasa_sdk import Action
from rasa_sdk.events import SlotSet

DEMO_DATE = date(2026, 11, 30)
RETURN_WINDOW_DAYS = 30
ORDERS = {
    "48212": date(2026, 11, 24),
    "48213": date(2026, 11, 20),
    "48001": date(2026, 10, 16),
}


def is_eligible(order_date):
    return order_date is not None and 0 <= (DEMO_DATE - order_date).days <= RETURN_WINDOW_DAYS


class GetOrder(Action):
    def name(self):
        return "action_get_order"

    def run(self, dispatcher, tracker, domain):
        number = tracker.get_slot("order_number")
        order_date = ORDERS.get(number) if isinstance(number, str) else None
        return [
            SlotSet("order_date", order_date.isoformat() if order_date else None),
            SlotSet("looked_up_order", number if order_date else None),
            SlotSet("within_return_window", is_eligible(order_date)),
        ]


class CreateReturn(Action):
    def name(self):
        return "action_create_return"

    def run(self, dispatcher, tracker, domain):
        number = tracker.get_slot("order_number")
        booked = (
            tracker.get_slot("confirm_return") is True
            and isinstance(number, str)
            and tracker.get_slot("looked_up_order") == number
            and tracker.get_slot("within_return_window") is True
            and is_eligible(ORDERS.get(number))
        )
        # The booking is a tracker event in this demo. No email is sent.
        return [SlotSet("return_booked", booked)]


class RecordHandoff(Action):
    def name(self):
        return "action_record_handoff"

    def run(self, dispatcher, tracker, domain):
        return [SlotSet("handoff_requested", True)]
