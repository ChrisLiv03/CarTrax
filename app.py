from flask import Flask, render_template, Response
from obdRead import dataUp
import json
import time

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route('/stream')
def stream():
    def rpm():
        while True:
            data = dataUp()
            yield f"data: {json.dumps(data)}\n\n"
            time.sleep(0.01)

    return Response(
        rpm(),
        mimetype="text/event-stream"
    )

if __name__ == '__main__':
    app.run(debug=True)