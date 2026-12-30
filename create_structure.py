from pathlib import Path

#project folders
folders = [
    "app",
    "app/static/css",
    "app/static/js",
    "app/templates",
    "workers",
    "infra",
    "scripts",
    "docs",
]

#project files
files = [
    #root files
    "README.md",
    "requirements.txt",
    ".env",
    ".gitignore",
    ".env.example",

    #backend files
    "app/__init__.py",
    "app/config.py",
    "app/main.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrail.py",
    "app/graph.py",
    "app/obersability.py",

    #Frontend

    "app/templates/index.html",

    "app/static/css/styles.css",
    
    "app/static/js/app.js",

    # Document ingestion

    "worker/_init__.py",

    "worker/ingest.py",
    # Database

    "infra/schema.sql",

    "scripts/init_db.py",
    #documentation files
    "docs/SETUP.md",
    "docs/RIUS_OBSERVABILITY.md",
]
def create_structure():
    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)
    for file in files:
        path = Path(file)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)

    print("Project folders and files created successfully!")
    print(f"total folders:{len(folders)}")
    print(f"total files:{len(files)}")

if __name__ == "__main__":
    create_structure()