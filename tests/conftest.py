"""Shared fixtures for the USL Super League test suite.

These fixtures act as the composition root for testing — they wire together
real domain models and mock/stub implementations of ports, mirroring the
dependency injection pattern used in the production server.py entry point.
"""

from unittest.mock import AsyncMock

import pytest
from pytest_mock import MockerFixture

from usls.application.service import USLSService
from usls.domain.models import (
    Match,
    MatchCompetitor,
    MatchDetails,
    MatchEvent,
    NewsArticle,
    Player,
    Standing,
    Team,
)
from usls.ports.outbound import USLSAPIPort

# ---------------------------------------------------------------------------
# Domain model fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def brooklyn_fc() -> Team:
    """Brooklyn FC sample team."""
    return Team(
        id="131452",
        name="Brooklyn FC",
        abbreviation="BKN",
        location="Brooklyn",
        display_name="Brooklyn FC",
        logo_url="https://a.espncdn.com/i/teamlogos/soccer/500/131452.png",
    )


@pytest.fixture
def carolina_ascent() -> Team:
    """Carolina Ascent FC sample team."""
    return Team(
        id="131454",
        name="Carolina Ascent FC",
        abbreviation="CAR",
        location="Carolina",
        display_name="Carolina Ascent FC",
        logo_url="https://a.espncdn.com/i/teamlogos/soccer/500/131454.png",
    )


@pytest.fixture
def sample_match(brooklyn_fc: Team, carolina_ascent: Team) -> Match:
    """A completed match between Brooklyn and Carolina Ascent."""
    return Match(
        id="701123",
        date="2026-06-01T20:00Z",
        name="Brooklyn FC vs Carolina Ascent FC",
        short_name="BKN vs CAR",
        status_type="post",
        status_detail="FT",
        competitors=[
            MatchCompetitor(team=brooklyn_fc, home_away="home", score="2", winner=True),
            MatchCompetitor(team=carolina_ascent, home_away="away", score="1", winner=False),
        ],
    )


@pytest.fixture
def sample_match_details() -> MatchDetails:
    """A completed match with venue, attendance, and key events."""
    return MatchDetails(
        id="401853883",
        date="2026-04-04T22:30Z",
        status_detail="Full Time",
        home_team="Carolina Ascent FC",
        away_team="Brooklyn FC",
        home_score="2",
        away_score="2",
        venue="American Legion Memorial Stadium",
        venue_city="Charlotte, North Carolina",
        attendance=5140,
        key_events=[
            MatchEvent(
                clock="12'",
                period=1,
                type="goal---header",
                scoring=True,
                text="Goal! CAR 0, BKN 1. Isabel Cox.",
                team_name="Brooklyn FC",
            ),
        ],
    )


@pytest.fixture
def sample_article() -> NewsArticle:
    """A sample news article."""
    return NewsArticle(
        id="48595550",
        headline="Brooklyn FC vs. Carolina Ascent - Game Highlights",
        description="Watch the Game Highlights from Brooklyn FC vs. Carolina Ascent, 04/26/2026",
        published="2026-04-26T00:48:46Z",
        link="https://www.espn.com/video/clip?id=48595550",
    )


@pytest.fixture
def sample_player() -> Player:
    """A sample roster player."""
    return Player(
        id="219821",
        full_name="Isabel Cox",
        jersey="10",
        position="Forward",
        position_abbr="F",
        citizenship="United States",
        age=22,
    )


@pytest.fixture
def sample_standing(brooklyn_fc: Team) -> Standing:
    """A sample standings entry for Brooklyn FC."""
    return Standing(
        team=brooklyn_fc,
        wins=12,
        losses=4,
        ties=2,
        points=38,
        goals_for=40,
        goals_against=18,
        goal_difference=22,
    )


# ---------------------------------------------------------------------------
# Port mock and service fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def mock_repo(mocker: MockerFixture) -> AsyncMock:
    """AsyncMock that satisfies the USLSAPIPort protocol."""
    return mocker.AsyncMock(spec=USLSAPIPort)


@pytest.fixture
def usls_service(mock_repo: AsyncMock) -> USLSService:
    """USLSService wired with a mock ESPN port — the primary DI seam for service tests."""
    return USLSService(repo=mock_repo)
