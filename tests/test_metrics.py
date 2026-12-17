from types import SimpleNamespace

import pytest

from supportiq.evaluation.metrics import calculate_mrr, calculate_ndcg, score_retrieval


def docs(*texts):
    return [SimpleNamespace(page_content=t) for t in texts]


def test_mrr_is_reciprocal_rank_of_first_hit():
    retrieved = docs("nothing here", "refund policy", "refund again")
    assert calculate_mrr("refund", retrieved) == pytest.approx(1 / 2)


def test_mrr_is_case_insensitive_and_zero_when_missing():
    assert calculate_mrr("REFUND", docs("refund")) == 1.0
    assert calculate_mrr("refund", docs("a", "b")) == 0.0


def test_ndcg_is_one_when_hits_are_ranked_first():
    assert calculate_ndcg("fee", docs("fee", "fee", "other")) == pytest.approx(1.0)


def test_ndcg_drops_when_hit_is_ranked_lower():
    assert calculate_ndcg("fee", docs("other", "fee")) < 1.0


def test_score_retrieval_averages_keywords_and_reports_coverage():
    result = score_retrieval(["fee", "refund", "missing"], docs("fee", "refund"), k=10)
    assert result.mrr == pytest.approx((1 + 1 / 2 + 0) / 3)
    assert result.keywords_found == 2
    assert result.total_keywords == 3
    assert result.keyword_coverage == pytest.approx(200 / 3)
