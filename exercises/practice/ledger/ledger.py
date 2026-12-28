# -*- coding: utf-8 -*-
from datetime import datetime
from dataclasses import dataclass


@dataclass(frozen=True)
class LedgerEntry:
    date: datetime
    description: str
    change: int # stored in cents

@dataclass(frozen=True)
class LocaleConfig:
    headers: tuple[str, str, str]
    date_format: str
    thousands_sep: str
    decimal_sep: str
    negative_style: str # "parens" or "minus_after_symbol"

CURRENCY_SYMBOLS = {
    "USD": "$",
    "EUR": "€",
}

LOCALE_CONFIG = {
    "en_US": LocaleConfig(
        headers=("Date", "Description", "Change"),
        date_format="%m/%d/%Y",
        thousands_sep=",",
        decimal_sep=".",
        negative_style="parens",
    ),
    "nl_NL": LocaleConfig(
        headers=("Datum", "Omschrijving", "Verandering"),
        date_format="%d-%m-%Y",
        thousands_sep=".",
        decimal_sep=",",
        negative_style="minus_after_symbol",
    ),
}

DATE_WIDTH = 10
DESCRIPTION_WIDTH = 25
CHANGE_WIDTH = 13


def create_entry(date, description, change):
    return LedgerEntry(
        date = datetime.strptime(date, "%Y-%m-%d"),
        description = description,
        change=change,
    )


def _format_description(description):
    if len(description) > DESCRIPTION_WIDTH:
        return f"{description[: DESCRIPTION_WIDTH - 3]}..."
    return f"{description:<{DESCRIPTION_WIDTH}}"


def _group_thousands(value, sep):
    digits = str(value)
    parts = []
    for end in range(len(digits), 0, -3):
        start = max(0, end - 3)
        parts.append(digits[start:end])
    return sep.join(reversed(parts))


def _format_change(change, currency, config):
    symbol = CURRENCY_SYMBOLS[currency]
    is_negative = change < 0
    abs_change = abs(change)
    major = abs_change // 100
    minor = f"{abs_change % 100:02d}"
    major_str = _group_thousands(major, config.thousands_sep)

    if config.negative_style == "parens":
        prefix = "(" if is_negative else ""
        suffix = ")" if is_negative else " "
        formatted = f"{prefix}{symbol}{major_str}{config.decimal_sep}{minor}{suffix}"
    else:
        minus = "-" if is_negative else ""
        formatted = f"{symbol} {minus}{major_str}{config.decimal_sep}{minor} "

    return f"{formatted:>{CHANGE_WIDTH}}"


def format_entries(currency, locale, entries):
    config = LOCALE_CONFIG[locale]
    h_date, h_desc, h_change = config.headers
    lines = [
        f"{h_date:<{DATE_WIDTH}} | {h_desc:<{DESCRIPTION_WIDTH}} | {h_change:<{CHANGE_WIDTH}}"
    ]

    ordered = sorted(entries, key=lambda e: (e.date, e.change, e.description))
    for entry in ordered:
        date_str = entry.date.strftime(config.date_format)
        desc_str = _format_description(entry.description)
        change_str = _format_change(entry.change, currency, config)
        lines.append(f"{date_str} | {desc_str} | {change_str}")
    return "\n".join(lines)
