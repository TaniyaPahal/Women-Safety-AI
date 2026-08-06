import datetime

def get_current_time():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def format_location_string(location):
    if not location:
        return "Unknown Location"
    return location.strip().title()