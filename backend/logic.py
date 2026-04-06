# logic.py
from datetime import datetime, timedelta


def validate_date(input_date_str):
    """
    Validasi tanggal:
    - Format: YYYY-MM-DD
    - Harus antara hari ini (T+0) sampai T+7
    """
    try:
        input_date = datetime.strptime(input_date_str, "%Y-%m-%d").date()
        today = datetime.today().date()
        max_date = today + timedelta(days=7)

        if input_date < today:
            return False, "Tanggal tidak boleh di masa lalu."
        elif input_date > max_date:
            return False, "Tanggal tidak boleh lebih dari 7 hari ke depan."
        else:
            return True, input_date

    except ValueError:
        return False, "Format tanggal harus YYYY-MM-DD."