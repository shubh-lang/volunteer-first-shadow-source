from etl.validator import validate_row
from etl.normalizer import normalize_name, normalize_date
from etl.logger import log_error

def process_rows(df, required_fields):
    clean = []

    for _, row in df.iterrows():
        valid, reason = validate_row(row, required_fields)
        if not valid:
            log_error(row.to_dict(), reason)
            continue

        clean.append({
            "name": normalize_name(row["member_name"]),
            "bio": str(row["bio_or_comment"]),
            "last_active": normalize_date(row["last_active_date"])
        })

    return clean
