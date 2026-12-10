import yaml
from tabulate import tabulate
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

with open(ROOT_DIR / "group_vars" / "all.yml", encoding="utf-8") as f:
    ansible_vars = yaml.safe_load(f)

columns = ["Host", "Local port", "Service"]

table = tabulate(
    [[
        service["host"],
        service["port"],
        f"[{service["name"]}]({service["homepage"]})"
    ] for service in ansible_vars["homeserver_services"]],
    headers=columns,
    tablefmt="github"
)

with open(ROOT_DIR / "README.md", "r", encoding="utf-8") as file:
    lines = file.readlines()

start = next(
    (i for i, line in enumerate(lines) if line.strip() == "## Hosts"),
    None,
)

end = next(
    (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
    len(lines),
)

lines[start + 1:end] = ["\n", table + "\n\n"]

with open(ROOT_DIR / "README.md", "w", encoding="utf-8") as file:
    file.writelines(lines)