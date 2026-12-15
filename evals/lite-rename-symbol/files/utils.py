USERS = {1: {"name": "Ada"}, 2: {"name": "Lin"}}


def get_user(uid):
    return USERS[uid]


def get_user_settings(uid):
    return {"theme": "dark", "user": get_user(uid)["name"]}


def get_user_count():
    return len(USERS)
