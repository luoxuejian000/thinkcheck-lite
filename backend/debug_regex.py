import re

text = '这个项目的成本是100元。实际上，这个项目的成本是200元。'
pattern = r'(\d+\.?\d*)(%|元|美元|人|天|小时|分钟)?'

matches = list(re.finditer(pattern, text))
print('所有匹配:')
for m in matches:
    print(f'  匹配: {m.group()}, 数字: {m.group(1)}, 单位: {m.group(2)}')