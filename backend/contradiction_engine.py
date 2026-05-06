"""
ThinkCheck Lite 矛盾检测引擎

理论根基：基于晶脉哲学的矛盾动力论，将内在矛盾转化为可量化的检测规则

完整评估体系参见： `https://github.com/luoxuejian000/-thinkcheck-lib-` 


轻量版聚焦"对抗性(A)"维度的显式矛盾，保留规则可配置性体现"谐振调谐论"

如需语义级概念漂移检测，请使用 ThinkCheck Harmony 3.0 SDK

"""


import re
from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class Contradiction:
    sentence_a: str
    sentence_b: str
    type: str          # antonym, numeric, temporal
    description: str
    confidence: float
    evidence: List[str]


class ContradictionEngine:
    def __init__(self):
        # 可配置的反义词词典 (体现"可协商权重"原则)
        self.antonyms: Dict[str, List[str]] = {
            "是": ["不是", "非"],
            "好": ["坏", "差", "不好"],
            "支持": ["反对", "不支持"],
            "增加": ["减少", "降低"],
            "上升": ["下降", "降低"],
            "成功": ["失败"],
            "同意": ["反对", "不同意"],
            "有": ["没有", "无"],
            "可以": ["不可以", "不能"],
            "应该": ["不应该", "不应"],
        }
        # 时间关键词
        self.temporal_keywords: Dict[str, List[str]] = {
            "first": ["首先", "第一", "第一步", "开始"],
            "then":  ["然后", "接着", "接下来", "随后"],
            "last":  ["最后", "最终", "最后一步"]
        }
        # 数字关联实体
        self.numeric_entities: List[str] = ["价格", "费用", "成本", "金额", "数量", "人数", "时间", "天数", "百分比"]


        # 可调阈值 (谐振调谐论)
        self.confidence_threshold: float = 0.6
        self.min_sentence_length: int = 4


    def analyze(self, text: str) -> List[Contradiction]:
        sentences = self._split_sentences(text)
        features = [self._extract_features(s) for s in sentences]
        contradictions = []


        for i in range(len(features)):
            for j in range(i+1, len(features)):
                c = (
                    self._detect_antonym(features[i], features[j]) or
                    self._detect_numeric(features[i], features[j]) or
                    self._detect_temporal(features[i], features[j])
                )
                if c and c.confidence >= self.confidence_threshold:
                    contradictions.append(c)


        return sorted(contradictions, key=lambda x: x.confidence, reverse=True)[:10]


    def _split_sentences(self, text: str) -> List[str]:
        return [s.strip() for s in re.split(r'[。！？!?;；\n]', text) if len(s.strip()) >= self.min_sentence_length]


    def _extract_features(self, sentence: str) -> dict:
        return {
            "text": sentence,
            "antonyms": {w: ops for w, ops in self.antonyms.items() if w in sentence or any(op in sentence for op in ops)},
            "numbers": [
                {
                    "value": float(m.group(1)),
                    "unit": m.group(2) or "",
                    "context": sentence[max(0, m.start()-8):min(len(sentence), m.end()+8)]
                }
                for m in re.finditer(r'(\d+\.?\d*)(%|元|美元|人|天|小时|分钟)?', sentence)
            ],
            "temporal": {cat: any(kw in sentence for kw in kws) for cat, kws in self.temporal_keywords.items()},
            "entities": [e for e in self.numeric_entities if e in sentence]
        }


    def _detect_antonym(self, fa: dict, fb: dict) -> Optional[Contradiction]:
        for word, opposites in self.antonyms.items():
            has_word_in_a = word in fa["text"]
            has_word_in_b = word in fb["text"]
            has_opposite_in_a = any(op in fa["text"] for op in opposites)
            has_opposite_in_b = any(op in fb["text"] for op in opposites)
            
            if (has_word_in_a and has_opposite_in_b) or (has_opposite_in_a and has_word_in_b):
                opposite_word = next((op for op in opposites if op in fa["text"] or op in fb["text"]), "反义词")
                return Contradiction(
                    sentence_a=fa["text"], sentence_b=fb["text"], type="antonym",
                    description=f"反义词矛盾: '{word}' 与 '{opposite_word}' 冲突",
                    confidence=0.8,
                    evidence=[f"反义对: {word} ↔ {opposite_word}"]
                )
        return None


    def _detect_numeric(self, fa: dict, fb: dict) -> Optional[Contradiction]:
        for na in fa["numbers"]:
            for nb in fb["numbers"]:
                if na["unit"] == nb["unit"] and abs(na["value"] - nb["value"]) > 0.001:
                    has_common_entity = bool(set(fa["entities"]) & set(fb["entities"]))
                    if has_common_entity or (fa["entities"] and fb["entities"]):
                        return Contradiction(
                            sentence_a=fa["text"], sentence_b=fb["text"], type="numeric",
                            description=f"数字冲突: {na['value']}{na['unit']} 与 {nb['value']}{nb['unit']}",
                            confidence=0.7,
                            evidence=[f"A上下文: {na['context']}", f"B上下文: {nb['context']}"]
                        )
        return None


    def _detect_temporal(self, fa: dict, fb: dict) -> Optional[Contradiction]:
        if fa["temporal"].get("last") and fb["temporal"].get("first"):
            return Contradiction(
                sentence_a=fa["text"], sentence_b=fb["text"], type="temporal",
                description="时间顺序矛盾: '最后' 出现在 '首先' 之前",
                confidence=0.6,
                evidence=["检测到时间顺序冲突"]
            )
        return None
