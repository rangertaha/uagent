"""Random user agent string selection across categories."""

import random

from uagent import uastrings


class UserAgent:
    """Select user agent strings, optionally restricted to one category.

    Each known category is also exposed as an instance attribute holding
    the full list of user agent strings for that category, e.g.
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
        self.cat = category
        self.UAs = uastrings.UA
        self._methods()

    def all(self) -> list[str]:
        """Return every user agent string in the selected category."""
        if self.cat == "all":
            a: list[str] = []
            for v in self.UAs.values():
                a.extend(v)
            return a
        return self.UAs[self.cat]

    def count(self) -> int:
        """Return the number of user agent strings in the selected category."""
        return len(self.all())

    def random(self) -> str:
        """Return a random user agent string from the selected category."""
        return random.choice(self.all())

    def search(self, query: str, rand: bool = True) -> str | list[str]:
        """Return user agent strings containing ``query``.

        With ``rand=True`` (the default) a single random match is returned;
        with ``rand=False`` the full list of matches is returned.
        """
        results = [ua for ua in self.all() if query in ua]
        if rand:
            return random.choice(results)
        return results

    def _methods(self) -> None:
        for k, v in self.UAs.items():
            setattr(self, k, v)
