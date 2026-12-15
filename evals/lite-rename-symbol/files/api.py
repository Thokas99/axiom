import utils


def user_json(uid):
    u = utils.get_user(uid)
    return {"id": uid, "name": u["name"], "total": utils.get_user_count()}
