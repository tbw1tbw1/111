# -*- coding: utf-8 -*-
"""《人工智能导论》课程设计 —— 文本情感分析系统（Flask 入口）。"""
from flask import Flask, jsonify, render_template, request

import assistant

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "文本不能为空"}), 400
    return jsonify(assistant.analyze(text))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
