import platform

print("Hello from my Python app inside Docker!")
print(f"Python version: {platform.python_version()}")
print(f"Operating system: {platform.system()}")