<p align="center">
  <img src="docs/header.svg" alt="ratecard" width="800">
</p>

<h1 align="center">ratecard</h1>

<p align="center">
  <strong>フリーランス向けレート計算ツール & 収益性アナライザー</strong>
</p>

<p align="center">
  最適な時間単価を逆算。固定価格案件を評価。<br>
  請求モデルを比較。年間収入をシミュレーション。API不要。完全オフライン。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License">
  <img src="https://img.shields.io/badge/tests-60%2B-brightgreen?style=flat-square" alt="Tests">
</p>

---

[English](README.md) | Japanese

## 機能

- **calc** -- 目標年収・経費・稼働時間から最適時間単価を逆算
- **judge** -- 固定価格案件が自分の単価に見合うか評価
- **compare** -- 時間制 vs レテーナー（月額顧問）モデルを比較
- **breakdown** -- 月別の年間収入シミュレーション（税・経費込み）

## インストール

```bash
pip install ratecard
```

## 使い方

```bash
# 時間単価の計算
ratecard calc --income 8000000 --expenses 1200000 --tax 0.30

# 案件評価
ratecard judge --fixed 500000 --hours 120 --rate 5000

# 請求モデル比較
ratecard compare --hourly 5000 --retainer 200000 --hours-month 50

# 年間シミュレーション
ratecard breakdown --rate 5000 --year 2026 --expenses 1200000 --tax 0.30
```

## 計算ロジック

**レート計算:**
```
hourly_rate = (target_income + expenses) * buffer / (1 - tax_rate) / (weeks * hours_per_week)
```

**案件評価:**
```
effective_rate = (fixed_price - expenses) / estimated_hours
margin = (effective_rate - your_rate) / your_rate * 100
```

## 開発

```bash
pip install -e ".[dev]"
pytest tests/ -v --cov=ratecard
```

## ライセンス

MIT License

---

<p align="center">
  <sub>Built by</sub> <a href="https://github.com/izag8216">izag8216</a>
</p>
