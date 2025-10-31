from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)
username = "gk0112"  # Replace with your GitHub username

@app.route("/", methods=["GET", "POST"])
def home():
    content = ""
    if request.method == "POST":
        repo = request.form["repo"]
        file = request.form["file"]
        url = f"https://raw.githubusercontent.com/{username}/{repo}/main/{file}"
        r = requests.get(url)
        content = r.text if r.status_code == 200 else "❌ File not found or repo is private."
    return render_template_string("""
        <h2>🔗 GitHub File Fetcher</h2>
        <form method="post">
            Repo: <input name="repo"><br>
            File: <input name="file"><br>
            <button type="submit">Fetch</button>
        </form>
        <pre>{{content}}</pre>
    """, content=content)

if __name__ == "__main__":
    app.run(debug=True)