import csv
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "editorial" / "content-plan.csv"
DRAFTS = ROOT / "drafts"

def request_openai(prompt):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not configured")
    model = os.environ.get("OPENAI_MODEL") or "gpt-6.3-astra"
    payload = {
        "model": model,
        "tools": [{"type": "web_search", "search_context_size": "medium"}],
        "max_tool_calls": 3,
        "input": prompt
    }
    req = urllib.request.Request(
        "https://api.openai.com/v1/responses",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=240) as response:
        data = json.loads(response.read().decode("utf-8"))
    texts = []
    for item in data.get("output", []):
        if item.get("type") == "message":
            for part in item.get("content", []):
                if part.get("type") == "output_text":
                    texts.append(part.get("text", ""))
    result = "\n".join(texts).strip()
    if not result:
        raise RuntimeError("The API returned no article text")
    return result

def main():
    rows = list(csv.DictReader(PLAN.open(encoding="utf-8-sig", newline="")))
    candidate = next((r for r in rows if r.get("status", "").strip().lower() == "planned"), None)
    if not candidate:
        print("No Planned topics remain; nothing generated.")
        return 0
    title = candidate["working_title"]
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    prompt = f"""
You are the research editor for SmartChoice India, an Indian buying-advice publication.
Write a rigorous 1,200–1,600 word Markdown draft on: {title}
Audience: Indian homeowners and working professionals. Currency: INR. Use Indian context.
Use live web search. Prioritise manufacturer documentation, standards bodies, government sources,
reputable independent tests and established retailers for market-specific facts.
Do not invent product names, specifications, prices, ratings, reviews, warranty terms or sources.
Do not claim hands-on testing. State clearly that this is desk research unless actual test data is supplied.
Avoid a product ranking if you cannot verify current models and sources. Explain limitations and
who should avoid each option. Avoid keyword stuffing and generic filler.
Include: search-intent-focused title, concise introduction, decision framework, practical comparison,
pros/cons, India-specific considerations, FAQ, date checked, and a Sources section with at least
4 directly relevant URLs and source titles. Put links beside claims where appropriate.
Output only Markdown. Start with YAML front matter containing title, description, slug, category,
research_date (today's date), status: editorial-review. Never insert affiliate links.
If reliable sources are insufficient, return a short research-gap report instead of a fabricated article.
"""
    article = request_openai(prompt)
    if len(article.split()) < 700:
        raise RuntimeError("Draft is too short or returned a research-gap report; it will not be saved")
    if "## Sources" not in article and "## Sources and references" not in article:
        raise RuntimeError("Draft lacks a Sources section; blocked")
    urls = re.findall(r"https?://[^\s)\]>]+", article)
    if len(set(urls)) < 4:
        raise RuntimeError("Draft has fewer than four distinct source URLs; blocked")
    DRAFTS.mkdir(exist_ok=True)
    out = DRAFTS / f"{slug}.md"
    if out.exists():
        print(f"Draft already exists: {out}")
        return 0
    out.write_text(article + "\n", encoding="utf-8")
    print(f"Created editorial-review draft: {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
