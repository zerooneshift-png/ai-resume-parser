"""
AI Resume Parser - Extract structured data from resumes.
"""
import json
import re
from typing import Dict, List, Optional

class ResumeParser:
    SECTIONS = ["education", "experience", "skills", "projects", "certifications"]

    def parse(self, text: str) -> Dict:
        data = {"raw_length": len(text), "sections": {}}
        current = "header"
        for line in text.split("\n"):
            line = line.strip()
            if not line: continue
            for sec in self.SECTIONS:
                if sec in line.lower() and len(line) < 50:
                    current = sec; break
            data["sections"].setdefault(current, []).append(line)
        data["skills"] = self._extract_skills(text)
        data["email"] = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text).group(0) if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text) else None
        return data

    def _extract_skills(self, text: str) -> List[str]:
        known = ["python","java","javascript","react","sql","docker","aws","git","ml","flask","django"]
        return [s for s in known if s in text.lower()]

    def save(self, data: Dict, output: str = "parsed.json"):
        with open(output, "w") as f:
            json.dump(data, f, indent=2)

if __name__ == "__main__":
    sample = "John\nEmail: john@example.com\nExperience\nSoftware Engineer\nSkills\nPython, Docker, AWS"
    p = ResumeParser()
    p.save(p.parse(sample))
