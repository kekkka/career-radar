"""Conservative role inference from public job responsibilities.
Never override an explicit excluded title or infer experience from seniority.
"""
import re

EXCLUDED = re.compile(r'\b(?:senior|lead|head|principal|staff|developer|data analyst|business analyst|system analyst|project manager|product marketing|product design)\b|старший|ведущий|руководитель|разработчик|дизайнер|аналитик\w* данных|бизнес аналитик|системный аналитик|менеджер проектов', re.I)
GENERIC = re.compile(r'\b(?:analyst|manager|specialist|intern|associate)\b|аналитик|менеджер|специалист|стажер', re.I)
GROUPS = {
    'metrics': r'продуктов\w* метрик|product metrics|\bretention\b|\bactivation\b|удержани\w* пользовател|конверси\w* ворон|\bunit economics\b',
    'experiment': r'а[ /-]б тест|a\s*[/–-]\s*b|эксперимент|hypothesis|гипотез',
    'discovery': r'custdev|customer discovery|пользовательск\w* исследован|интервью с пользовател|customer interviews',
    'ownership': r'roadmap|дорожн\w* карт|продуктов\w* стратеги|приоритизац\w* бэклог|product backlog|product strategy',
    'analysis': r'\bsql\b|когорт|cohort|воронк|funnel',
}

def classify_responsibilities(title, description, explicit_classify):
    explicit = explicit_classify(title)
    if explicit:
        return explicit, ('explicit_title',)
    t = re.sub(r'[-–—]+', ' ', str(title).lower().replace('ё','е'))
    if EXCLUDED.search(t) or not GENERIC.search(t):
        return None, ()
    body = str(description or '').lower().replace('ё','е')
    signals = tuple(k for k, pattern in GROUPS.items() if re.search(pattern, body, re.I))
    if re.search(r'аналитик|\banalyst\b',t) and 'metrics' in signals and 'analysis' in signals and 'experiment' in signals:
        return 'Product Analyst', signals
    if re.search(r'менеджер|\bmanager\b|\bassociate\b',t) and 'ownership' in signals and 'metrics' in signals and ('experiment' in signals or 'discovery' in signals):
        return 'Product Manager', signals
    return None, signals

def needs_detail(title, explicit_classify):
    t = re.sub(r'[-–—]+', ' ', str(title).lower().replace('ё','е'))
    return bool(explicit_classify(title) or (GENERIC.search(t) and not EXCLUDED.search(t)))
