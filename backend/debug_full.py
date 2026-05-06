import sys
sys.path.insert(0, '.')
from contradiction_engine import ContradictionEngine

engine = ContradictionEngine()
text = '这个项目的成本是100元。实际上，这个项目的成本是200元。'

print('原始文本:', text)
print()

sentences = engine._split_sentences(text)
print('分割后的句子:', sentences)
print()

features_list = []
for s in sentences:
    features = engine._extract_features(s)
    features_list.append(features)
    print(f'句子: "{s}"')
    print(f'  数字: {features["numbers"]}')
    print(f'  实体: {features["entities"]}')
    print()

print('开始检测矛盾...')
for i in range(len(features_list)):
    for j in range(i+1, len(features_list)):
        fa = features_list[i]
        fb = features_list[j]
        
        # 检测反义词
        antonym = engine._detect_antonym(fa, fb)
        print(f'句子{i+1} vs 句子{j+1} - 反义词检测:', antonym)
        
        # 检测数字
        numeric = engine._detect_numeric(fa, fb)
        print(f'句子{i+1} vs 句子{j+1} - 数字检测:', numeric)
        
        # 检测时间
        temporal = engine._detect_temporal(fa, fb)
        print(f'句子{i+1} vs 句子{j+1} - 时间检测:', temporal)
        print()