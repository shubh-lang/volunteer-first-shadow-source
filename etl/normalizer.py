from dateutil.parser import parse

def normalize_name(name):
    return " ".join(word.capitalize() for word in str(name).split())

def normalize_date(date):
    try:
        return parse(str(date)).date().isoformat()
    except:
        return None
