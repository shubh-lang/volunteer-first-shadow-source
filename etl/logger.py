import logging

logging.basicConfig(
    filename="logs/etl_errors.log",
    level=logging.ERROR
)

def log_error(row, reason):
    logging.error(f"{reason} | {row}")
