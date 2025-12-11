def calculate_hours(punch_in, punch_out):
    diff = punch_out - punch_in
    total_seconds = diff.total_seconds()

    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)

    return f"{hours}h {minutes}m"

