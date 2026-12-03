# AI Influencer Auditor

Checks whether an influencer's audience is real — before a brand pays for it.

## What it does

- Evaluates a given social media profile (e.g. Instagram or Twitter) to determine whether their audience is genuine
- Scrapes the profile's recent posts and comments, then uses an LLM to identify the percentage of "Bot-like" or generic comments ("Nice pic!", "🔥🔥🔥") versus genuine, engaged human interaction

## Features

- **Profile scraping:** Fetches the last 10 posts and their top 50 comments using unofficial APIs or Playwright
- **Authenticity scoring:** The LLM categorizes comments into `Genuine`, `Bot/Spam`, or `Pod (Engagement Group)`
- **Brand fit analysis:** Analyzes the influencer's captions to check whether their tone aligns with a specified brand (e.g. "Family Friendly" or "Edgy")
- **Audit report:** Outputs a PDF or Markdown report detailing the Engagement Quality Score

## Tech Stack

- Python 3.9+
- `click` for the command-line interface
- `python-dotenv`, `openai`, `playwright`, `pandas`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the auditor with an influencer profile — the audit report is generated with the Engagement Quality Score

## License

MIT — see the LICENSE file.
