from datetime import timedelta
from unittest import TestCase
from unittest.mock import Mock

from actions.returns import DEMO_DATE, CreateReturn, GetOrder, RecordHandoff, is_eligible


def run_action(action, **slots):
    tracker = Mock()
    tracker.get_slot.side_effect = slots.get
    events = action.run(Mock(), tracker, {})
    return {event["name"]: event["value"] for event in events}


class ReturnActionsTest(TestCase):
    def test_inclusive_window(self):
        self.assertTrue(is_eligible(DEMO_DATE - timedelta(days=30)))
        self.assertFalse(is_eligible(DEMO_DATE - timedelta(days=31)))
        self.assertFalse(is_eligible(DEMO_DATE + timedelta(days=1)))

    def test_lookup_replaces_stale_results_and_keeps_policy_slots_controlled(self):
        self.assertEqual(run_action(GetOrder(), order_number="48213"), {
            "order_date": "2026-11-20",
            "looked_up_order": "48213",
            "within_return_window": True,
        })
        self.assertFalse(run_action(GetOrder(), order_number="48001")["within_return_window"])
        self.assertEqual(run_action(GetOrder(), order_number="unknown"), {
            "order_date": None,
            "looked_up_order": None,
            "within_return_window": False,
        })

    def test_booking_rechecks_order_and_consent(self):
        slots = {
            "order_number": "48213",
            "looked_up_order": "48213",
            "within_return_window": True,
            "confirm_return": True,
        }
        self.assertEqual(run_action(CreateReturn(), **slots), {"return_booked": True})
        for change in (
            {"confirm_return": False},
            {"confirm_return": "yes"},
            {"order_number": "48212"},
            {"order_number": "48001", "looked_up_order": "48001"},
            {"within_return_window": False},
        ):
            with self.subTest(change=change):
                self.assertEqual(
                    run_action(CreateReturn(), **(slots | change)),
                    {"return_booked": False},
                )

    def test_handoff_emits_a_tracker_event(self):
        self.assertEqual(run_action(RecordHandoff()), {"handoff_requested": True})
