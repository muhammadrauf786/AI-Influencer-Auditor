# AI Influencer Auditor: Authenticity Sketch, Honest Limits

A small Python sketch that opens a creator profile in Playwright, sends captions and comments to a language model, and saves a Markdown report with authenticity and brand alignment scores.

Write-up with honest limits: https://muhammadrauf.com/ai-influencer-auditor-influencer-authenticity-audit/

## Honest scope

- Credit: browser step, ten second timeout, JSON mode at temperature 0.2, specific generic comment prompt, creator and brand voice command line options, readable Markdown report.
- The scraper never parses posts or comments. Successful load, login wall and navigation error all return the same 3 invented captions and 7 invented comments for every username, verified with a stubbed browser. The report has no mock label, source, date or sample size. Do not use it as creator due diligence.
- Instagram address is hardcoded, no platform option, no session cookie support, no follower, engagement, growth, timing, repeat commenter, geography or demographic evidence.
- Pod category is promised in the plan but missing from the prompt. Per comment labels are not saved, counts and score are model computed and unvalidated: score 999, genuine 50 from 2 comments, spam minus 3 and alignment banana accepted, verified.
- Missing key returns authenticity 50 with zero counts, report prints alignment 0 out of 100 because the alignment key differs, verified. Provider failure returns zero scores and still saves a celebrated report.
- Brand voice is interpolated into the system prompt, verified instruction injection. Captions and comments are unfenced. No timeout, retry, cost ceiling, cache or privacy step.
- Username is not validated or encoded, verified path, query and fragment pass into the address. Warning suggesting throwaway accounts should be removed: use official APIs, creator authorised analytics or supplied exports.
- Markdown only, no PDF. Output folder is not created, existing report overwritten silently. Pandas is required but unused. Licence was empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Influencer-Auditor.git
cd AI-Influencer-Auditor
pip install -r requirements.txt
playwright install chromium
# Create a .env file with OPENAI_API_KEY, then:
python -m src.report_gen creatorname --brand-voice "family friendly" --output influencer_audit.md
```

## Usage

Treat the output as a sample report template until permitted real data replaces the mock dataset. Check the status, source and sample size yourself before sharing any score.

## Testing

Syntax checks passed on all four Python files on 28 December 2026. Scraper and analyser executed directly with stubbed browser, model and dotenv dependencies covering successful load returning mock data, username path and query characters, missing key score fifty, unvalidated score 999 with impossible counts, brand voice instruction injection and provider failure. Existing test suite not run, pytest, model library, dotenv, Click and Playwright are not installed. No live social profile or model call made.

## Build order

1. Label sample mode in the report or stop when no real data was collected.
2. Use official APIs, creator authorised analytics or supplied exports, remove throwaway account advice.
3. Validate username, record source, date and sample sizes, collect audience evidence.
4. Save per comment labels, compute locally, validate every field, separate status from score.
5. Real brand brief, fenced creator text, safe output handling, broader tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep sample labelling and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
