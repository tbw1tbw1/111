# -*- coding: utf-8 -*-
"""情感分析编排：词典法 + （大模型分析 or 离线回退）。"""
import llm_client
import prompts
import sentiment


def analyze(text):
    result = sentiment.analyze(text)
    result["mode"] = "offline"

    if llm_client.has_llm():
        try:
            reason = llm_client.chat(prompts.build(text))
            if reason and reason.strip():
                result["llm_reason"] = reason.strip()
                result["mode"] = "llm"
        except Exception:
            pass

    return result
