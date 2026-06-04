"""Default user cohort profiles — placeholder behaviors until product data."""

from __future__ import annotations

from typing import List

from simulation.config import UserSegmentConfig


def default_segments_for_dau(dau: int) -> List[UserSegmentConfig]:
    """Split DAU across six cohorts (approximate shares)."""
    shares = {
        "free_casual": 0.45,
        "free_engaged": 0.25,
        "paid_light": 0.12,
        "paid_heavy": 0.08,
        "pro_subscriber": 0.05,
        "abusive_farmer": 0.05,
    }
    profiles = {
        "free_casual": dict(
            name_en="Free Casual",
            name_fa="رایگان معمولی",
            daily_login_prob=0.35,
            attempts_mean=2.0,
            purchase_prob=0.0,
            paid_energy_share=0.0,
            expected_percentile="valid_completion",
            trust_tier="verified",
            wheel_spin_prob=0.2,
        ),
        "free_engaged": dict(
            name_en="Free Engaged",
            name_fa="رایگان فعال",
            daily_login_prob=0.65,
            attempts_mean=5.0,
            purchase_prob=0.02,
            paid_energy_share=0.05,
            expected_percentile="top_50",
            trust_tier="verified",
            wheel_spin_prob=0.5,
        ),
        "paid_light": dict(
            name_en="Paid Light",
            name_fa="پرداختی سبک",
            daily_login_prob=0.55,
            attempts_mean=6.0,
            purchase_prob=0.15,
            avg_spend_toman=150_000,
            paid_energy_share=0.4,
            expected_percentile="top_25",
            trust_tier="verified",
            wheel_spin_prob=0.6,
        ),
        "paid_heavy": dict(
            name_en="Paid Heavy",
            name_fa="پرداختی سنگین",
            daily_login_prob=0.70,
            attempts_mean=10.0,
            purchase_prob=0.35,
            avg_spend_toman=400_000,
            paid_energy_share=0.75,
            expected_percentile="top_10",
            trust_tier="verified",
            wheel_spin_prob=0.8,
        ),
        "pro_subscriber": dict(
            name_en="Pro Subscriber",
            name_fa="اشتراک Pro",
            daily_login_prob=0.75,
            attempts_mean=8.0,
            purchase_prob=0.10,
            avg_spend_toman=199_000,
            paid_energy_share=0.3,
            pro_subscriber=True,
            expected_percentile="top_25",
            trust_tier="verified",
            wheel_spin_prob=0.7,
        ),
        "abusive_farmer": dict(
            name_en="Abusive Farmer",
            name_fa="سوءاستفاده‌گر",
            daily_login_prob=0.90,
            attempts_mean=12.0,
            purchase_prob=0.01,
            paid_energy_share=0.02,
            expected_percentile="top_50",
            trust_tier="suspicious",
            fraud_rejection_rate=0.25,
            wheel_spin_prob=0.95,
            coin_spend_prob=0.05,
        ),
    }

    segments: List[UserSegmentConfig] = []
    allocated = 0
    ids = list(shares.keys())
    for i, seg_id in enumerate(ids):
        if i == len(ids) - 1:
            count = max(0, dau - allocated)
        else:
            count = int(dau * shares[seg_id])
            allocated += count
        p = profiles[seg_id]
        segments.append(
            UserSegmentConfig(
                id=seg_id,
                user_count=count,
                **p,
            )
        )
    return segments
