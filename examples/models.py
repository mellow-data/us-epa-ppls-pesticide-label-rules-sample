"""Typed Python dataclass and CSV/Parquet loader for US EPA PPLS Pesticide Label Rules Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyEpaRecord:
    epa_reg_no: Optional[Any] = None
    product_name: Optional[Any] = None
    registrant_name: Optional[Any] = None
    registration_date: Optional[Any] = None
    crop_site: Optional[Any] = None
    target_pests_json: Optional[Any] = None
    signal_word: Optional[Any] = None
    rei_hours: Optional[Any] = None
    phi_days: Optional[Any] = None
    application_rates_json: Optional[Any] = None
    active_ingredients_json: Optional[Any] = None
    rotational_crop_restriction: Optional[Any] = None
    extraction_method: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyEpaRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyEpaRecord(**row) for row in csv.DictReader(f)]
