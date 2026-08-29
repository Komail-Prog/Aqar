# 🏘️ Aqar — Saudi Real Estate Price Prediction

نموذج machine learning يتنبأ بأسعار العقارات السعودية من بيانات صفقات وزارة العدل المفتوحة (data.gov.sa)، مع prediction service إنتاجية مغلّفة بـDocker.

> An end-to-end ML project predicting Saudi real estate prices from official Ministry of Justice open data, with a production-ready containerized prediction service.

---

## 📊 نظرة سريعة

| | |
|---|---|
| **Dataset** | 410,768 صفقة (8 quarters) → 391,259 بعد الـcleaning |
| **Model** | LightGBM (tuned) — R²=0.76، MAPE=52% على الـtest |
| **Features** | الموقع (region/city/district)، المساحة، النوع، الزمن |
| **Service** | FastAPI + Docker + 6 pytest tests |

---

## 🔬 ما يميّز المشروع

مبني بمنهجية data scientist، كل قرار موثّق:

- **EDA:** اكتشاف توزيع log-normal، فرز الـoutliers (رمزي مقابل مشروع)، تحليل زمني وجغرافي.
- **Cleaning موثّق:** قاعدة مركّبة للـoutliers (سعر/م² *و* سعر مطلق)، معالجة غير متناظرة، تراجع وتصحيح موثّق.
- **Feature engineering:** target encoding للـhigh cardinality (6,788 حياً)، منع الـtarget leakage (استبعاد price_per_m2)، الـlog transform للـtarget.
- **Modeling صارم:** train/validation/test split، الترميز بعد الـsplit (منع leakage)، مقارنة models، hyperparameter tuning، reproducibility مثبتة.
- **Error analysis صادق:** تشريح الأداء حسب النوع/الحجم — قوي في الـbulk (median 17-24%)، ضعيف في ذيول نادرة.
- **SHAP interpretation:** الموقع والمساحة يهيمنان (تحقّق منطقية النموذج).
- **MLOps:** FastAPI service، behavioral tests، Docker container مختبرة.

---

## 🚀 التشغيل

محلياً:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.api.main:app --reload
```

عبر Docker:

```bash
docker build -t aqar-api .
docker run -d -p 8000:8000 --name aqar aqar-api
```

ثم افتح `http://127.0.0.1:8000/docs`

مثال prediction:

```json
POST /predict
{
  "region": "منطقة الرياض", "city": "الرياض", "district": "النرجس",
  "property_type": "سكني", "area": 400, "year": 2026, "quarter": 2
}
```

الناتج: `{ "predicted_price_sar": 2245406.71 }`

---

## 📁 البنية

```
Aqar/
├── data/          
├── notebooks/     # 01-07: analysis & modeling
├── src/
│   ├── data/      # exploration
│   └── api/       # FastAPI service
├── tests/         # pytest
├── models/        # غير مرفوعة (gitignored)
├── Dockerfile
└── requirements.txt
```

---

## ⚠️ ملاحظة

نموذج تعليمي/استعراضي. تقدير إرشادي فقط، ليس بديلاً عن تقييم عقاري معتمد.

---

## 🛠️ Tech Stack

Python 3.13 · pandas · scikit-learn · LightGBM · XGBoost · SHAP · FastAPI · Docker · pytest
