
# Simple rule-based resume parser for demo purposes
import re

SKILL_KEYWORDS = [
    'excel','communication','python','recruiting','hr','project management','sql','data analysis',
    'ms excel', 'powerpoint','presentation','analytics','javascript','html','css','java','c++','team lead'
]

def parse_resume_text(text: str):
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    parsed = {
        'summary_lines': lines[:8],
        'education': '',
        'experience_years': None
    }
    # naive education extraction
    edu = [l for l in lines if any(k in l.lower() for k in ['bachelor','master','phd','degree','college','university'])]
    if edu:
        parsed['education'] = edu[0]
    # naive experience extraction - look for digits + years
    m = re.search(r'(\d+)\+?\s+years', text.lower())
    if m:
        parsed['experience_years'] = int(m.group(1))
    return parsed

def extract_skills_from_text(text: str):
    found = set()
    text_lower = text.lower()
    for kw in SKILL_KEYWORDS:
        if kw in text_lower:
            found.add(kw.title())
    # return ordered list
    return sorted(list(found))
