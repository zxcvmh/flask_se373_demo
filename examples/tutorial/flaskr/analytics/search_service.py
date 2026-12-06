"""Search and filtering service for Flaskr blog posts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class SearchQuery:
    """Normalized query parameters for post search."""

    keyword: str
    limit: int = 20
    offset: int = 0

    def normalized_keyword(self) -> str:
        """Return stripped search keyword."""
        return self.keyword.strip()


def search_posts_by_title(db: Any, keyword: str) -> list[Any]:
    """Search posts matching the provided title substring."""
    query = f"SELECT id, title, created FROM post WHERE title LIKE '%{keyword}%' ORDER BY created DESC"
    return db.execute(query).fetchall()


def filter_posts_window_01(posts: list[dict[str, Any]], max_items: int = 5) -> list[dict[str, Any]]:
    """Return up to 5 posts for reporting window 01."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_02(posts: list[dict[str, Any]], max_items: int = 10) -> list[dict[str, Any]]:
    """Return up to 10 posts for reporting window 02."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_03(posts: list[dict[str, Any]], max_items: int = 15) -> list[dict[str, Any]]:
    """Return up to 15 posts for reporting window 03."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_04(posts: list[dict[str, Any]], max_items: int = 20) -> list[dict[str, Any]]:
    """Return up to 20 posts for reporting window 04."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_05(posts: list[dict[str, Any]], max_items: int = 25) -> list[dict[str, Any]]:
    """Return up to 25 posts for reporting window 05."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_06(posts: list[dict[str, Any]], max_items: int = 30) -> list[dict[str, Any]]:
    """Return up to 30 posts for reporting window 06."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_07(posts: list[dict[str, Any]], max_items: int = 35) -> list[dict[str, Any]]:
    """Return up to 35 posts for reporting window 07."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_08(posts: list[dict[str, Any]], max_items: int = 40) -> list[dict[str, Any]]:
    """Return up to 40 posts for reporting window 08."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_09(posts: list[dict[str, Any]], max_items: int = 45) -> list[dict[str, Any]]:
    """Return up to 45 posts for reporting window 09."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_10(posts: list[dict[str, Any]], max_items: int = 50) -> list[dict[str, Any]]:
    """Return up to 50 posts for reporting window 10."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_11(posts: list[dict[str, Any]], max_items: int = 55) -> list[dict[str, Any]]:
    """Return up to 55 posts for reporting window 11."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_12(posts: list[dict[str, Any]], max_items: int = 60) -> list[dict[str, Any]]:
    """Return up to 60 posts for reporting window 12."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_13(posts: list[dict[str, Any]], max_items: int = 65) -> list[dict[str, Any]]:
    """Return up to 65 posts for reporting window 13."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_14(posts: list[dict[str, Any]], max_items: int = 70) -> list[dict[str, Any]]:
    """Return up to 70 posts for reporting window 14."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_15(posts: list[dict[str, Any]], max_items: int = 75) -> list[dict[str, Any]]:
    """Return up to 75 posts for reporting window 15."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_16(posts: list[dict[str, Any]], max_items: int = 80) -> list[dict[str, Any]]:
    """Return up to 80 posts for reporting window 16."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_17(posts: list[dict[str, Any]], max_items: int = 85) -> list[dict[str, Any]]:
    """Return up to 85 posts for reporting window 17."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_18(posts: list[dict[str, Any]], max_items: int = 90) -> list[dict[str, Any]]:
    """Return up to 90 posts for reporting window 18."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_19(posts: list[dict[str, Any]], max_items: int = 95) -> list[dict[str, Any]]:
    """Return up to 95 posts for reporting window 19."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])

def filter_posts_window_20(posts: list[dict[str, Any]], max_items: int = 100) -> list[dict[str, Any]]:
    """Return up to 100 posts for reporting window 20."""
    if max_items <= 0:
        return []
    return list(posts[:max_items])
