
from datetime import date, timedelta

from app.utils.booking_validation import validate_booking_data


def valid_data():
    return {
        "name": "Іван",
        "phone": "+380671234567",
        "email": "ivan@example.com",
        "date": (date.today() + timedelta(days=1)).isoformat(),
    }


def test_valid_booking():
    assert validate_booking_data(valid_data()) == {}


def test_empty_name():
    data = valid_data()
    data["name"] = ""
    assert "name" in validate_booking_data(data)


def test_invalid_phone():
    data = valid_data()
    data["phone"] = "123"
    assert "phone" in validate_booking_data(data)


def test_invalid_email():
    data = valid_data()
    data["email"] = "wrong-email"
    assert "email" in validate_booking_data(data)


def test_past_date():
    data = valid_data()
    data["date"] = (date.today() - timedelta(days=1)).isoformat()
    assert "date" in validate_booking_data(data)


def test_empty_date():
    data = valid_data()
    data["date"] = ""
    assert "date" in validate_booking_data(data)
