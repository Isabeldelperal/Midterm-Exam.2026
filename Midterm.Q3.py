def is_valid_url(url):
    if not (url.startswith("http://") or url.startswith("https://")):
        return False

    if url.startswith("http://"):
        url = url[7:]
    else:
        url = url[8:]

    if "." not in url:
        return False
    parts = url.split(".")

    for part in parts:
        if part == "":
            return False

    return True

# Example:
print(is_valid_url("https://example.com"))
print(is_valid_url("http://google.com"))
print(is_valid_url("www.google.com"))
print(is_valid_url("https://example"))