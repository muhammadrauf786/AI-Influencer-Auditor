"""
Day 057 - AI Influencer Auditor
src/report_gen.py

CLI entry point. Runs profiles scrapes, calls analyzer, and saves Markdown audits.
"""

import sys
import asyncio
from pathlib import Path
import click

from .social_scraper import fetch_profile_data
from .comment_analyzer import audit_influencer_authenticity

async def async_main(username: str, brand_voice: str, output: Path):
    """Orchestrates influencer audit workflow."""
    click.echo(f"🕷️ Scrape profile comments and captions for: @{username}...")
    profile_data = await fetch_profile_data(username)
    
    click.echo(f"🧠 Querying AI to analyze comments and evaluate brand fit...")
    audit = audit_influencer_authenticity(profile_data, brand_voice)
    
    score = audit.get("authenticity_score", 0)
    genuine = audit.get("genuine_count", 0)
    spam = audit.get("spam_count", 0)
    alignment = audit.get("brand_alignment_score", 0)
    rationale = audit.get("rationale", "")
    
    # Build report
    report = []
    report.append(f"# AI Influencer Audit Report for @{username}\n")
    report.append(f"## Engagement Quality Score: **{score}% Authenticity**\n")
    report.append(f"- **Genuine Comments:** {genuine}")
    report.append(f"- **Bot/Spam Comments:** {spam}")
    report.append(f"- **Brand Alignment Score ({brand_voice}):** {alignment}/100\n")
    report.append("## Auditor Assessment Summary:")
    report.append(rationale)
    
    report_text = "\n".join(report)
    output.write_text(report_text, encoding="utf-8")
    
    click.echo("\n" + "="*50)
    click.echo("📈 AUDIT SUMMARY")
    click.echo("="*50)
    click.echo(report_text)
    click.echo("="*50)
    click.secho(f"\n🎉 Audit complete! Saved report to: {output}", fg="green", bold=True)

@click.command()
@click.argument("username")
@click.option("--brand-voice", "-v", default="family friendly", help="Brand voice profile for fit evaluation.")
@click.option("--output", "-o", type=click.Path(), default="influencer_audit.md", help="Output Markdown report path.")
def main(username, brand_voice, output):
    """AI Influencer Auditor - Evaluates profile followers authenticity and brand fit."""
    # Warning about personal account bans
    click.secho("⚠️ BRAND SAFETY WARNING:", fg="yellow", bold=True)
    click.secho("  Scraping social profiles too aggressively may lead to login bans/blocks.", fg="yellow")
    click.secho("  Consider using throwaway accounts or sessions for heavy tasks.\n", fg="yellow")
    
    asyncio.run(async_main(username, brand_voice, Path(output)))

if __name__ == "__main__":
    main()
