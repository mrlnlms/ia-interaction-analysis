"""Testes do reconciler."""

import pytest

from src.reconcilers.models import Plan, ReconcileReport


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
