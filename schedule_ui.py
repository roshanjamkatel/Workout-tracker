"""Nike Run Club-style daily plan UI: week overview, day detail, check-offs, progress."""

import streamlit as st

from database import get_checkins, set_exercise_done
from plan_schedule import build_schedule, current_day_number, get_start_date


def _total(entry):
    return len(entry["workout"]["exercises"]) if entry["workout"] else 0


def _done(entry, checked):
    return sum(1 for i in range(_total(entry)) if (entry["day"], i) in checked)


def _pct(done, total):
    return int(round(100 * done / total)) if total else 0


def _bar(label, done, total, accent="#42a5f5"):
    pct = _pct(done, total)
    st.markdown(
        f"<div class='md-prog'><div class='row'><span>{label}</span>"
        f"<span>{done}/{total} · {pct}%</span></div>"
        f"<div class='track'><div class='fill' style='width:{pct}%;background:{accent}'></div></div></div>",
        unsafe_allow_html=True,
    )


def _toggle(plan_id, day, idx, key):
    set_exercise_done(plan_id, day, idx, st.session_state[key])


def _open_day(day):
    st.session_state.sched_day = day


def _close_day():
    st.session_state.sched_day = None


def _shift_week(delta, weeks):
    st.session_state.sched_week = min(max(st.session_state.sched_week + delta, 1), weeks)


def render_schedule(plan):
    plan_id = plan["id"]
    plan_data = plan.get("plan_data", {})
    schedule = build_schedule(plan_data, get_start_date(plan_data))
    checked = get_checkins(plan_id)
    total_days = len(schedule)
    weeks = total_days // 7

    today_n = min(max(current_day_number(plan_data), 1), total_days)
    today_entry = schedule[today_n - 1]

    if "sched_week" not in st.session_state or st.session_state.get("sched_plan") != plan_id:
        st.session_state.sched_week = today_entry["week"]
        st.session_state.sched_day = None
        st.session_state.sched_plan = plan_id

    week = st.session_state.sched_week
    week_entries = [e for e in schedule if e["week"] == week]
    plan_done = sum(_done(e, checked) for e in schedule)
    plan_total = sum(_total(e) for e in schedule)
    week_done = sum(_done(e, checked) for e in week_entries)
    week_total = sum(_total(e) for e in week_entries)

    selected = st.session_state.get("sched_day")
    if selected:
        _render_day(plan_id, schedule[selected - 1], checked, today_n)
        return

    st.markdown(
        f"<div class='md-hero'><div class='sub'>{plan['name']}</div>"
        f"<div class='day'>Week {week}</div>"
        f"<div class='sub'>Today is Day {today_n} of {total_days}</div></div>",
        unsafe_allow_html=True,
    )
    _bar("Plan progress", plan_done, plan_total, "#66bb6a")
    _bar(f"Week {week} progress", week_done, week_total)

    c1, c2, c3 = st.columns([1, 2, 1], vertical_alignment="center")
    c1.button(":material/chevron_left:", key="wk_prev", on_click=_shift_week, args=(-1, weeks),
              disabled=week <= 1, use_container_width=True)
    c2.markdown(f"<div class='md-center'>Week {week} of {weeks}</div>", unsafe_allow_html=True)
    c3.button(":material/chevron_right:", key="wk_next", on_click=_shift_week, args=(1, weeks),
              disabled=week >= weeks, use_container_width=True)

    for e in week_entries:
        done, total = _done(e, checked), _total(e)
        is_today = e["day"] == today_n
        if not total:
            status, cls = "Rest", "rest"
        elif done == total:
            status, cls = "✓ Done", "done"
        else:
            status, cls = f"{done}/{total}", ""
        title = e["workout"]["name"] if e["workout"] else "Rest day"
        with st.container(border=True, key=f"day_card_{e['day']}"):
            st.markdown(
                f"<div class='md-day'><div><div class='sub'>"
                f"{'TODAY · ' if is_today else ''}{e['date'].strftime('%a, %b %d')}</div>"
                f"<div class='title'>Day {e['day']} · {title}</div></div>"
                f"<span class='md-chip {cls}'>{status}</span></div>",
                unsafe_allow_html=True,
            )
            if total:
                st.button("Open workout", key=f"open_{e['day']}", on_click=_open_day,
                          args=(e["day"],), use_container_width=True)


def _render_day(plan_id, entry, checked, today_n):
    st.button(":material/arrow_back: Back to overview", key="back", on_click=_close_day)
    done, total = _done(entry, checked), _total(entry)
    st.markdown(
        f"<div class='md-hero'><div class='sub'>Day {entry['day']} · "
        f"{entry['date'].strftime('%A, %b %d')}"
        f"{' · Today' if entry['day'] == today_n else ''}</div>"
        f"<div class='day' style='font-size:1.5rem'>{entry['workout']['name']}</div></div>",
        unsafe_allow_html=True,
    )
    _bar("Today's progress", done, total, "#66bb6a")

    for idx, ex in enumerate(entry["workout"]["exercises"]):
        key = f"chk_{plan_id}_{entry['day']}_{idx}"
        with st.container(border=True):
            st.checkbox(
                f"**{ex['name']}**",
                value=(entry["day"], idx) in checked,
                key=key,
                on_change=_toggle,
                args=(plan_id, entry["day"], idx, key),
            )
            st.markdown(
                f"<span class='md-chip'>{ex.get('sets', '-')} sets</span>"
                f"<span class='md-chip'>{ex.get('reps', '-')} reps</span>"
                f"<span class='md-chip'>rest {ex.get('rest', '90 sec')}</span>",
                unsafe_allow_html=True,
            )
            if ex.get("notes"):
                st.caption(f"💡 {ex['notes']}")

    if total and done == total:
        st.success("🎉 Workout complete!")
