import os
import pandas as pd
import plotly.express as px
from flask import Flask, render_template, request, redirect, url_for, send_file

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

data_store = {}


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]

        if not file:
            return "No file uploaded!"

        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Load into pandas
        if file.filename.endswith(".csv"):
            df = pd.read_csv(filepath)
        elif file.filename.endswith((".xls", ".xlsx")):
            df = pd.read_excel(filepath)
        elif file.filename.endswith(".json"):
            df = pd.read_json(filepath)
        else:
            return "Unsupported file format!"

        data_store["df"] = df

        return redirect(url_for("dashboard"))

    return render_template("index.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "df" not in data_store:
        return redirect(url_for("index"))

    df = data_store["df"]

    # Handle actions
    action = request.form.get("action")
    chart_html = None

    if action == "dropna":
        df.dropna(inplace=True)
    elif action == "fillna":
        df.fillna(0, inplace=True)
    elif action == "deduplicate":
        df.drop_duplicates(inplace=True)
    elif action == "chart":
        col = request.form.get("column")
        chart_type = request.form.get("chart_type")
        if col and col in df.columns:
            if chart_type == "hist":
                fig = px.histogram(df, x=col, nbins=20, title=f"Histogram of {col}")
            elif chart_type == "bar":
                fig = px.bar(df, x=col, title=f"Bar Chart of {col}")
            elif chart_type == "line":
                fig = px.line(df, y=col, title=f"Line Chart of {col}")
            elif chart_type == "scatter":
                num_cols = df.select_dtypes(include="number").columns
                if len(num_cols) > 1:
                    fig = px.scatter(df, x=num_cols[0], y=num_cols[1], title="Scatter Plot")
                else:
                    fig = None
            chart_html = fig.to_html(full_html=False) if fig else None

    # Stats table
    stats = df.describe(include="all").to_html(classes="table table-striped")

    return render_template(
        "dashboard.html",
        stats=stats,
        columns=df.columns,
        chart_html=chart_html
    )


@app.route("/download")
def download():
    if "df" not in data_store:
        return redirect(url_for("index"))

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], "cleaned_dataset.csv")
    data_store["df"].to_csv(filepath, index=False)
    return send_file(filepath, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
