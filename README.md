# 🏘️ Aqar — Saudi Real Estate Price Prediction

نموذج تعلّم آلي يتنبأ بأسعار العقارات السعودية من بيانات صفقات وزارة العدل المفتوحة، مع خدمة تنبؤ إنتاجية مغلّفة بـDocker.

> An end-to-end ML project predicting Saudi real estate prices from official Ministry of Justice open data (data.gov.sa), with a production-ready containerized prediction service.

---

## 📊 نظرة سريعة

| | |
|---|---|
| **البيانات** | 410,768 صفقة (8 أرباع) → 391,259 بعد التنظيف |
| **النموذج** | LightGBM مضبوط (R²=0.76، MAPE=52%) |
| **الميزات** | الموقع (منطقة/مدينة/حي)، المساحة، النوع، الزمن |
| **الخدمة** | FastAPI + Docker + 6 اختبارات pytest |

---

## 🔬 ما يميّز المشروع

مبني بمنهجية عالم بيانات، كل قرار موثّق في `docs/dev-log/`:

- **EDA تحليلي:** توزيع log-normal، فرز الشواذ (رمزي مقابل مشروع)، تحليل زمني وجغرافي.
- **تنظيف موثّق:** قاعدة مركّبة للشواذ، معالجة غير متناظرة، تراجع وتصحيح موثّق.
- **هندسة ميزات:** target encoding للتعدّدية العالية (6,788 حياً)، منع تسريب الهدف، تحويل log.
- **نمذجة صارمة:** تقسيم ثلاثي، ترميز بعد التقسيم، مقارنة نماذج، ضبط، إعادة إنتاجية مثبتة.
- **تحليل أخطاء صادق:** تشريح حسب النوع/الحجم.
- **تفسير SHAP:** الموقع والمساحة يهيمنان.
- **MLOps:** FastAPI، اختبارات، حاوية Docker مختبرة.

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

مثال تنبؤ:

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
├── data/          # غير مرفوعة (.gitignore)
├── notebooks/     # 01-07: التحليل والنمذجة
├── src/
│   ├── data/      # استكشاف
│   └── api/       # خدمة FastAPI
├── tests/         # اختبارات pytest
├── models/        # غير مرفوعة (.gitignore)
├── docs/
│   ├── dev-log/   # الدفتر الهندسي
│   └── MODEL_CARD.md
├── Dockerfile
└── requirements.txt
```

---

## 📓 الدفتر الهندسي

كل مرحلة موثّقة في `docs/dev-log/` بالقرارات وبدائلها المرفوضة والدروس — يوثّق لماذا كل قرار.

---

## ⚠️ ملاحظة

نموذج تعليمي/استعراضي. تقدير إرشادي فقط، ليس بديلاً عن تقييم معتمد. راجع `docs/MODEL_CARD.md`.

---

## 🛠️ التقنيات

Python 3.13 · pandas · scikit-learn · LightGBM · XGBoost · SHAP · FastAPI · Docker · pytest
