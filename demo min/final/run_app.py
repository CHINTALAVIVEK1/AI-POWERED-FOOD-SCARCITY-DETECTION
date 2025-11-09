import subprocess
import sys
import os
import webbrowser

def install_package(package):
    print(f"Installing {package}...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Check and install required packages
required_packages = ["flask", "numpy", "matplotlib"]
for package in required_packages:
    try:
        __import__(package)
    except ImportError:
        install_package(package)

# Create a simple redirect.html file
redirect_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Redirecting...</title>
    <meta http-equiv="refresh" content="0;url=http://127.0.0.1:5000/">
</head>
<body>
    <p>Redirecting to the prediction page...</p>
</body>
</html>
"""

# Write the redirect file
with open("../redirect.html", "w") as f:
    f.write(redirect_html)

# Run the Flask application
print("Starting the Flask application...")
os.system("python \"C:\\Users\\vivek\\demo min\\final\\app.py\"")
