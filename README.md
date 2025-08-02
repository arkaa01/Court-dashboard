# 🏛️ Court-Data Fetcher & Mini-Dashboard

A small web app to fetch case metadata and latest orders/judgments from an Indian court's public portal.

---

## 📌 Target Court

**Faridabad District Court** — via the [eCourts portal](https://districts.ecourts.gov.in/faridabad).

---

## 🎯 Features

- 🔎 Search case by **Case Type**, **Case Number**, and **Filing Year**
- 📄 View:
  - Parties’ names
  - Filing & next hearing dates
  - Latest order/judgment PDF (downloadable)
- 🗂 Logs all queries and raw responses in SQLite
- ❌ User-friendly error handling for invalid or missing data

---

## 🛠️ Tech Stack

- **Frontend**: HTML + Bootstrap + Custom CSS
- **Backend**: Python (Flask)
- **Web Scraping**: `requests`, `BeautifulSoup`
- **Database**: SQLite

---

## 🚀 How to Run

### 1. Clone the repo

```bash
git clone https://github.com/your-username/court-dashboard.git
cd court-dashboard
