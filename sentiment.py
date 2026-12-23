# -*- coding: utf-8 -*-
"""情感分析模块：基于情感词典的规则分析（纯标准库，无重依赖）。

算法思路：扫描文本中的情感词，向前查看否定词与程度副词，据此给情感词计分，
最终累加得到整体情感倾向（正面/负面/中性）。
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
LEXICON_PATH = os.path.join(BASE, "lexicon.json")

with open(LEXICON_PATH, encoding="utf-8") as f:
    LEX = json.load(f)

POS = LEX["positive"]
NEG = LEX["negative"]
DEG = LEX["degree"]
NOT = LEX["negation"]


def _scan(text, words, base_val):
    """在文本中查找情感词，返回累计分值与命中的关键词。"""
    score = 0.0
    hits = []
    for w in words:
        idx = text.find(w)
        while idx != -1:
            before = text[max(0, idx - 2):idx]
            neg = any(n in before for n in NOT)
            deg = any(d in before for d in DEG)
            val = base_val * (2.0 if deg else 1.0) * (-1.0 if neg else 1.0)
            score += val
            hits.append(w)
            idx = text.find(w, idx + 1)
    return score, hits


def analyze(text):
    """返回 {"label": "正面|负面|中性", "score": float, "keywords": [...]}"""
    pos_score, pos_words = _scan(text, POS, 1.0)
    neg_score, neg_words = _scan(text, NEG, -1.0)
    score = round(pos_score + neg_score, 2)

    if score > 0.3:
        label = "正面"
    elif score < -0.3:
        label = "负面"
    else:
        label = "中性"

    keywords = list(dict.fromkeys(pos_words + neg_words))
    return {"label": label, "score": score, "keywords": keywords}
