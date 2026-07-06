from flask import Flask, render_template, request
import requests
app = Flask(__name__)
API_KEY = "e63cfb002fmshea786037726a3f0p1cce8bjsn7239023b23df"

@app.route("/", methods=["GET", "POST"])
def home():
    data = None
    error = None
    if request.method == "POST":
        pnr = request.form.get("pnr")
        if pnr:
            url = "https://irctc1.p.rapidapi.com/api/v3/getPNRStatus"
            headers = {
                "x-rapidapi-key": API_KEY,
                "x-rapidapi-host": "irctc1.p.rapidapi.com"
            }
            params = {"pnrNumber": pnr}
            try:
                response = requests.get(url, headers=headers, params=params)
                if response.status_code == 200:
                    result = response.json()
                    data = result.get("data", {})
                
                elif response.status_code == 401:
                    error = "Invalid API key. Please check configuration."
                elif response.status_code == 404:
                    error = "Service not found. Try again later."
                elif response.status_code >= 500:
                    error = "Server error. Please try again later."
                # Any other unknown status
                else:
                    error = f"Unexpected error (Code: {response.status_code})"
            except Exception:
                error = "Something went wrong."

    return render_template("index.html", data=data, error=error)

if __name__ == "__main__":
    app.run(debug=True)