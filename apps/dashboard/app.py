
import json
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

from flask import Flask, render_template, redirect, url_for, request

ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")

app = Flask(__name__)

TOKEN_FILE = ROOT_DIR / "logs" / "token_usage.json"

AGENT_CONFIG = (
    ROOT_DIR
    / "divisions"
    / "jinggatech"
    / "agents"
    / "research"
    / "config.yaml"
)

REPORT_DIR = (
    ROOT_DIR
    / "divisions"
    / "jinggatech"
    / "agents"
    / "research"
    / "reports"
)


def read_json(path):
    try:
        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
    except (json.JSONDecodeError, OSError):
        pass

    return {}


def read_yaml(path):
    try:
        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return yaml.safe_load(file) or {}
    except (yaml.YAMLError, OSError):
        pass

    return {}


def get_all_agents():
    agents = []

    divisions_dir = ROOT_DIR / "divisions"

    if not divisions_dir.exists():
        return agents

    for config_path in divisions_dir.glob("*/agents/*/config.yaml"):
        config = read_yaml(config_path)

        agent = config.get("agent", {})
        model = config.get("model", {})

        if not agent.get("id"):
            continue

        agents.append({
            "id": agent.get("id"),
            "name": agent.get("name", "Tanpa Nama"),
            "department": agent.get(
                "department",
                config_path.parents[2].name
            ),
            "role": agent.get("role", "-"),
            "description": agent.get("description", "-"),
            "model": model.get("name", "-"),
            "provider": model.get("provider", "-"),
            "enabled": agent.get("enabled", True),
            "folder": str(config_path.parent.relative_to(ROOT_DIR)),
            "config_exists": True,
        })

    return sorted(
        agents,
        key=lambda item: item["name"].lower()
    )


def get_dashboard_data():
    usage = read_json(TOKEN_FILE)
    config = read_yaml(AGENT_CONFIG)

    agent = config.get("agent", {})
    model = config.get("model", {})

    reports = []
    if REPORT_DIR.exists():
        files = sorted(
            REPORT_DIR.glob("*.md"),
            key=lambda item: item.stat().st_mtime,
            reverse=True
        )

        reports = [
            {
                "name": file.name,
                "date": file.stat().st_mtime
            }
            for file in files[:5]
        ]

    api_status = {
        "Jinggatech": bool(os.getenv("GEMINI_API_KEY_JINGGATECH")),
        "Personal": bool(os.getenv("GEMINI_API_KEY_PERSONAL")),
        "Creaji": bool(os.getenv("GEMINI_API_KEY_CREAJI")),
    }

    return {
        "departments": ["Jinggatech", "Personal", "Creaji"],
        "agent_count": 1 if agent else 0,
        "agent_name": agent.get("name", "Belum tersedia"),
        "agent_role": agent.get("role", "-"),
        "model_name": model.get("name", "-"),
        "total_requests": usage.get("total_requests", 0),
        "total_tokens": usage.get("total_tokens", 0),
        "input_tokens": usage.get("total_input_tokens", 0),
        "output_tokens": usage.get("total_output_tokens", 0),
        "reports": reports,
        "api_status": api_status,
        "last_updated": usage.get("last_updated", "-"),
    }


@app.route("/")
def dashboard():
    data = get_dashboard_data()
    return render_template("dashboard.html", data=data)



DEPARTMENTS = {
    "jinggatech": {
        "id": "jinggatech",
        "name": "Jinggatech",
        "icon": "J",
        "description": "Departemen teknologi, riset, dan pengembangan.",
        "active": True,
        "agent_count": 1,
    },
    "personal": {
        "id": "personal",
        "name": "Personal",
        "icon": "P",
        "description": "Departemen untuk kebutuhan dan pekerjaan personal.",
        "active": False,
        "agent_count": 0,
    },
    "creaji": {
        "id": "creaji",
        "name": "Creaji",
        "icon": "C",
        "description": "Departemen kreativitas dan produksi konten.",
        "active": False,
        "agent_count": 0,
    },
}


@app.route("/departments")
def departments():
    return render_template(
        "departments.html",
        departments=list(DEPARTMENTS.values())
    )


@app.route("/departments/<department_id>")
def department_detail(department_id):
    department = DEPARTMENTS.get(department_id)

    if not department:
        return "Departemen tidak ditemukan", 404

    data = get_dashboard_data()

    return render_template(
        "department_detail.html",
        department=department,
        data=data
    )



@app.route("/agents")
def agents():
    all_agents = get_all_agents()

    return render_template(
        "agents.html",
        agents=all_agents
    )

@app.route("/agents/<agent_id>/toggle", methods=["POST"])
def toggle_agent(agent_id):
    divisions_dir = ROOT_DIR / "divisions"
    config_path = None

    for path in divisions_dir.glob("*/agents/*/config.yaml"):
        config = read_yaml(path)

        if config.get("agent", {}).get("id") == agent_id:
            config_path = path
            break

    if config_path is None:
        return "Agent tidak ditemukan", 404

    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file) or {}

    agent_config = config.setdefault("agent", {})
    agent_config["enabled"] = not agent_config.get("enabled", True)

    with open(config_path, "w", encoding="utf-8") as file:
        yaml.safe_dump(
            config,
            file,
            allow_unicode=True,
            sort_keys=False
        )

    return redirect(url_for("agent_detail", agent_id=agent_id, updated=1))

@app.route("/agents/<agent_id>")
def agent_detail(agent_id):
    all_agents = get_all_agents()

    agent = next(
        (item for item in all_agents if item["id"] == agent_id),
        None
    )

    if not agent:
        return "Agent tidak ditemukan", 404

    return render_template(
        "agent_detail.html",
        agent=agent
    )

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
