# Product Requirements Document (PRD)

**Project Title:** Day 057 - AI Influencer Auditor
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** Marketing Agencies, Brand Managers.

## 1. Executive Summary & Objective
The "AI Influencer Auditor" evaluates a given social media profile (e.g., Instagram or Twitter) to determine if their audience is genuine. It scrapes their recent posts and comments, and uses an LLM to identify the percentage of "Bot-like" or generic comments ("Nice pic!", "🔥🔥🔥") versus genuine, engaged human interaction.

## 2. Core Features & Capabilities
- **Profile Scraping:** Fetches the last 10 posts and their top 50 comments using unofficial APIs or Playwright.
- **Authenticity Scoring:** The LLM categorizes comments into `Genuine`, `Bot/Spam`, or `Pod (Engagement Group)`.
- **Brand Fit Analysis:** Analyzes the influencer's captions to determine if their tone aligns with a specified brand (e.g., "Family Friendly" or "Edgy").
- **Audit Report:** Outputs a PDF or Markdown report detailing the Engagement Quality Score.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural Data Pipeline.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `playwright`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_057_AI_Influencer_Auditor/
├── Day_057_AI_Influencer_Auditor_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── social_scraper.py
│   ├── comment_analyzer.py
│   └── report_gen.py
└── tests/
    ├── __init__.py
    └── test_analyzer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Marketing Analytics" style. Professional, focused on ROI.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Influencer Auditor repo`.
  - **Commit 2:** Message: `Add Playwright scripts for fetching comments`.
  - **Commit 3:** Message: `Implement LLM authenticity scoring`.

## 5. Security & Edge Cases
- **Login Walls:** Instagram aggressively blocks logged-out scraping. The script must support using a provided session cookie, but explicitly warn the user that using their personal account for scraping might result in a ban.
