import pandas as pd
import json
import re
from collections import Counter

# Load data
with open('data/guniverse_2026_content.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

texts = list(data['작성내용'].values())
total_docs = len(texts)

def count_occurrences(keywords, texts):
    count = 0
    for text in texts:
        if any(kw.lower() in text.lower() for kw in keywords):
            count += 1
    return count

# Categories
places = {
    "하루정식": ["하루정식", "하루 정식"],
    "미네랄 온천": ["미네랄 온천", "미네랄온천", "해수탕", "노천탕"],
    "조커피랩": ["조커피랩", "조커피", "조커피숍"],
    "소창 공간(체험관/커피)": ["소창체험", "소창기념", "소창커피", "소창 카페", "소창 수건", "소창수건"],
    "국화저수지": ["국화저수지", "저수지"],
    "두촌가": ["두촌가"],
    "올리비아 마켓": ["올리비아 마켓", "올리비아마켓", "땅콩빵"],
    "포도책방": ["포도책방"],
    "마니산": ["마니산"]
}

feelings = {
    "따뜻함/포근함": ["따뜻", "따듯", "따수", "포근", "온기", "뜨끈"],
    "행복/즐거움": ["행복", "즐거", "즐겁", "기분"],
    "감사함": ["감사", "고맙"],
    "힐링/편안함": ["힐링", "편안", "여유", "아늑"],
    "설렘/기대": ["설렘", "설레", "기대"]
}

keywords = {
    "아침 루틴(물/차)": ["아침", "따뜻한 물", "물 한잔", "차 한잔"],
    "도서/기록": ["책", "서점", "독서", "책방", "일기", "기록", "글쓰기"],
    "산책/러닝/등산": ["산책", "걷기", "러닝", "운동", "등산", "정상"],
    "영감/창작": ["영감", "소설", "창작"],
    "미션/프로그램": ["미션", "프로그램", "회고"]
}

place_counts = {k: count_occurrences(v, texts) for k, v in places.items()}
feeling_counts = {k: count_occurrences(v, texts) for k, v in feelings.items()}
keyword_counts = {k: count_occurrences(v, texts) for k, v in keywords.items()}

def format_all(counts, total):
    sorted_counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return [(name, count, round(count/total * 100, 1)) for name, count in sorted_counts]

all_places = format_all(place_counts, total_docs)
all_feelings = format_all(feeling_counts, total_docs)
all_keywords = format_all(keyword_counts, total_docs)

report = {
    "Total Documents": total_docs,
    "All Places": all_places,
    "All Feelings": all_feelings,
    "All Keywords": all_keywords
}

with open('data/analysis_results.json', 'w', encoding='utf-8') as f:
    json.dump(report, f, ensure_ascii=False, indent=4)

print("Analysis completed successfully saved to JSON")
