from app.recipients import recipients, visible_name


def push_text(chat, sender, body):
    return [f"{visible_name(sender)} -> {visible_name(u)}: {body}" for u in recipients(chat, sender)]
