from slug import slugify


def tag_key(tag):
    """Tag keys use underscores and must stay stable: they are stored in the database."""
    return slugify(tag).replace("-", "_")
