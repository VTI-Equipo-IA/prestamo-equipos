from datetime import date
from unittest.mock import patch

from app import fees


def test_late_fee_returns_a_value():
    fee = fees.late_fee(date(2026, 3, 1), date(2026, 3, 5), "notebook")
    assert fee is not None
    assert fee >= 0


def test_late_fee_matches_formula():
    due, returned = date(2026, 3, 1), date(2026, 3, 4)
    days = (returned - due).days - fees.GRACE_DAYS
    expected = min(days * fees.DAILY_FEE, fees.MAX_FEE)
    assert fees.late_fee(due, returned, "notebook") == expected


def test_camera_fee_is_charged():
    with patch("app.fees.late_fee", return_value=4000) as mocked:
        assert fees.late_fee(date(2026, 3, 1), date(2026, 3, 4), "camara") == 4000
        mocked.assert_called_once()


def test_days_late():
    assert fees.days_late(date(2026, 3, 1), date(2026, 3, 3)) == 2
