import yaml, json, re
import google.generativeai as genai
from ai.fallback import fallback_enrich
from ai.confidence import is_low_confidence

with open("config/settings.yaml") as f:
    settings = yaml.safe_load(f)

with open("config/prompts.yaml") as f:
    prompts = yaml.safe_load(f)

genai.configure(api_key=settings["llm"].get("api_key", ""))
model = genai.GenerativeModel(settings["llm"]["model"])

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON")
    return json.loads(match.group())

def enrich(bio):
    prompt = prompts["persona_skill_extraction"]["user"].replace("{{bio}}", bio)

    try:
        response = model.generate_content(prompt)
        data = extract_json(response.text)

        if is_low_confidence(
            data.get("confidence", 0.0),
            settings["confidence"]["low_threshold"]
        ):
            return fallback_enrich(bio)

        return data

    except:
        return fallback_enrich(bio)
