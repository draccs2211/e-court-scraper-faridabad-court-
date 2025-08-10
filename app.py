from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime
from scraper import get_case_details  # Replace with actual import if in separate file

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        case_number = request.form.get("case_number", "123").strip()
        case_type = request.form.get("case_type", "Civil Suit").strip()
        year = request.form.get("year", "2023").strip()

        # Redirect to result page with query parameters
        return redirect(url_for("result", 
                                case_number=case_number, 
                                case_type=case_type, 
                                year=year))
    return render_template("index.html")


@app.route("/result")
def result():
    case_number = request.args.get("case_number", "123")
    case_type = request.args.get("case_type", "Civil Suit")
    year = request.args.get("year", "2023")

    # Call the Selenium scraper function here
    data = get_case_details(case_number, case_type, year)

    # Optionally, save results to a JSON file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"case_result_{timestamp}.json"
    with open(f"static/{filename}", "w") as f:
        json.dump(data, f, indent=2)

    return render_template("result.html", data=data, filename=filename)


if __name__ == "__main__":
    app.run(debug=True)
