# CareerGuide AI — Improved Dynamic Website

## Run locally (Windows)
Open Command Prompt inside this extracted folder and run:
`python -m pip install -r requirements.txt`
`python -m streamlit run app.py`
Then open the Local URL printed in the terminal, usually http://localhost:8501.

## What's improved
- Correctly joins occupation knowledge scores by O*NET-SOC code.
- Uses an explainable weighted ranking: 60% interest-profile fit, 28% subject/knowledge fit, 12% preference fit.
- Subject choices map to O*NET knowledge areas and also gently inform interest dimensions.
- Hobbies, strengths, and work environment contribute as additional preference signals.
- Shows component scores and matched knowledge areas for each recommended occupation.
- Class 10/12 marks are kept as academic context and are not used to rule careers in/out.

## Limitations
This is a prototype matching system, not a validated AI prediction or aptitude test. O*NET is U.S.-focused occupational data; Indian degree pathways, entrance exams, job prospects and local career options require separate verified data. The ranking weights are heuristic and should be tested with anonymous user feedback before making claims about accuracy. This app does not save student profile answers.

## Salary feature
The questionnaire now asks for an expected annual salary band and lets the student view entry-level or mid-career estimates. Selected Indian tech/professional roles have broad estimate ranges in ₹ LPA. This is a starter, not a comprehensive verified database; see `SALARY_DATA_NOTES.md`. Salary preference has only a small 8% ranking influence and does not override career-interest fit.


## Deploy to Streamlit Community Cloud (GitHub)
1. Extract this ZIP on your computer.
2. Upload **all extracted files and folders** to the GitHub repository root. In particular, make sure `app.py` and the full `data/onet/` folder are visible in GitHub (not just this ZIP file).
3. In Streamlit Cloud, choose this repository, branch `main`, and main file path `app.py`.
4. Deploy. The app reads O*NET CSVs from `data/onet/` relative to `app.py`.

If you see a missing O*NET CSV error, check that the repository contains `data/onet/career_interest_types.csv` and the other CSVs, with the same folder names and spelling.
