"""Testes do reconciler."""

import pytest

from src.reconcilers.models import Plan, ReconcileReport
from src.reconcilers.chatgpt import build_plan


def test_plan_dataclass():
    plan = Plan(
        to_use_from_current=["a"],
        to_copy_from_previous=["b"],
        missing_from_server=["c"],
    )
    assert plan.to_use_from_current == ["a"]


def test_reconcile_report_summary():
    r = ReconcileReport(
        added=1, updated=2, copied=3, preserved_missing=4, validation_warnings=[]
    )
    assert "added=1" in r.summary()


def _conv(id_, update_time):
    return {"id": id_, "update_time": update_time, "mapping": {}}


def _raw_dict(convs):
    return {"conversations": {c["id"]: c for c in convs}}


def test_build_plan_no_previous_all_new():
    current_raw = _raw_dict([_conv("a", 10.0), _conv("b", 20.0)])
    plan = build_plan(current_raw, previous_merged=None)
    assert sorted(plan.to_use_from_current) == ["a", "b"]
    assert plan.to_copy_from_previous == []
    assert plan.missing_from_server == []


def test_build_plan_unchanged_goes_to_copy():
    previous = _raw_dict([_conv("a", 10.0)])
    current = _raw_dict([_conv("a", 10.0)])  # mesmo update_time
    plan = build_plan(current, previous)
    assert plan.to_copy_from_previous == ["a"]
    assert plan.to_use_from_current == []


def test_build_plan_updated_goes_to_current():
    previous = _raw_dict([_conv("a", 10.0)])
    current = _raw_dict([_conv("a", 20.0)])  # update_time mais recente
    plan = build_plan(current, previous)
    assert plan.to_use_from_current == ["a"]
    assert plan.to_copy_from_previous == []


def test_build_plan_missing_from_server_preserved():
    previous = _raw_dict([_conv("a", 10.0), _conv("b", 15.0)])
    current = _raw_dict([_conv("a", 10.0)])  # b sumiu
    plan = build_plan(current, previous)
    assert sorted(plan.to_copy_from_previous) == ["a", "b"]  # a unchanged + b missing
    assert plan.missing_from_server == ["b"]


def test_build_plan_mixed():
    previous = _raw_dict([
        _conv("a", 10.0),  # unchanged
        _conv("b", 15.0),  # missing from server
        _conv("c", 20.0),  # updated
    ])
    current = _raw_dict([
        _conv("a", 10.0),      # unchanged
        _conv("c", 25.0),      # updated (mais recente)
        _conv("d", 30.0),      # novo
    ])
    plan = build_plan(current, previous)
    assert sorted(plan.to_use_from_current) == ["c", "d"]
    assert sorted(plan.to_copy_from_previous) == ["a", "b"]  # a unchanged + b missing
    assert plan.missing_from_server == ["b"]
