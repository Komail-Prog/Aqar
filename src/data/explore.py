"""
explore.py — أول قراءة استكشافية لملف ربع واحد.
الهدف: حسم الترميز الصحيح للعربية قبل دمج كل الأرباع.
"""
import pandas as pd
from pathlib import Path

# مسار ملف واحد للاختبار (الأحدث، المُتحقَّق منه سابقاً)
SAMPLE = Path("data/raw/2026_Q2.csv")

print("=" * 70)
print(f"اختبار الترميز على: {SAMPLE.name}")
print("=" * 70)

# نجرّب الترميزات الثلاثة الأكثر احتمالاً للعربي
for enc in ["utf-8-sig", "utf-8", "cp1256"]:
    print(f"\n{'─' * 70}")
    print(f"الترميز: {enc}")
    print("─" * 70)
    try:
        df = pd.read_csv(SAMPLE, encoding=enc, nrows=3)
        print(f"✓ نجح — عدد الأعمدة: {df.shape[1]}")
        print("\nأسماء الأعمدة:")
        for i, col in enumerate(df.columns):
            print(f"  [{i}] {col}")
        print("\nأول 3 صفوف:")
        print(df.to_string())
    except Exception as e:
        print(f"✗ فشل — {type(e).__name__}: {e}")