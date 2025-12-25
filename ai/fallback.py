def fallback_enrich(bio):
    text = bio.lower()
    skills = []

    if "python" in text:
        skills.append("Python")
    if "trading" in text or "derivatives" in text:
        skills.append("Trading")
    if "quant" in text:
        skills.append("Quant")

    if "mentor" in text:
        persona, confidence = "Mentor", 0.8
    elif "learning" in text or "new" in text:
        persona, confidence = "Needs_Guidance", 0.65
    else:
        persona, confidence = "Passive", 0.5

    return {
        "skills": skills,
        "persona": persona,
        "confidence": confidence
    }
