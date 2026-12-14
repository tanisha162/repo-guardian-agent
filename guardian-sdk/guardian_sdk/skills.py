import os

def load_skill(workspace_root: str, skill_name: str | None) -> str:
    if not skill_name:
        return ""
    skill_path = os.path.join(workspace_root, ".agents", "skills", f"{skill_name}.md")
    if os.path.isfile(skill_path):
        with open(skill_path, "r", encoding="utf-8") as f:
            return f"\n\n--- ACTIVE SKILL ({skill_name}) ---\n{f.read()}"
    return ""
