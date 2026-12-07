#!/usr/bin/env python3
"""Print a compact, dependency-free build and price status report."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    with (ROOT / name).open() as file:
        return json.load(file)


def money(value):
    return "—" if value is None else f"${value:,.0f}"


def age_hours(timestamp, reference):
    if not timestamp:
        return None
    return (reference - datetime.fromisoformat(timestamp)).total_seconds() / 3600


def is_fresh(timestamp, source, reference):
    hours = age_hours(timestamp, reference)
    if hours is None:
        return False
    return hours < (216 if source == "pricify" else 48)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", dest="as_json", help="emit machine-readable JSON")
    args = parser.parse_args()

    parts_data = load("parts.json")
    prices_data = load("prices.json")
    parts = {part["id"]: part for part in parts_data["parts"]}
    prices = prices_data.get("parts", {})
    extras_total = sum(extra["fixed_price"] for extra in parts_data.get("extras", []) if extra.get("in_build", True))
    build_parts = [part for part in parts.values() if part.get("in_build", True)]
    selected_gpu = next(
        (part for part in build_parts if part.get("category") == "video card"),
        None,
    )
    summary_gpu = selected_gpu or parts.get("gpu")
    base_parts = [part for part in build_parts if part.get("category") != "video card"]
    base_total = sum(prices.get(part["id"], {}).get("lowest_price", 0) or 0 for part in base_parts)
    base_total += extras_total
    gpu_price = prices.get(summary_gpu["id"], {}).get("lowest_price") if summary_gpu else None
    build_total = base_total + (gpu_price or 0) if selected_gpu else base_total
    with_gpu_total = build_total if selected_gpu else (
        base_total + gpu_price if gpu_price is not None else None
    )
    missing_build_prices = [
        part["name"] for part in build_parts
        if prices.get(part["id"], {}).get("lowest_price") is None
    ]

    reference = datetime.now(timezone.utc)
    stale = []
    missing = []
    movers = []
    for part_id, part in parts.items():
        result = prices.get(part_id, {})
        lowest = result.get("lowest_price")
        if lowest is None:
            missing.append(part["name"])
        fetched_at = result.get("fetched_at", {})
        fresh_sources = [
            source for source, value in result.items()
            if source in fetched_at
            and source in {"newegg", "microcenter", "amazon", "amazon_3p", "pricify"}
            and value is not None
            and is_fresh(fetched_at[source], source, reference)
        ]
        if lowest is not None and not fresh_sources:
            stale.append(part["name"])
        previous = result.get("previous_lowest")
        if previous is not None and lowest is not None and result.get("movement") in {"up", "down"}:
            movers.append({
                "name": part["name"],
                "direction": result["movement"],
                "delta": round(abs(lowest - previous), 2),
                "price": lowest,
            })

    alternatives = []
    for part in parts.values():
        target_id = part.get("alternative_to")
        if not target_id or target_id not in parts:
            continue
        alternative_price = prices.get(part["id"], {}).get("lowest_price")
        target_price = prices.get(target_id, {}).get("lowest_price")
        if alternative_price is not None and target_price is not None:
            alternatives.append({
                "name": part["name"],
                "delta": round(alternative_price - target_price, 2),
            })

    report = {
        "build": parts_data["build"]["name"],
        "budget": parts_data["build"]["budget"],
        "build_total": build_total,
        "base_total": base_total,
        "missing_build_prices": missing_build_prices,
        "selected_gpu": selected_gpu["name"] if selected_gpu else "Existing RTX 3080",
        "tracked_gpu": summary_gpu["name"] if summary_gpu else None,
        "selected_gpu_price": gpu_price,
        "with_gpu_total": with_gpu_total,
        "budget_remaining": parts_data["build"]["budget"] - build_total,
        "last_fetched": prices_data.get("last_fetched"),
        "hours_since_fetch": round(age_hours(prices_data.get("last_fetched"), reference) or 0, 1),
        "stale_count": len(stale),
        "stale_parts": stale,
        "missing_count": len(missing),
        "missing_parts": missing,
        "movers": sorted(movers, key=lambda item: item["delta"], reverse=True),
        "alternatives": alternatives,
    }

    if args.as_json:
        print(json.dumps(report, indent=2))
        return

    print(report["build"])
    print(f"Base total:        {money(report['base_total'])} (existing RTX 3080)")
    print(f"With tracked GPU:  {money(report['with_gpu_total'])}")
    print(f"Selected GPU:      {report['selected_gpu']}")
    if gpu_price is not None:
        print(f"GPU price:         {money(gpu_price)}")
    print(f"Budget remaining:  {money(report['budget_remaining'])}")
    print(f"Last fetched:      {report['last_fetched'] or '—'}")
    print(f"Freshness issues:  {report['stale_count']} stale, {report['missing_count']} missing")
    if missing_build_prices:
        print(f"Build total is partial; missing prices: {', '.join(missing_build_prices)}")
    if movers:
        print("Recent movers:")
        for item in report["movers"][:5]:
            print(f"  {item['direction']:>4} {item['name']}: {money(item['delta'])} → {money(item['price'])}")
    if alternatives:
        print("Alternatives:")
        for item in alternatives:
            verb = "costs" if item["delta"] > 0 else "saves"
            print(f"  {item['name']}: {verb} {money(abs(item['delta']))}")


if __name__ == "__main__":
    main()
