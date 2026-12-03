from igdb_enricher.search_candidates.rating import RatingResult
from igdb_enricher.search_candidates.selection import (
    CandidateSelectionResult,
    MatchStatus,
    select_candidates,
)


def test_select_candidates_matches_the_only_good_candidate_and_discards_poor_candidates():
    rates = [
        RatingResult(igdb_game_id=10, score=0.7),
        RatingResult(igdb_game_id=20, score=0.9),
        RatingResult(igdb_game_id=30, score=0.6),
    ]

    assert select_candidates(rates) == [
        CandidateSelectionResult(candidate_id=20, match_status=MatchStatus.MATCHED, score=0.9),
        CandidateSelectionResult(candidate_id=10, match_status=MatchStatus.DISCARDED, score=0.7),
        CandidateSelectionResult(candidate_id=30, match_status=MatchStatus.DISCARDED, score=0.6),
    ]
