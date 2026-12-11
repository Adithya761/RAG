from importlib.metadata import version

packages = [
    "ollama",
    "chromadb",
    "pypdf",
    "fastapi",
    "pydantic"
]

for package in packages:
    try:
        print(f"{package}: {version(package)}")
    except Exception as e:
        print(f"{package}: {e}")