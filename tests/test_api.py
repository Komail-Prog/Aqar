"""
test_api.py — اختبارات آلية لخدمة التنبؤ.
تستخدم TestClient لمحاكاة طلبات HTTP بدون تشغيل خادم فعلي.
"""
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_health():
    """الخدمة حيّة وترجّع status ok."""
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_predict_returns_positive_price():
    """التنبؤ بعقار صحيح يرجّع سعراً موجباً."""
    payload = {
        "region": "منطقة الرياض", "city": "الرياض", "district": "النرجس",
        "property_type": "سكني", "area": 400, "year": 2026, "quarter": 2,
    }
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 200
    price = resp.json()["predicted_price_sar"]
    assert price > 0
    # عقار سكني 400م² في حي راقٍ: نطاق منطقي واسع (مليون-5 مليون)
    assert 500_000 < price < 5_000_000


def test_location_affects_price():
    """المنطق العقاري: حي راقٍ (النرجس) أغلى من منطقة رخيصة (عرعر)."""
    expensive = {
        "region": "منطقة الرياض", "city": "الرياض", "district": "النرجس",
        "property_type": "سكني", "area": 400, "year": 2026, "quarter": 2,
    }
    cheap = {
        "region": "منطقة الحدود الشمالية", "city": "عرعر", "district": "أخرى",
        "property_type": "سكني", "area": 400, "year": 2026, "quarter": 2,
    }
    p_exp = client.post("/predict", json=expensive).json()["predicted_price_sar"]
    p_cheap = client.post("/predict", json=cheap).json()["predicted_price_sar"]
    assert p_exp > p_cheap  # الموقع الأغلى ينتج سعراً أعلى


def test_larger_area_higher_price():
    """المنطق: نفس العقار بمساحة أكبر = سعر أعلى."""
    base = {
        "region": "منطقة الرياض", "city": "الرياض", "district": "النرجس",
        "property_type": "سكني", "year": 2026, "quarter": 2,
    }
    small = client.post("/predict", json={**base, "area": 200}).json()["predicted_price_sar"]
    large = client.post("/predict", json={**base, "area": 600}).json()["predicted_price_sar"]
    assert large > small


def test_invalid_area_rejected():
    """التحقق من المدخلات: مساحة سالبة تُرفض (pydantic)."""
    payload = {
        "region": "منطقة الرياض", "city": "الرياض", "district": "النرجس",
        "property_type": "سكني", "area": -100, "year": 2026, "quarter": 2,
    }
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 422  # Unprocessable Entity


def test_missing_field_rejected():
    """التحقق: حقل ناقص (area) يُرفض."""
    payload = {
        "region": "منطقة الرياض", "city": "الرياض", "district": "النرجس",
        "property_type": "سكني", "year": 2026, "quarter": 2,
    }
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 422