from flask import Flask
from flask_cors import CORS

from Controllers.controller_naive import naive_route
from Controllers.controller_id3 import id3_route

app = Flask(__name__)
CORS(app)   # penting untuk Next.js

@app.route("/")
def home():
    return {"message": "Backend Flask Connected!"}

# Register
app.register_blueprint(naive_route, url_prefix="/naive")
app.register_blueprint(id3_route, url_prefix="/id3")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
