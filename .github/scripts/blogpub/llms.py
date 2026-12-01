"""Keep llms.txt listing every blog post: each publish adds its post above the "All posts" line."""
from __future__ import annotations

LLMS = "llms.txt"
ALL_POSTS = "- [All posts]("


def llms_line(headline: str, url: str, description: str) -> str:
    desc = " ".join(description.split())
    return f"- [{headline}]({url})" + (f": {desc}" if desc else "") + "\n"


def with_post(text: str, headline: str, url: str, description: str) -> str | None:
    """llms.txt with the post added, unchanged if already listed, None if the "All posts" line is missing."""
    if f"]({url})" in text:
        return text
    if text.count(ALL_POSTS) != 1:
        return None
    at = text.index(ALL_POSTS)
    return text[:at] + llms_line(headline, url, description) + text[at:]
