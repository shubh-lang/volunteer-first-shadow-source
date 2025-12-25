def score(conf, recency, skill_match):
    return 0.5*conf + 0.3*recency + 0.2*skill_match
