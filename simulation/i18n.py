"""Bilingual UI strings (EN / FA)."""

from __future__ import annotations

from typing import Literal

LangMode = Literal["en", "fa", "both"]


def t(key: str, lang: LangMode) -> str:
    entry = STRINGS.get(key, {"en": key, "fa": key})
    en, fa = entry["en"], entry["fa"]
    if lang == "en":
        return en
    if lang == "fa":
        return fa
    return f"{en} / {fa}"


def label(key: str, lang: LangMode) -> str:
    return t(key, lang)


STRINGS = {
    "app_title": {"en": "Neuroland Economy Simulator", "fa": "شبیه‌ساز اقتصاد نورولند"},
    "app_subtitle": {
        "en": "3 steps: pick a scenario → run → read results & export",
        "fa": "۳ مرحله: سناریو → اجرا → نتایج و خروجی",
    },
    "disclaimer": {
        "en": "Planning tool only — not a guaranteed revenue forecast.",
        "fa": "فقط ابزار برنامه‌ریزی — پیش‌بینی قطعی درآمد نیست.",
    },
    "run_sim": {"en": "Run simulation", "fa": "اجرای شبیه‌سازی"},
    "export_all": {"en": "Download full report (ZIP)", "fa": "دانلود گزارش کامل (ZIP)"},
    "scenario": {"en": "Scenario", "fa": "سناریو"},
    "language": {"en": "Language", "fa": "زبان"},
    "step1": {"en": "1. Quick setup", "fa": "۱. تنظیم سریع"},
    "step2": {"en": "2. Advanced settings (optional)", "fa": "۲. تنظیمات پیشرفته (اختیاری)"},
    "step3": {"en": "3. Results", "fa": "۳. نتایج"},
    "dau": {"en": "Daily active users (DAU)", "fa": "کاربران فعال روزانه"},
    "paying_pct": {"en": "Paying users (%)", "fa": "کاربران پرداختی (٪)"},
    "arppu": {"en": "Avg spend per payer / month (Toman)", "fa": "میانگین خرید ماهانه پرداختی (تومان)"},
    "sim_days": {"en": "Days to simulate", "fa": "روزهای شبیه‌سازی"},
    "mc_runs": {"en": "Monte Carlo runs (accuracy)", "fa": "تکرار مونت‌کارلو (دقت)"},
    "status_healthy": {"en": "Economy looks sustainable", "fa": "اقتصاد پایدار به نظر می‌رسد"},
    "status_warning": {"en": "Needs tuning — see checks below", "fa": "نیاز به تنظیم — موارد زیر را ببینید"},
    "monthly_revenue": {"en": "Est. monthly revenue", "fa": "درآمد ماهانه تقریبی"},
    "coin_health": {"en": "Coin balance (mint ÷ spend)", "fa": "تعادل کوین (صدور ÷ خرج)"},
    "wheel_health": {"en": "Wheel sink ratio", "fa": "نسبت sink گردونه"},
    "warnings_count": {"en": "Issues found", "fa": "مشکلات یافت‌شده"},
    "no_results": {
        "en": "Press **Run simulation** in the sidebar to see results here.",
        "fa": "در نوار کناری **اجرای شبیه‌سازی** را بزنید.",
    },
    "conservative": {"en": "Conservative (small)", "fa": "محافظه‌کار (کوچک)"},
    "base": {"en": "Base (medium)", "fa": "پایه (متوسط)"},
    "aggressive": {"en": "Aggressive (large)", "fa": "تهاجمی (بزرگ)"},
    "show_charts": {"en": "Show charts", "fa": "نمایش نمودارها"},
    "show_details": {"en": "Show all numbers", "fa": "نمایش همه اعداد"},
    "show_cohorts": {"en": "Edit user groups", "fa": "ویرایش گروه‌های کاربر"},
    "show_economy": {"en": "Energy, coins, wheel, league", "fa": "انرژی، کوین، گردونه، لیگ"},
    "show_fees": {"en": "Fees & developer share", "fa": "کارمزد و سهم توسعه‌دهنده"},
    "autotune_title": {"en": "Auto-tune suggestions", "fa": "پیشنهاد تنظیم خودکار"},
    "autotune_help": {
        "en": "Based on your last simulation — pick a goal, review changes, then apply and re-run.",
        "fa": "بر اساس آخرین شبیه‌سازی — هدف را انتخاب کنید، پیشنهادها را ببینید، اعمال و دوباره اجرا کنید.",
    },
    "autotune_goal": {"en": "Tune goal", "fa": "هدف تنظیم"},
    "goal_balanced": {"en": "Balanced (fix issues first)", "fa": "متعادل (اول رفع مشکلات)"},
    "goal_revenue": {"en": "More revenue", "fa": "درآمد بیشتر"},
    "goal_appeal": {"en": "More user appeal", "fa": "جذابیت بیشتر برای کاربر"},
    "goal_sustainability": {"en": "Maximum sustainability", "fa": "حداکثر پایداری"},
    "autotune_apply": {"en": "Apply suggestions & re-run", "fa": "اعمال پیشنهادها و اجرای مجدد"},
    "autotune_apply_only": {"en": "Apply to settings (no re-run)", "fa": "فقط اعمال روی تنظیمات"},
    "autotune_none": {
        "en": "No changes suggested — economy looks good for this goal.",
        "fa": "پیشنهادی نیست — برای این هدف اقتصاد خوب است.",
    },
}

# Human-readable flag labels
FLAG_LABELS = {
    "coin_inflation_warning": {
        "en": "Coin inflation too high",
        "fa": "تورم نوروکوین زیاد است",
    },
    "cash_budget_warning": {
        "en": "Cash prizes exceed budget",
        "fa": "جایزه نقدی از بودجه بیشتر است",
    },
    "developer_payout_warning": {
        "en": "Developer payout too high",
        "fa": "پرداخت توسعه‌دهنده زیاد است",
    },
    "pay_to_win_warning": {
        "en": "Paid users dominate league",
        "fa": "پرداختی‌ها لیگ را قبضه کرده‌اند",
    },
    "energy_shortage_warning": {
        "en": "Free users run out of energy",
        "fa": "کاربران رایگان انرژی کم می‌آورند",
    },
    "wheel_sink_warning": {
        "en": "Wheel rewards out of safe range",
        "fa": "پاداش گردونه خارج از محدوده امن",
    },
    "farming_warning": {
        "en": "Possible coin farming",
        "fa": "احتمال فارم کوین",
    },
}

TUNING_HINTS = {
    "coin_inflation_warning": {
        "en": "Lower daily coin cap or raise stars-per-coin; make the wheel/store burn more coins.",
        "fa": "سقف کوین را کم کنید یا گردونه/فروشگاه را سخت‌تر کنید.",
    },
    "cash_budget_warning": {
        "en": "Lower prize % of revenue or turn off cash prizes.",
        "fa": "درصد جایزه از درآمد را کم کنید.",
    },
    "developer_payout_warning": {
        "en": "Lower developer %; count only paid energy.",
        "fa": "سهم توسعه‌دهنده را کم کنید.",
    },
    "pay_to_win_warning": {
        "en": "Keep league daily cap equal for free and paid users.",
        "fa": "سقف لیگ رایگان و پرداختی یکسان باشد.",
    },
    "energy_shortage_warning": {
        "en": "Give more free daily energy or cheaper attempts.",
        "fa": "انرژی رایگان روزانه یا هزینه تلاش را کم کنید.",
    },
    "wheel_sink_warning": {
        "en": "Adjust wheel so reward value is 45–70% of spin cost.",
        "fa": "ارزش پاداش گردونه ۴۵ تا ۷۰٪ هزینه چرخش باشد.",
    },
    "farming_warning": {
        "en": "Block suspicious users from earning; tighten daily caps.",
        "fa": "محدودیت برای کاربران مشکوک و سقف روزانه.",
    },
}

__all__ = ["STRINGS", "FLAG_LABELS", "TUNING_HINTS", "t", "label", "LangMode"]
