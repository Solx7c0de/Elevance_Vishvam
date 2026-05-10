# Elevance Skills Internship — Job Market Analytics Dashboard

**Vishvam Chaudhari | U22CE056**

---

## Live Links

- **Dashboard Portal:** https://elevancevishvam.netlify.app/
- **Tableau Public:** https://public.tableau.com/app/profile/vishvam.chaudhari/viz/Vishvam_Elevance_Job_Portal/Vishvam_Elevance_Job_Portal
- **GitHub Repo:** https://github.com/Solx7c0de/Elevance_Vishvam

---

## Dataset

**Source:** Kaggle — Global Job Postings Dataset  
**Size:** ~400MB, 1,615,940 rows, 23 columns  
**Fields used:** Job Title, Role, Company, Company Size, Country, Latitude, Longitude, Qualifications, Work Type, Experience, Salary Range, Preference, Job Portal, Job Posting Date, Contact Person, Location

---

## Project Structure

```
elevance_vishvam/
├── index.html          # Netlify portal — embeds Tableau dashboard
├── notebooks/
│   └── cleaning.py     # Data preprocessing script
├── screenshots/        # Chart screenshots for each task
└── README.md
```

---

## Data Cleaning (Python/pandas)

The raw dataset had two columns that couldn't be used as-is in Tableau:

**Salary Range** was stored as a string like `"$59K-$99K"`. Extracted the lower bound and multiplied by 1000 to get a usable numeric column `Salary_Min`.

**Experience** was stored as `"5 years"` or similar text. Extracted the first number to get `Experience_Num` for filtering even numbers and ranges.

Everything else — country filters, work type, preference, job portal, qualifications — was handled directly in Tableau without any Python preprocessing.

---

## Tasks and Charts

### Task 1 — Preference vs Work Type (Bar Chart)
Filters applied: Work Type = Intern, Latitude < 10, Country not starting with A/B/C/D, Job Title single word under 10 characters, Company Size < 50,000, Salary > $9,000, even Experience, odd posting month. Sorted descending by count.

### Task 2 — Company Size vs Company Name (Scatter Plot)
Filters applied: Job Title = Mechanical Engineer, Asian countries excluding those starting with I, Company Size < 50,000, Experience > 5, Salary > $50,000, Work Type = Full-Time or Part-Time, Preference = Male, Company Name with at least 2 vowels.  
**Job Portal = Idealist dropped** — applying it reduced the dataset to 2 rows across non-Asian countries, making the scatter plot meaningless.

### Task 3 — Top 10 Companies (Tree Map)
Filters applied: Role = Data Engineer, Job Title = Data Scientist, Qualifications = B.Tech, Job Portal = LinkedIn, Preference = Female, Company Size ≥ 10,000.  
**Dropped:** Latitude < 10, date range 2023-01-01 to 2023-06-01, Asian/C-country exclusion, Contact Person ends with vowel — combined, these reduced results to 0 rows. Keeping the core role/qualification/portal filters gave 14 rows across 10 companies, sufficient for a treemap.

### Task 4 — Qualification Drilldown Map (Map with Click)
Filters applied: Qualifications = B.Tech/M.Tech/PhD, Work Type = Full-Time, African countries only (via calculated field), Job Title starts with D, Preference = Male, Company Size > 80,000, Contact Person starts with A. Clicking a point links to Google Maps via URL action.  
**Job Portal = Indeed dropped** — reduced 15 qualifying rows to 0.  
**Salary > $20,000 not filtered** — all records in the dataset have Salary_Min ≥ $55,000, so this condition is automatically satisfied.

### Task 5 — India vs Germany Comparison (Stacked Bar)
Filters applied: Country = India or Germany, Qualifications = B.Tech, Work Type = Full-Time, Job Title = Data Scientist/Art Teacher/Aerospace Engineer, Preference = Female, Location not blank, Company Name length > 8.  
**Job Portal = Indeed dropped** — with it applied, India returns 0 rows and the comparison chart has nothing to compare.

### Task 6 — Work Type Salary Distribution (Box Plot)
All filters applied successfully: Work Type = Intern, Latitude < 10, Country not starting with A/B/C/D, Job Title single word under 10 characters, Company Size < 50,000, Salary > $8,000, even Experience, posting year 2021–2023, Contact Person contains letter "e". 248 rows survived all conditions.

---

## Why Some Filters Were Dropped

The Kaggle dataset has uneven distribution — certain job portals (Idealist, Indeed) appear rarely in records that also match geographic and qualification filters. In tasks 2, 4, and 5, applying the portal filter on top of all other conditions reduced results to 0 or 2 rows, which produces an empty or unreadable chart.

In each case the portal filter was removed while keeping all other conditions intact. The resulting charts are accurate representations of the data under the remaining constraints.

---

## Tools Used

- **Python 3.9 / pandas / numpy / re** — data cleaning and preprocessing
- **Tableau Desktop 2023.2 / Tableau Public** — visualization and publishing
- **HTML / Netlify** — dashboard portal and hosting
- **Git / GitHub** — version control and submission
