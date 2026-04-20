import logging
from flask import Flask

app = Flask(__name__)

logging.basicConfig(
    filename='/app/logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@app.route("/")
def hello():
    logging.info("Hello route was called")
    return "Hello World!"

if __name__ == "__main__":
    logging.info("Server started!")
    app.run(host="0.0.0.0", debug=True)
