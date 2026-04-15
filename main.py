import json
import pypinyin
import os
from datetime import datetime
from zoneinfo import ZoneInfo

# 1. 한국 시간 설정 및 오늘 날짜
kst = ZoneInfo("Asia/Seoul")
today = datetime.now(kst).strftime("%Y-%m-%d")

# 2. 입력 파일 읽기
with open('input.txt', 'r', encoding='utf-8') as f:
    content = f.read().strip()

if not content:
    exit()

# 3. 병음 변환 로직
result = []
for line in content.split('\n'):
    text = line.strip()
    if not text: continue
    p_list = pypinyin.pinyin(text, style=pypinyin.Style.TONE)
    p_text = " ".join([item[0] for item in p_list])
    result.append({"text": text, "pinyin": p_text})

# 4. 오늘의 파일(output.json) 저장
with open('output.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

# 5. 누적 파일(history.json) 업데이트
history_data = {}
if os.path.exists('history.json'):
    with open('history.json', 'r', encoding='utf-8') as f:
        try: history_data = json.load(f)
        except: history_data = {}

history_data[today] = result

with open('history.json', 'w', encoding='utf-8') as f:
    json.dump(history_data, f, ensure_ascii=False, indent=4)
