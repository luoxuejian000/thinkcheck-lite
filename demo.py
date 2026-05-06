"""ThinkCheck Lite 演示脚本"""
import sys
sys.path.insert(0, 'backend')
from contradiction_engine import ContradictionEngine

text = "这个项目的成本是100元。实际上，这个项目的成本是200元。我支持这个决定。我不支持这个决定。"

engine = ContradictionEngine()
results = engine.analyze(text)

print("=" * 50)
print("  ThinkCheck Lite 矛盾检测演示")
print("=" * 50)
print(f"\n输入文本: {text}\n")
print(f"检测到 {len(results)} 个矛盾:\n")

for i, c in enumerate(results, 1):
    print(f"【矛盾 {i}】")
    print(f"  类型: {c.type}")
    print(f"  描述: {c.description}")
    print(f"  置信度: {c.confidence}")
    print(f"  句子A: {c.sentence_a}")
    print(f"  句子B: {c.sentence_b}")
    print()

if not results:
    print("未发现明显矛盾")