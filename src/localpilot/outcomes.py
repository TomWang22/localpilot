"""Desktop action outcome classification.

Confirmed pre-dispatch rejection, unverified dispatch, and uncertain dispatch
are distinct. They must not share one unresolved-mutation path.
"""

from __future__ import annotations

PRE_DISPATCH_REJECTION = "not_started"
DISPATCHED_UNVERIFIED = "dispatched_unverified"
VERIFIED_SUCCESS = "verified_success"
UNCERTAIN_OUTCOMES = {
    "unknown",
    "cancelled",
    "timeout",
    "verified_failure",
}


def classify_act_outcome(outcome: str) -> str:
    value = str(outcome or "unknown")
    if value == VERIFIED_SUCCESS:
        return "verified_success"
    if value == PRE_DISPATCH_REJECTION:
        return "pre_dispatch_rejection"
    if value == DISPATCHED_UNVERIFIED:
        return "dispatched_unverified"
    if value in UNCERTAIN_OUTCOMES:
        return "uncertain"
    return "uncertain"


def requires_independent_readback(outcome: str) -> bool:
    return classify_act_outcome(outcome) == "dispatched_unverified"


def is_unresolved_dispatched(outcome: str) -> bool:
    return classify_act_outcome(outcome) == "uncertain"
