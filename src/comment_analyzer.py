"""
Day 057 - AI Influencer Auditor
src/comment_analyzer.py

Queries OpenAI to classify comments (Genuine vs Bot/Spam/Pod) and evaluate brand fit.
"""

import os
import sys
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def audit_influencer_authenticity(data: dict, target_brand_voice: str) -> dict:
    """Sends captions and comments to OpenAI to classify engagement quality and brand alignment."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return {"authenticity_score": 50, "genuine_count": 0, "spam_count": 0, "brand_alignment": "Medium"}
        
    client = openai.OpenAI(api_key=key)
    
    comments_block = "\n".join(f"- {c}" for c in data["comments"])
    captions_block = "\n".join(f"- {c}" for c in data["captions"])
    
    system_prompt = (
        "You are an Influencer Engagement Auditor.\n"
        "Evaluate comments and captions to identify bot interactions and brand fitness.\n"
        "1. Categorize each comment into one of: 'Genuine', 'Bot/Spam' (generic comments like emojis only, 'nice pic', or collab offers).\n"
        f"2. Evaluate how well the captions align with this brand voice: '{target_brand_voice}'.\n"
        "3. Compute an overall 'authenticity_score' (0 to 100 percentage based on genuine comment ratio).\n"
        "Return a JSON object containing exactly these keys:\n"
        "  'authenticity_score': integer\n"
        "  'genuine_count': integer\n"
        "  'spam_count': integer\n"
        "  'brand_alignment_score': integer (0 to 100)\n"
        "  'rationale': string"
    )
    
    user_prompt = (
        f"INFLUENCER CAPTIONS:\n{captions_block}\n\n"
        f"INFLUENCER COMMENTS:\n{comments_block}"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"⚠️ OpenAI audit evaluation failed: {e}")
        return {"authenticity_score": 0, "genuine_count": 0, "spam_count": 0, "brand_alignment_score": 0, "rationale": "Audit failed."}
