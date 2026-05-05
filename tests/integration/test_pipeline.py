import subprocess

subprocess.run(
    ["python", "python/main.py"],
    check=True
)

print("integration passed")