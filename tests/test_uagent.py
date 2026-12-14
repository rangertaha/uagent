"""Tests for the ``uagent`` public API."""

import pytest

from uagent import UserAgent
from uagent.uastrings import UA

CATEGORIES = sorted(UA)


class TestDefaultCategory:
    """UserAgent() without a category selects from all categories."""

    @pytest.fixture()
    def agent(self) -> UserAgent:
        return UserAgent()

    def test_random(self, agent: UserAgent) -> None:
        random_ua = agent.random()
        assert isinstance(random_ua, str)
        assert random_ua in agent.all()

    def test_count(self, agent: UserAgent) -> None:
        count = agent.count()
        assert isinstance(count, int)
        assert count == sum(len(v) for v in UA.values())

    def test_all_spans_every_category(self, agent: UserAgent) -> None:
        combined = agent.all()
        assert isinstance(combined, list)
        assert set(combined) == {ua for uas in UA.values() for ua in uas}

    def test_search_random(self, agent: UserAgent) -> None:
        filtered: str = agent.search("Linux")
        assert isinstance(filtered, str)
        assert filtered in agent.all()
        assert "Linux" in filtered

    def test_search_list(self, agent: UserAgent) -> None:
        filtered: list[str] = agent.search("Linux", rand=False)
        assert isinstance(filtered, list)
        assert filtered
        for item in filtered:
            assert "Linux" in item

    def test_search_no_match_list(self, agent: UserAgent) -> None:
        assert agent.search("no-such-user-agent-string", rand=False) == []

    def test_search_no_match_random_raises(self, agent: UserAgent) -> None:
        with pytest.raises(IndexError):
            agent.search("no-such-user-agent-string")

    @pytest.mark.parametrize("category", CATEGORIES)
    def test_category_attributes(self, agent: UserAgent, category: str) -> None:
        attr = getattr(agent, category)
        assert isinstance(attr, list)
        assert attr == UA[category]


class TestSingleCategory:
    """UserAgent(category) restricts selection to that category."""

    @pytest.mark.parametrize("category", CATEGORIES)
    def test_all_matches_category_data(self, category: str) -> None:
        agent = UserAgent(category)
        assert agent.all() == UA[category]

    @pytest.mark.parametrize("category", CATEGORIES)
    def test_count_matches_category_data(self, category: str) -> None:
        agent = UserAgent(category)
        assert agent.count() == len(UA[category])

    def test_random_stays_in_category(self) -> None:
        agent = UserAgent("validators")
        for _ in range(20):
            assert agent.random() in UA["validators"]

    def test_search_stays_in_category(self) -> None:
        agent = UserAgent("browsers")
        matches = agent.search("Firefox", rand=False)
        assert isinstance(matches, list)
        assert matches
        for ua in matches:
            assert "Firefox" in ua
            assert ua in UA["browsers"]

    def test_unknown_category_raises_value_error(self) -> None:
        with pytest.raises(ValueError, match="no_such_category"):
            UserAgent("no_such_category")


class TestIsolation:
    """Changing what one instance returns must not touch the bundled data."""

    @pytest.mark.parametrize("category", ["all", "validators"])
    def test_mutating_all_result(self, category: str) -> None:
        before = UserAgent(category).count()
        UserAgent(category).all().clear()
        assert UserAgent(category).count() == before

    def test_mutating_category_attribute(self) -> None:
        UserAgent().validators.clear()
        assert UserAgent().validators == UA["validators"]
        assert UA["validators"]

    def test_mutating_uas_dict(self) -> None:
        UserAgent().UAs["validators"].clear()
        assert UserAgent("validators").count() == len(UA["validators"])
        assert UA["validators"]

    def test_category_is_read_only(self) -> None:
        agent = UserAgent("validators")
        with pytest.raises(AttributeError):
            agent.cat = "browsers"  # type: ignore[misc]
        assert agent.cat == "validators"


class TestPackageMetadata:
    def test_version(self) -> None:
        from importlib.metadata import version

        import uagent

        assert uagent.__version__ == version("uagent")

    def test_all_exports(self) -> None:
        import uagent

        assert uagent.__all__ == ["UserAgent"]

    def test_category_data_is_nonempty_strings(self) -> None:
        assert CATEGORIES == [
            "browsers",
            "consoles",
            "crawlers",
            "email_clients",
            "feed_readers",
            "libraries",
            "link_checkers",
            "mobile",
            "offline",
            "others",
            "validators",
        ]
        for category_uas in UA.values():
            assert category_uas
            for ua in category_uas:
                assert isinstance(ua, str)
                assert ua


class TestCategoryData:
    @pytest.mark.parametrize("category", CATEGORIES)
    def test_valid_header_values(self, category: str) -> None:
        # requests raises InvalidHeader on leading whitespace or CR/LF.
        for ua in UA[category]:
            assert ua == ua.strip(), repr(ua)
            assert "\r" not in ua and "\n" not in ua, repr(ua)

    @pytest.mark.parametrize("category", CATEGORIES)
    def test_no_duplicates(self, category: str) -> None:
        assert len(UA[category]) == len(set(UA[category]))
