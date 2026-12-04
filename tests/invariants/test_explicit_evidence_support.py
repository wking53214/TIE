"""An EXPLICIT evidence record must be supported by the text it cites (DR-G9-020).

Before this, ``evidence_from_statement`` checked only that the statement was not
empty, so a record could claim to be explicit evidence of a source that does not
contain it.
"""

import pytest

from tie import (
    EpistemicStatus,
    build_package,
    create_source,
    evidence_from_statement,
    segment_source,
)

TEXT = "Ana: We ship on Friday.\nBo: I think the date may slip."


def test_explicit_statement_absent_from_the_source_is_refused():
    source = create_source("s", TEXT)
    with pytest.raises(ValueError, match="EXPLICIT"):
        evidence_from_statement(source, evidence_id="e", statement="The launch was cancelled.",
                                epistemic_status=EpistemicStatus.EXPLICIT)


def test_explicit_paraphrase_is_refused():
    source = create_source("s", TEXT)
    with pytest.raises(ValueError, match="EXPLICIT"):
        evidence_from_statement(source, evidence_id="e", statement="Ana says the ship date is Friday.",
                                epistemic_status=EpistemicStatus.EXPLICIT)


def test_explicit_statement_matches_ignoring_case_and_whitespace():
    source = create_source("s", TEXT)
    record = evidence_from_statement(source, evidence_id="e", statement="  we SHIP on\n friday. bo:  I think",
                                     epistemic_status=EpistemicStatus.EXPLICIT)
    assert record.epistemic_status is EpistemicStatus.EXPLICIT


@pytest.mark.parametrize("status", [EpistemicStatus.INFERRED, EpistemicStatus.UNKNOWN, EpistemicStatus.CONFLICTED])
def test_other_statuses_are_not_held_to_verbatim_text(status):
    source = create_source("s", TEXT)
    record = evidence_from_statement(source, evidence_id="e", statement="Ana says the ship date is Friday.",
                                     epistemic_status=status)
    assert record.epistemic_status is status


def _package(statement, segment, status=EpistemicStatus.EXPLICIT):
    source = create_source("s", TEXT)
    coverage = segment_source(source, max_chars=24)  # segment 0 is Ana's line, segment 1 is Bo's
    segment_id = None if segment is None else coverage.segments[segment].segment_id
    record = evidence_from_statement(source, evidence_id="e", statement=statement,
                                     epistemic_status=status, segment_id=segment_id)
    return build_package(package_id="p", source=source, coverage=coverage, evidence=(record,))


def test_explicit_statement_in_its_cited_segment_validates():
    pkg = _package("we ship on friday.", 0)
    assert pkg.validation.checks["explicit_evidence_in_cited_segment"] is True
    assert pkg.validation.valid


def test_explicit_statement_citing_a_segment_that_does_not_contain_it_does_not_validate():
    pkg = _package("We ship on Friday.", 1)  # in the source, but not in segment 1
    assert pkg.validation.checks["explicit_evidence_in_cited_segment"] is False
    assert "explicit_evidence_in_cited_segment" in pkg.validation.errors
    assert not pkg.validation.valid


def test_explicit_statement_citing_a_segment_the_coverage_lacks_does_not_validate():
    source = create_source("s", TEXT)
    coverage = segment_source(source, max_chars=24)
    record = evidence_from_statement(source, evidence_id="e", statement="We ship on Friday.",
                                     epistemic_status=EpistemicStatus.EXPLICIT, segment_id="s:seg:0099")
    pkg = build_package(package_id="p", source=source, coverage=coverage, evidence=(record,))
    assert "explicit_evidence_in_cited_segment" in pkg.validation.errors


def test_explicit_statement_citing_no_segment_is_checked_against_the_whole_source():
    assert _package("We ship on Friday. Bo: I think", None).validation.valid


def test_inferred_statement_citing_any_segment_still_validates():
    pkg = _package("Ana says the ship date is Friday.", 1, EpistemicStatus.INFERRED)
    assert pkg.validation.checks["explicit_evidence_in_cited_segment"] is True
    assert pkg.validation.valid
