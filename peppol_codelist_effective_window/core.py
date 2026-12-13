
from datetime import date

def run(data):
    def read(key):
        text=data[key]
        result=date.fromisoformat(text)
        if result.isoformat()!=text:
            raise ValueError("calendar date")
        return result
    observed=read("as_of")
    published=read("published")
    effective=read("mandatory_from")
    if effective<published:
        raise ValueError("period")
    phase="before_publication" if observed<published else "published_transition" if observed<effective else "mandatory_window"
    return dict(phase=phase,days_until_mandatory=max(0,(effective-observed).days))
