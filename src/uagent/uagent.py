"""Random user agent string selection across categories."""

import random
from typing import Literal, overload

from uagent import uastrings


class UserAgent:
    """Select user agent strings, optionally restricted to one category.

    ``category`` is ``"all"`` (the default) or one of the keys of
    ``uastrings.UA``. Any other value raises :class:`ValueError`.

    Each known category is also exposed as an instance attribute holding
    a copy of the user agent strings for that category, e.g.
    ``UserAgent().browsers``.
    """

    # Category attributes populated dynamically from ``uastrings.UA``.
    browsers: list[str]
    consoles: list[str]
    crawlers: list[str]
    email_clients: list[str]
    feed_readers: list[str]
    libraries: list[str]
    link_checkers: list[str]
    mobile: list[str]
    offline: list[str]
    others: list[str]
    validators: list[str]

    def __init__(self, category: str = "all") -> None:
        if category != "all" and category not in uastrings.UA:
            choices = ", ".join(sorted(uastrings.UA))
            raise ValueError(
                f"unknown category {category!r}, expected 'all' or one of: {choices}"
            )
        self._cat = category
        self.UAs = {k: list(v) for k, v in uastrings.UA.items()}
        if category == "all":
            self._pool = [ua for uas in self.UAs.values() for ua in uas]
        else:
            self._pool = list(self.UAs[category])
        self._methods()

    @property
    def cat(self) -> str:
        """The selected category, or ``"all"``."""
        return self._cat

    def all(self) -> list[str]:
        """Return every user agent string in the selected category."""
        return list(self._pool)

    def count(self) -> int:
        """Return the number of user agent strings in the selected category."""
        return len(self._pool)

    def random(self) -> str:
        """Return a random user agent string from the selected category."""
        return random.choice(self._pool)

    @overload
    def search(self, query: str, rand: Literal[True] = ...) -> str: ...
    @overload
    def search(self, query: str, rand: Literal[False]) -> list[str]: ...
    @overload
    def search(self, query: str, rand: bool) -> str | list[str]: ...
    def search(self, query: str, rand: bool = True) -> str | list[str]:
        """Return user agent strings containing ``query``.

        With ``rand=True`` (the default) a single random match is returned,
        and :class:`IndexError` is raised if nothing matches. With
        ``rand=False`` the list of matches is returned, which may be empty.
        """
        results = [ua for ua in self._pool if query in ua]
        if rand:
            return random.choice(results)
        return results

    def _methods(self) -> None:
        for k, v in self.UAs.items():
            setattr(self, k, v)
