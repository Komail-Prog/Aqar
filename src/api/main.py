"""
main.py — خدمة تنبؤ أسعار العقارات (FastAPI).
تحمّل نموذج LightGBM وتطبّق نفس تحويلات التدريب على المدخلات الجديدة.
"""
import numpy as np
import pandas as pd
import joblib
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel, Field

# ── تحميل النموذج والملحقات (مرة واحدة عند بدء التشغيل) ──
MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
model = joblib.load(MODEL_DIR / "lgb_model.pkl")
feature_cols = joblib.load(MODEL_DIR / "feature_cols.pkl")
te_maps = joblib.load(MODEL_DIR / "te_maps.pkl")

app = FastAPI(title="Aqar — Saudi Real Estate Price Predictor", version="1.0")

# ── نموذج المدخلات (Pydantic يتحقق من الصحّة تلقائياً) ──
class PropertyInput(BaseModel):
    region: str = Field(..., description="المنطقة، مثل: منطقة الرياض")
    city: str = Field(..., description="المدينة، مثل: الرياض")
    district: str = Field(..., description="الحي، مثل: النرجس")
    property_type: str = Field(..., description="سكني / تجاري / زراعي")
    area: float = Field(..., gt=0, description="المساحة بالمتر المربع")
    year: int = Field(2026, description="سنة الصفقة")
    quarter: int = Field(2, ge=1, le=4, description="الربع (1-4)")

# ── دالة التحويل: تبني صف الميزات من المدخلات (نفس منطق التدريب) ──
def build_features(inp: PropertyInput) -> pd.DataFrame:
    # نبدأ بصف أصفار لكل الميزات
    row = {col: 0 for col in feature_cols}

    # الميزات الرقمية
    row["area_num"] = inp.area
    row["year"] = inp.year
    row["quarter"] = inp.quarter
    # time_index: نحسبه من السنة والربع (نفس ترتيب التدريب: 2024_Q3=0)
    quarter_order = {(2024,3):0,(2024,4):1,(2025,1):2,(2025,2):3,
                     (2025,3):4,(2025,4):5,(2026,1):6,(2026,2):7}
    row["time_index"] = quarter_order.get((inp.year, inp.quarter), 7)  # افتراضي: الأحدث

    # target encoding للمدينة والحي (من الخرائط المحفوظة)
    for col, val in [("المدينة", inp.city), ("district", inp.district)]:
        m = te_maps[col]["map"]
        g = te_maps[col]["global_mean"]
        row[f"{col}_te"] = m.get(val, g)  # غير معروف → المتوسط العام

    # one-hot للنوع
    type_col = f"type_{inp.property_type}"
    if type_col in row:
        row[type_col] = 1

    # one-hot للمنطقة
    region_col = f"region_{inp.region}"
    if region_col in row:
        row[region_col] = 1

    # نبني DataFrame بترتيب الميزات الصحيح
    return pd.DataFrame([row])[feature_cols]

# ── نقاط النهاية (endpoints) ──
@app.get("/")
def health():
    return {"status": "ok", "service": "Aqar price predictor"}

@app.post("/predict")
def predict(inp: PropertyInput):
    X = build_features(inp)
    pred_log = model.predict(X)[0]
    pred_price = float(np.exp(pred_log))
    return {
        "predicted_price_sar": round(pred_price, 2),
        "predicted_log": round(float(pred_log), 4),
        "input": inp.model_dump(),
    }
