from utils import get_user, get_user_settings


def greet(uid):
    user = get_user(uid)
    return f"Hello, {user['name']}"


def prefs(uid):
    return get_user_settings(uid)
