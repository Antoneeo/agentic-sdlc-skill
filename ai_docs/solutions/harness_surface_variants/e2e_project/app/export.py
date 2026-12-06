from app.recipients import visible_name


def transcript_line(msg):
    return f"[{msg['at']}] {visible_name(msg['author'])}: {msg['text']}"
