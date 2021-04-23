"""
Day 024 - AI Notification Summarizer
src/summarizer_core.py

Core OpenAI summarization logic and CLI execution script.
"""

import os
import sys
from pathlib import Path
import openai
from dotenv import load_dotenv

from .ingestor import ingest_file

load_dotenv()

def generate_daily_briefing(alerts: list) -> str:
    """Sends aggregated alerts to OpenAI to generate a structured markdown briefing."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    alerts_str = "\n".join(alerts)
    
    # Cap size to avoid context limit
    max_chars = 12000
    if len(alerts_str) > max_chars:
        alerts_str = alerts_str[:max_chars] + "\n...[TRUNCATED]"
        
    system_prompt = (
        "You are a systems monitoring assistant. You will be given a list of log alerts/notifications.\n"
        "Synthesize them into a clean, structured Markdown Daily Briefing.\n"
        "Group them into three priority sections:\n"
        "1. ## Critical Action Required (e.g. fatal errors, security alerts)\n"
        "2. ## Warnings (e.g. high resource usage, deprecations)\n"
        "3. ## Routine Activity (e.g. standard backups, normal logins)\n"
        "Ensure you summarize repeating logs and omit raw noise. Keep it extremely actionable."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": alerts_str}
            ],
            temperature=0.2,
            max_tokens=1000
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src <alerts_file_path> [output_briefing.md]")
        sys.exit(1)
        
    input_path = Path(sys.argv[1])
    
    try:
        print(f"📂 Ingesting and pre-processing: {input_path.name}...")
        alerts = ingest_file(input_path)
    except FileNotFoundError as e:
        print(f"❌ {e}")
        sys.exit(1)
        
    if not alerts:
        print("❌ No alerts found in file.")
        sys.exit(1)
        
    print(f"✅ Ingested {len(alerts)} processed alerts. Querying OpenAI...")
    briefing = generate_daily_briefing(alerts)
    
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else input_path.with_name(f"{input_path.stem}_briefing.md")
    output_path.write_text(briefing, encoding="utf-8")
    
    print("\n" + "="*40)
    print("📰 GENERATED DAILY BRIEFING")
    print("="*40)
    print(briefing)
    print("="*40)
    print(f"\n🎉 Saved daily briefing to: {output_path}")

if __name__ == "__main__":
    main()
