
# Rule-based recommender for skill-bridge and job matching
import pandas as pd

SAMPLE_JOBS = [
    {'title':'Remote HR Coordinator','company':'HerSpace','type':'Remote','match':0.85},
    {'title':'Talent Acquisition Assistant (Flexible)','company':'WomenWorks','type':'Flexible','match':0.80},
    {'title':'Customer Support Executive (Remote)','company':'RemoteCare','type':'Remote','match':0.72},
    {'title':'Data Entry Specialist (Part-time)','company':'LocalBiz','type':'Hybrid','match':0.70},
    {'title':'Junior Data Analyst (Upskill)','company':'SkillUp','type':'Hybrid','match':0.60},
]

ROLE_SKILL_MAP = {
    'HR Associate': ['Communication','Recruiting','Ms Excel','Presentation'],
    'HR Coordinator': ['Communication','Recruiting','Excel','Ms Excel'],
    'Data Analyst': ['Python','Sql','Data Analysis','Excel'],
    'Customer Support': ['Communication','Presentation'],
}

def build_skill_bridge(detected_skills, prev_role, career_break_years):
    # Simplified rule-based steps
    bridge = []
    detected = set([s.lower() for s in detected_skills])
    needed = ROLE_SKILL_MAP.get(prev_role, [])
    for ns in needed:
        if ns.lower() not in detected:
            bridge.append({'title': f'Learn {ns}', 'details': f'Coursera/Udemy micro-course on {ns}', 'duration':'2-4 weeks'})
    # soft skills refresh
    bridge.append({'title':'Communication & Interview Refresher', 'details':'Practice mock interviews and elevator pitch', 'duration':'1-2 weeks'})
    if career_break_years>=2:
        bridge.append({'title':'Digital Tools Refresher', 'details':'Brush up on modern tools used in your domain', 'duration':'2-6 weeks'})
    if not bridge:
        bridge.append({'title':'Apply Now', 'details':'Your profile looks good — start applying to flexible roles', 'duration':'Immediate'})
    return bridge

def match_jobs(detected_skills, pref_work):
    df = pd.DataFrame(SAMPLE_JOBS)
    # boost match if pref_work matches
    def adjust(row):
        boost = 0.05 if row['type'].lower()==pref_work.lower() else 0.0
        return min(1.0, row['match']+boost)
    df['adjusted_match'] = df.apply(adjust, axis=1)
    df = df.sort_values('adjusted_match', ascending=False)
    return df[['title','company','type','adjusted_match']].rename(columns={'adjusted_match':'match_percent'}).head(5)
