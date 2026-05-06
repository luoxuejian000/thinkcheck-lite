"""
ThinkCheck Lite API - 轻量矛盾检测服务

部署到 Vercel 或任意 Python 服务器

"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contradiction_engine import ContradictionEngine
import time


app = FastAPI(title="ThinkCheck Lite", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
engine = ContradictionEngine()

MAX_TEXT_LENGTH = 10000


class CheckRequest(BaseModel):
    text: str
    max_results: int = 5


@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "ThinkCheck Lite",
        "version": "1.0.0",
        "docs": "/docs",
        "full_sdk": "https://github.com/luoxuejian000/-thinkcheck-lib-",
        "max_text_length": MAX_TEXT_LENGTH
    }


@app.post("/api/v1/check")
def check_contradictions(req: CheckRequest):
    start = time.time()
    
    text = req.text.strip()
    
    if not text:
        raise HTTPException(400, {
            "code": "EMPTY_TEXT",
            "message": "文本不能为空",
            "suggestion": "请输入要检测的文本内容"
        })
    
    if len(text) < 10:
        raise HTTPException(400, {
            "code": "TEXT_TOO_SHORT",
            "message": "文本过短",
            "detail": f"当前长度: {len(text)} 字符",
            "suggestion": "请输入至少10个字符的文本"
        })
    
    if len(text) > MAX_TEXT_LENGTH:
        raise HTTPException(400, {
            "code": "TEXT_TOO_LONG",
            "message": "文本过长",
            "detail": f"当前长度: {len(text)} 字符，最大允许: {MAX_TEXT_LENGTH} 字符",
            "suggestion": "请缩短文本或使用 ThinkCheck Harmony 完整SDK处理长文本"
        })
    
    try:
        contradictions = engine.analyze(text)
    except Exception as e:
        raise HTTPException(500, {
            "code": "ANALYSIS_ERROR",
            "message": "分析过程中发生错误",
            "detail": str(e),
            "suggestion": "请检查文本格式或稍后重试"
        })
    
    processing_time = round((time.time() - start) * 1000, 2)
    
    return {
        "request_id": f"req_{int(start * 1000)}",
        "processing_time_ms": processing_time,
        "contradictions": [
            {
                "sentence_a": c.sentence_a,
                "sentence_b": c.sentence_b,
                "type": c.type,
                "description": c.description,
                "confidence": c.confidence
            }
            for c in contradictions[:req.max_results]
        ],
        "count": len(contradictions),
        "status": "success"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)