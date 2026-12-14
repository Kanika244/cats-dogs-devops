from flask import Flask, render_template, request, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
votes = {"cats": 0, "dogs": 0}
VOTE_COUNTER = Counter("catsdogs_votes_total", "Total votes", ["choice"])
REQUESTS = Counter("catsdogs_http_requests_total", "HTTP requests", ["path"])


@app.route("/", methods=["GET", "POST"])
def index():
    REQUESTS.labels(path="/").inc()
    if request.method == "POST":
        choice = request.form.get("vote")
        if choice in votes:
            votes[choice] += 1
            VOTE_COUNTER.labels(choice=choice).inc()
    return render_template("index.html", votes=votes)


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
