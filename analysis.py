"""Recalculate every number in the case study from the CSV files in data/.

Run:  python analysis.py
Needs only the Python standard library.
"""
import csv
from pathlib import Path

DATA = Path(__file__).parent / "data"


def load(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def weighted(rows, field):
    """Average per invoice: each step counts in proportion to `share`,
    the fraction of invoices that go through it (0.20 = one in five)."""
    return sum(float(r[field]) * float(r["share"]) for r in rows)


def summarise(rows):
    approve = [r for r in rows if r["stage"] == "approve"]
    touch = weighted(rows, "touch_min")
    approve_touch = weighted(approve, "touch_min")
    approve_lead_h = weighted(approve, "wait_h") + approve_touch / 60
    total_lead_h = weighted(rows, "wait_h") + touch / 60
    by_type = {}
    for r in rows:
        by_type[r["value_type"]] = by_type.get(r["value_type"], 0) + float(r["touch_min"]) * float(r["share"])
    return {
        "steps": len(rows),
        "touch_min": touch,
        "approve_days": approve_lead_h / 24,
        "lead_days": total_lead_h / 24,
        # Process cycle efficiency of the approval stage: hands-on time / elapsed time.
        # The payment stage is left out because its wait is set by the payment calendar.
        "efficiency": (approve_touch / 60) / approve_lead_h,
        "by_type": by_type,
    }


def main():
    a = {r["name"]: float(r["value"]) for r in load("assumptions.csv")}
    as_is = summarise(load("as-is-process.csv"))
    to_be = summarise(load("to-be-process.csv"))

    n = a["invoices_per_month"]
    rate = a["staff_cost_per_hour"]
    hours_as_is = n * as_is["touch_min"] / 60
    hours_to_be = n * to_be["touch_min"] / 60
    saved_hours = hours_as_is - hours_to_be
    monthly_saving = saved_hours * rate
    monthly_net = monthly_saving - a["monthly_tool_cost"]
    annual_net = monthly_net * 12
    payback_months = a["one_off_cost"] / monthly_net
    year1_cost = a["one_off_cost"] + a["monthly_tool_cost"] * 12
    roi_year1 = (monthly_saving * 12 - year1_cost) / year1_cost

    print(f"{'':28}{'As-is':>10}{'To-be':>10}{'Change':>10}")
    for label, key, fmt in [
        ("Steps", "steps", "{:.0f}"),
        ("Touch time (min/invoice)", "touch_min", "{:.1f}"),
        ("Receipt to approval (days)", "approve_days", "{:.1f}"),
        ("Receipt to payment (days)", "lead_days", "{:.1f}"),
        ("Approval cycle efficiency", "efficiency", "{:.2%}"),
    ]:
        x, y = as_is[key], to_be[key]
        change = (y - x) / x
        print(f"{label:28}{fmt.format(x):>10}{fmt.format(y):>10}{change:>10.0%}")

    print("\nTouch time by value type (min/invoice)")
    for t in ("VA", "BVA", "NVA"):
        print(f"  {t:4} as-is {as_is['by_type'].get(t, 0):5.1f}   to-be {to_be['by_type'].get(t, 0):5.1f}")

    print("\nBusiness case")
    print(f"  Staff hours per month     {hours_as_is:7.1f} -> {hours_to_be:6.1f}  (saves {saved_hours:.1f} h)")
    print(f"  Staff cost saving / month ${monthly_saving:,.0f}")
    print(f"  Net saving / month        ${monthly_net:,.0f}  (after ${a['monthly_tool_cost']:.0f} tools)")
    print(f"  Net saving / year         ${annual_net:,.0f}")
    print(f"  One-off cost              ${a['one_off_cost']:,.0f}")
    print(f"  Payback                   {payback_months:.1f} months")
    print(f"  Year-1 ROI                {roi_year1:.0%}")
    late_as_is = n * a["late_payment_rate_as_is"]
    late_to_be = n * a["late_payment_rate_to_be"]
    print(f"  Late invoices / month     {late_as_is:.0f} -> {late_to_be:.0f}")

    print("\nSensitivity: payback in months")
    minutes_saved = as_is["touch_min"] - to_be["touch_min"]
    rates = (6, 10, 14)
    print("  invoices/month " + "".join(f"{'$' + str(r) + '/h':>9}" for r in rates))
    for volume in (250, 400, 600):
        cells = []
        for r in rates:
            net = volume * minutes_saved / 60 * r - a["monthly_tool_cost"]
            cells.append(f"{a['one_off_cost'] / net:9.1f}" if net > 0 else f"{'never':>9}")
        print(f"  {volume:<14}" + "".join(cells))


if __name__ == "__main__":
    main()
