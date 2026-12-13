
import sys
from pathlib import Path

# Get application folder path
app_path = Path(sys.argv[1])

score = 0
results = []

# Check 1: app.py exists
if (app_path / "app.py").exists():
    score += 20
    results.append("PASS: app.py exists")
else:
    results.append("FAIL: app.py is missing")

# Read application code
if (app_path / "app.py").exists():
    code = (app_path / "app.py").read_text()

    # Check 2: Flask application
    if "Flask" in code:
        score += 20
        results.append("PASS: Flask is used")
    else:
        results.append("FAIL: Flask is missing")

    # Check 3: Home route
    if '@app.route("/")' in code:
        score += 20
        results.append("PASS: Home route exists")
    else:
        results.append("FAIL: Home route is missing")

    # Check 4: Health route
    if '@app.route("/health")' in code:
        score += 20
        results.append("PASS: Health route exists")
    else:
        results.append("FAIL: Health route is missing")

    # Check 5: Application port
    if "port=5000" in code:
        score += 20
        results.append("PASS: Application uses port 5000")
    else:
        results.append("FAIL: Port 5000 is missing")

# Generate evaluation report
report = f"Evaluation Score: {score}/100\n\n"
report += "\n".join(results)

Path("evaluation_report.txt").write_text(report)

print(report)

if score >= 70:
    print("RESULT: APPROVED")
else:
    print("RESULT: REJECTED")
    sys.exit(1)
