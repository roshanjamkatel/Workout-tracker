"""Turn a plan template into a day-by-day schedule starting at Day 1."""

from datetime import date, datetime
from typing import Dict, List, Optional


def _span(key: str) -> Optional[range]:
    """Parse keys like 'weeks_1_7', 'day_3' or 'day_6_7' into an inclusive range."""
    nums = [int(p) for p in key.split("_") if p.isdigit()]
    if not nums:
        return None
    return range(nums[0], nums[-1] + 1)


def _phase_for_week(weeks: Dict, week: int) -> Optional[Dict]:
    last = None
    for key, phase in weeks.items():
        span = _span(key)
        if span and week in span:
            return phase
        last = phase
    return last  # past the defined phases: keep repeating the final one


def _workout_for(phase: Optional[Dict], day_in_week: int) -> Optional[Dict]:
    if not phase:
        return None
    for key, day in phase.get("days", {}).items():
        span = _span(key)
        if span and day_in_week in span and day.get("exercises"):
            return day
    return None


def build_schedule(plan_data: Dict, start: date) -> List[Dict]:
    """Return one entry per calendar day: day number, date, phase and workout (None = rest)."""
    weeks = plan_data.get("weeks", {})
    total_days = int(plan_data.get("duration_weeks", 1)) * 7
    schedule = []
    for n in range(1, total_days + 1):
        week, day_in_week = (n - 1) // 7 + 1, (n - 1) % 7 + 1
        phase = _phase_for_week(weeks, week)
        workout = _workout_for(phase, day_in_week)
        schedule.append(
            {
                "day": n,
                "week": week,
                "date": start.fromordinal(start.toordinal() + n - 1),
                "phase": phase.get("name", "") if phase else "",
                "workout": workout,
            }
        )
    return schedule


def get_start_date(plan_data: Dict) -> date:
    raw = plan_data.get("start_date")
    try:
        return datetime.strptime(raw, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return date.today()


def current_day_number(plan_data: Dict, today: Optional[date] = None) -> int:
    """Day 1 is the start date; negative/zero means the plan hasn't begun."""
    today = today or date.today()
    return (today - get_start_date(plan_data)).days + 1
