import sys
sys.path.insert(0, '.')
from contradiction_engine import ContradictionEngine

engine = ContradictionEngine()
text = '这个项目的成本是100元。实际上，这个项目的成本是200元。'
sentences = engine._split_sentences(text)
print('句子:', sentences)

for s in sentences:
    features = engine._extract_features(s)
    print()
    print('句子:', s)
    print('数字:', features['numbers'])
    print('实体:', features['entities'])