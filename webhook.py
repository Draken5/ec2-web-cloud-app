from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    os.system("cd /home/ubuntu/YOUR-REPO-NAME && git pull origin main")
    os.system("sudo systemctl restart flaskapp")
    return "updated", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
