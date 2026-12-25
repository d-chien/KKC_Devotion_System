from datetime import date, datetime, timedelta, timezone

TAIPEI = timezone(timedelta(hours=8))


def today_in_taipei() -> date:
    return datetime.now(TAIPEI).date()


def to_date(value):
    """DevotionDate is stored as midnight UTC of the calendar day."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str) and value:
        return date.fromisoformat(value[:10])
    return None


def _summarize(rows):
    categories = {}
    for _, amount, category in rows:
        categories[category] = categories.get(category, 0) + amount
    return {
        "total_amount": sum(amount for _, amount, _ in rows),
        "total_count": len(rows),
        "category_distribution": categories,
    }


def build_dashboard(records, year, week_of):
    """
    records: iterable of Devotion dicts.
    year: calendar year for the cumulative view, 0 for all years.
    week_of: any day inside the wanted week (weeks run Sunday to Saturday).
    """
    rows = []
    for record in records:
        category = record.get('CategoryName') or record.get('CategoryId') or 'Unknown'
        rows.append((to_date(record.get('DevotionDate')), record.get('Amount', 0), category))

    dates = [d for d, _, _ in rows if d]
    selected = [r for r in rows if not year or (r[0] and r[0].year == year)]

    monthly = {}
    for d, amount, _ in selected:
        if d:
            key = f"{d.year}-{d.month:02d}"
            monthly[key] = monthly.get(key, 0) + amount
    running = 0
    monthly_list = []
    for key in sorted(monthly):
        running += monthly[key]
        monthly_list.append({"month": key, "amount": monthly[key], "cumulative": running})

    start = week_of - timedelta(days=(week_of.weekday() + 1) % 7)
    days = [start + timedelta(days=i) for i in range(7)]
    week_rows = [r for r in rows if r[0] in days]
    previous_days = {d - timedelta(days=7) for d in days}

    week = _summarize(week_rows)
    week.update({
        "start": days[0].isoformat(),
        "end": days[-1].isoformat(),
        "daily": [sum(a for d, a, _ in week_rows if d == day) for day in days],
        "previous_total_amount": sum(a for d, a, _ in rows if d in previous_days),
    })

    cumulative = _summarize(selected)
    return {
        "year": year,
        "years": sorted({d.year for d in dates} | {today_in_taipei().year}, reverse=True),
        "total_amount_all": cumulative["total_amount"],
        "total_count": cumulative["total_count"],
        "category_distribution": cumulative["category_distribution"],
        "monthly": monthly_list,
        "week": week,
        "latest_date": max(dates).isoformat() if dates else None,
    }
