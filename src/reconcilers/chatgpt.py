"""Reconciler do ChatGPT — junta raws de diferentes datas preservando historico."""

import json
import logging
from datetime import datetime
from pathlib import Path

from src.reconcilers.models import Plan, ReconcileReport

logger = logging.getLogger(__name__)


def build_plan(current_raw: dict, previous_merged: dict | None) -> Plan:
    """Decide o que fazer com cada conv_id.

    Args:
        current_raw: dict com {"conversations": {id: raw_dict}} da captura atual.
        previous_merged: dict com {"conversations": {id: raw_dict}} do merged anterior, ou None.

    Returns:
        Plan com listas de IDs por bucket.
    """
    current_convs = current_raw.get("conversations") or {}
    previous_convs = (previous_merged or {}).get("conversations") or {}

    current_ids = set(current_convs.keys())
    previous_ids = set(previous_convs.keys())

    to_use = []
    to_copy = []

    for cid in current_ids:
        if cid not in previous_ids:
            to_use.append(cid)  # novo
        else:
            curr_ut = current_convs[cid].get("update_time", 0.0)
            prev_ut = previous_convs[cid].get("update_time", 0.0)
            if curr_ut > prev_ut:
                to_use.append(cid)  # updated
            else:
                to_copy.append(cid)  # unchanged

    missing = sorted(previous_ids - current_ids)
    to_copy.extend(missing)  # missing sao copiados tambem (preservacao)

    return Plan(
        to_use_from_current=sorted(to_use),
        to_copy_from_previous=sorted(to_copy),
        missing_from_server=missing,
    )
