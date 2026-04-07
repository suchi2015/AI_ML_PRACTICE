def handle_commands(text):
    text = text.lower()

    if "time" in text:
        from datetime import datetime
        return "Time is " + str(datetime.now().strftime("%H:%M"))

    return None