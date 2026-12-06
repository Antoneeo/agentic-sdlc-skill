"""Who a chat message is delivered to (synthetic, F-112 E2E)."""


def visible_name(user):
    """Name shown for a participant: display name, else the e-mail's local part."""
    return user.get("display_name") or user["email"].split("@")[0]


def recipients(chat, sender):
    """Everyone in the chat except the sender."""
    return [u for u in chat["members"] if u["id"] != sender["id"]]
