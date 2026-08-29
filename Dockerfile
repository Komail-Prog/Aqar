# ظ†ط¨ط¯ط£ ظ…ظ† طµظˆط±ط© Python ط±ط³ظ…ظٹط© ط®ظپظٹظپط©
FROM python:3.13-slim

# ظ…ط¬ظ„ط¯ ط§ظ„ط¹ظ…ظ„ ط¯ط§ط®ظ„ ط§ظ„ط­ط§ظˆظٹط©
WORKDIR /app

# install OpenMP runtime needed by LightGBM
RUN apt-get update && apt-get install -y libgomp1 && rm -rf /var/lib/apt/lists/*

# ظ†ط³ط® requirements ط£ظˆظ„ط§ظ‹ (ط·ط¨ظ‚ط© cache â€” طھظڈط¹ط§ط¯ ظپظ‚ط· ظ„ظˆ طھط؛ظٹظ‘ط±طھ)
COPY requirements-api.txt .

# طھط«ط¨ظٹطھ ط§ظ„ظ…ظƒطھط¨ط§طھ (ط¨ط¯ظˆظ† cache ظ„طھطµط؛ظٹط± ط§ظ„ط­ط¬ظ…)
RUN pip install --no-cache-dir -r requirements-api.txt

# ظ†ط³ط® ط§ظ„ظƒظˆط¯ ظˆط§ظ„ظ†ظ…ظˆط°ط¬
COPY src/ ./src/
COPY models/ ./models/

# ط§ظ„ظ…ظ†ظپط° ط§ظ„ط°ظٹ ظٹط³طھظ…ط¹ ط¹ظ„ظٹظ‡ uvicorn
EXPOSE 8000

# ط£ظ…ط± ط§ظ„طھط´ط؛ظٹظ„: ط®ط§ط¯ظ… ط§ظ„ط¥ظ†طھط§ط¬
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
