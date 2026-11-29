
import re
from datetime import date, datetime


def validate_booking_data(data):
    """Перевіряє дані форми запису на СТО."""

    errors = {}

    name = str(data.get("name") or "").strip()
    phone = str(data.get("phone") or "").strip()
    email = str(data.get("email") or "").strip()
    booking_date = str(data.get("date") or "").strip()

    if not name:
        errors["name"] = "Вкажіть ваше ім'я."

    phone_digits = re.sub(r"\D", "", phone)
    if not re.fullmatch(r"\+?[\d\s()\-]+", phone) or not 10 <= len(phone_digits) <= 15:
        errors["phone"] = "Вкажіть правильний номер телефону."

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        errors["email"] = "Вкажіть правильну електронну пошту."

    try:
        selected_date = datetime.strptime(booking_date, "%Y-%m-%d").date()
        if selected_date < date.today():
            errors["date"] = "Дата запису не може бути в минулому."
    except ValueError:
        errors["date"] = "Вкажіть правильну дату запису."

    return errors
