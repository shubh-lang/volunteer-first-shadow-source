from dateutil.parser import parse

def validate_row(row, required_fields):
    for field in required_fields:
        if field not in row or not str(row[field]).strip():
            return False, f"Missing field: {field}"

    try:
        parse(str(row["last_active_date"]))
    except:
        return False, "Invalid date"

    return True, None
