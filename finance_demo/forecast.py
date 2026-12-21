"""Validate a synthetic snapshot before performing deterministic cash arithmetic.

This module has no network, model, banking, or source-write capabilities.
"""

import re
from datetime import date, datetime, timedelta, timezone
from decimal import Context, Decimal, localcontext

POLICY_VERSION = "demo-policy-1"
WORKBOOK = "Treasury_Cash_Forecast_Template"
MAX_SOURCE_AGE = timedelta(hours=24)
OUTLIER_THRESHOLD = Decimal("50000.00")
MONEY = re.compile(r"-?(?:0|[1-9][0-9]{0,11})\.[0-9]{2}\Z")


def _money(value, *, signed=False):
    if not isinstance(value, str) or not MONEY.fullmatch(value):
        raise ValueError(
            "Amounts must be decimal strings with two places and at most 12 integer digits."
        )
    amount = Decimal(value)
    if not signed and amount < 0:
        raise ValueError(
            "Transaction amounts must be nonnegative; use direction for cash movement."
        )
    return amount


def _date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Dates must use YYYY-MM-DD.")
    return date.fromisoformat(value)


def _timestamp(value):
    if not isinstance(value, str):
        raise ValueError("Timestamps must be ISO 8601 strings with a UTC offset.")
    timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if timestamp.tzinfo is None:
        raise ValueError("Timestamps require a UTC offset.")
    return timestamp.astimezone(timezone.utc)


def evaluate(request):
    """Return a serializable run result; invalid input never yields a forecast."""
    # Caller arithmetic settings must not change this policy's cash calculations.
    with localcontext(Context(prec=28)):
        return _evaluate(request)


def _evaluate(request):
    result = {
        "schema_version": "1.0",
        "policy_version": POLICY_VERSION,
        "run_id": request.get("run_id")
        if isinstance(request, dict) and isinstance(request.get("run_id"), str)
        else None,
        "status": "invalid_request",
        "missing_selection": [],
        "gaps": [],
        "warnings": [],
        "forecast": [],
        "audit": {"calculation_performed": False, "source_ids": []},
    }

    def gap(code, message):
        result["gaps"].append({"code": code, "message": message})

    try:
        if not isinstance(request, dict):
            raise ValueError("The request must be a JSON object.")
        if not isinstance(request.get("run_id"), str) or not request["run_id"].strip():
            raise ValueError("A nonempty run_id is required.")
        intent = request.get("intent")
        selection = request.get("selection", {})
        if not isinstance(selection, dict):
            raise ValueError("selection must be an object.")
        if intent == "generate_cash_forecast":
            required = ("workbook", "forecast_horizon", "entity", "currency")
        elif intent == "explain_variance":
            required = ("baseline_run_id", "comparison_run_id")
        else:
            raise ValueError("Unsupported intent.")
        # Caller-supplied required_selection/constraints cannot weaken this gate.
        result["missing_selection"] = [key for key in required if not selection.get(key)]
        if result["missing_selection"]:
            result["status"] = "needs_selection"
            result["message"] = (
                "Select the listed fields before execution. No values were calculated."
            )
            return result
        if intent == "explain_variance":
            raise ValueError(
                "Variance calculation is a documented integration boundary, not implemented in this demo."
            )
        if selection["workbook"] != WORKBOOK:
            raise ValueError("Select the approved synthetic workbook.")
        if selection["entity"] != "Demo_Entity" or selection["currency"] != "USD":
            raise ValueError(
                "This demo supports only Demo_Entity and USD; no entity consolidation or FX."
            )
        horizon = selection["forecast_horizon"]
        start, end = _date(horizon["start"]), _date(horizon["end"])
        if not 0 <= (end - start).days < 31:
            raise ValueError("The inclusive horizon must contain 1 to 31 calendar days.")
        days = [start + timedelta(days=offset) for offset in range((end - start).days + 1)]
        as_of = _timestamp(request["as_of"])
        inputs = request["inputs"]
        if not isinstance(inputs, dict):
            raise ValueError("inputs must be an object.")
        sources = inputs["sources"]
        transactions = inputs["transactions"]
        if not isinstance(sources, list) or not isinstance(transactions, list):
            raise ValueError("sources and transactions must be arrays.")
        source_ids = set()
        for source in sources:
            source_id = source["source_id"]
            if not isinstance(source_id, str) or not source_id.strip() or source_id in source_ids:
                raise ValueError("Source IDs must be nonempty and unique.")
            source_ids.add(source_id)
            if source.get("approved") is not True:
                gap("unapproved_source", f"Source {source_id} lacks approval.")
            for key in ("workbook", "entity", "currency"):
                if source.get(key) != selection[key]:
                    gap(
                        "source_scope_mismatch",
                        f"Source {source_id} does not match selected {key}.",
                    )
            age = as_of - _timestamp(source["updated_at"])
            if age < timedelta(0) or age > MAX_SOURCE_AGE:
                gap(
                    "source_freshness",
                    f"Source {source_id} is future-dated or older than 24 hours at as_of.",
                )
        result["audit"]["source_ids"] = sorted(source_ids)
        result["selection"] = selection.copy()
        result["as_of"] = request["as_of"]

        def check_reference(record):
            if record.get("source_id") not in source_ids:
                gap(
                    "unknown_source",
                    "An input references a source absent from the approved snapshot catalog.",
                )

        opening = inputs.get("opening_balance")
        opening_amount = None
        if not isinstance(opening, dict):
            gap(
                "missing_opening_balance",
                "An approved opening balance is required; partial balance forecasts are disabled.",
            )
        else:
            opening_amount = _money(opening["amount"], signed=True)
            check_reference(opening)
            if _date(opening["date"]) != start:
                gap(
                    "opening_date_mismatch",
                    "Opening balance date must match the first forecast date.",
                )
        coverage = inputs["coverage_dates"]
        if not isinstance(coverage, list):
            raise ValueError("coverage_dates must be an array.")
        covered = [_date(value) for value in coverage]
        if len(covered) != len(set(covered)) or set(covered) != set(days):
            gap(
                "incomplete_coverage",
                "Coverage must explicitly attest every horizon date exactly once, with no extra dates.",
            )
        seen = set()
        parsed = []
        for item in transactions:
            item_id = item["id"]
            if not isinstance(item_id, str) or not item_id.strip() or item_id in seen:
                gap("duplicate_or_invalid_id", "Transaction IDs must be nonempty and unique.")
            seen.add(item_id)
            check_reference(item)
            day = _date(item["date"])
            amount = _money(item["amount"])
            if day not in days:
                gap(
                    "date_outside_horizon",
                    f"Transaction {item_id} falls outside the selected horizon.",
                )
            if item["direction"] not in ("inflow", "outflow"):
                raise ValueError("direction must be inflow or outflow.")
            label = item["classification"]
            expected_label = "actual" if day <= as_of.date() else "forecast"
            if label != expected_label:
                gap(
                    "classification_mismatch",
                    f"Transaction {item_id} must be labeled {expected_label} relative to UTC as_of.",
                )
            if label == "forecast" and (
                not isinstance(item.get("assumption"), str) or not item["assumption"].strip()
            ):
                gap(
                    "missing_assumption",
                    f"Forecast transaction {item_id} requires a finance-owned timing assumption.",
                )
            if amount > OUTLIER_THRESHOLD:
                result["warnings"].append(
                    {
                        "code": "large_transaction",
                        "transaction_id": item_id,
                        "message": "Amount exceeds the illustrative USD 50000.00 review threshold.",
                    }
                )
            parsed.append((item, day, amount))
        if result["gaps"]:
            result["status"] = "blocked_validation"
            result["message"] = (
                "Resolve the reported gaps and submit a new snapshot. No values were calculated."
            )
            return result
        balance = opening_amount
        for day in days:
            items = [(item, amount) for item, item_day, amount in parsed if item_day == day]
            inflows = sum(
                (amount for item, amount in items if item["direction"] == "inflow"), Decimal("0.00")
            )
            outflows = sum(
                (amount for item, amount in items if item["direction"] == "outflow"),
                Decimal("0.00"),
            )
            ending = balance + inflows - outflows
            result["forecast"].append(
                {
                    "date": day.isoformat(),
                    "beginning_balance": f"{balance:.2f}",
                    "inflows": f"{inflows:.2f}",
                    "outflows": f"{outflows:.2f}",
                    "net_change": f"{inflows - outflows:.2f}",
                    "ending_balance": f"{ending:.2f}",
                    "classification": "actual" if day <= as_of.date() else "forecast",
                    "transaction_ids": sorted(item["id"] for item, _ in items),
                    "source_ids": sorted(
                        {opening["source_id"]} | {item["source_id"] for item, _ in items}
                    ),
                }
            )
            if ending < 0:
                result["warnings"].append(
                    {
                        "code": "negative_balance",
                        "date": day.isoformat(),
                        "message": "Projected cash is below zero; finance review is required.",
                    }
                )
            balance = ending
        lowest = min(result["forecast"], key=lambda row: Decimal(row["ending_balance"]))
        result["summary"] = {
            "lowest_balance": lowest["ending_balance"],
            "lowest_balance_date": lowest["date"],
            "closing_balance": f"{balance:.2f}",
            "currency": "USD",
            "confidence_note": "Synthetic scheduled amounts; timing assumptions are not probability estimates.",
        }
        result["audit"]["calculation_performed"] = True
        result["status"] = "completed_with_warnings" if result["warnings"] else "completed"
        return result
    except (KeyError, TypeError, ValueError, OverflowError) as error:
        gap("invalid_contract", f"Invalid input: {error}")
        result["status"] = "invalid_request"
        result["forecast"] = []
        result["audit"]["calculation_performed"] = False
        return result
