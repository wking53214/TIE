"""An EXPLICIT evidence record must be supported by the text it cites (DR-G9-020).

Before this, ``evidence_from_statement`` checked only that the statement was not
empty, so a record could claim to be explicit evidence of a source that does not
contain it.
"""

import pytest

from tie import EpistemicStatus, create_source, evidence_from_statement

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
