from app.recipients import recipients, visible_name


def test_visible_name_falls_back_to_email():
    assert visible_name({"email": "ann@example.org"}) == "ann"


def test_sender_excluded():
    a, b = {"id": 1, "email": "a@x"}, {"id": 2, "email": "b@x"}
    assert recipients({"members": [a, b]}, a) == [b]
