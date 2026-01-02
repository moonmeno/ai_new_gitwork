"""
Naver Finance 스크래핑 사용 예시
"""

import pandas as pd
from datetime import datetime

# 예시 데이터 (실제 스크래핑 결과 시뮬레이션)
sample_data = {
    "순번": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "종목명": ["삼성전자", "현대차", "SK하이닉스", "LG에너지", "삼성SDI",
              "NAVER", "카카오", "SK텔레콤", "포스코", "KT"],
    "현재가": ["70,000", "218,000", "86,500", "412,500", "850,000",
             "105,500", "59,700", "31,950", "72,000", "29,850"]
}

# DataFrame 생성
df = pd.DataFrame(sample_data)

print("=" * 70)
print("📊 Naver Finance 데이터 처리 예시")
print("=" * 70)

# 1️⃣ 전체 데이터 확인
print("\n[1] 전체 데이터 확인")
print("-" * 70)
print(df.to_string(index=False))

# 2️⃣ 상위 5개만 출력
print("\n[2] 상위 5개 종목")
print("-" * 70)
print(df.head(5).to_string(index=False))

# 3️⃣ 특정 종목 찾기
print("\n[3] 특정 종목 찾기 (예: 삼성전자)")
print("-" * 70)
samsung = df[df['종목명'] == '삼성전자']
print(samsung.to_string(index=False))

# 4️⃣ 여러 종목 찾기
print("\n[4] 여러 종목 찾기 (삼성 계열사)")
print("-" * 70)
samsung_group = df[df['종목명'].str.contains('삼성')]
print(samsung_group.to_string(index=False))

# 5️⃣ 가격 수치로 변환 후 정렬
print("\n[5] 가격 내림차순 정렬")
print("-" * 70)
df['숫자가격'] = df['현재가'].str.replace(',', '').astype(int)
df_sorted = df.sort_values('숫자가격', ascending=False)
print(df_sorted[['순번', '종목명', '현재가']].head(10).to_string(index=False))

# 6️⃣ 통계 정보
print("\n[6] 통계 정보")
print("-" * 70)
print(f"평균 가격: {df['숫자가격'].mean():,.0f}")
print(f"최고 가격: {df['숫자가격'].max():,.0f}")
print(f"최저 가격: {df['숫자가격'].min():,.0f}")
print(f"총 종목 수: {len(df)}")

# 7️⃣ CSV 저장 예시
print("\n[7] 데이터 저장")
print("-" * 70)
filename = f"stocks_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
df.to_csv(filename, index=False, encoding="utf-8-sig")
print(f"✅ '{filename}'으로 저장되었습니다!")

# 8️⃣ 필터링 (가격이 10만원 이상)
print("\n[8] 필터링 (가격 10만원 이상)")
print("-" * 70)
expensive = df[df['숫자가격'] >= 100000]
print(expensive[['순번', '종목명', '현재가']].to_string(index=False))

# 9️⃣ 새로운 열 추가 (가격대별 분류)
print("\n[9] 가격대별 분류 추가")
print("-" * 70)

def classify_price(price):
    if price < 50000:
        return "저가"
    elif price < 200000:
        return "중가"
    else:
        return "고가"

df['가격대'] = df['숫자가격'].apply(classify_price)
print(df[['종목명', '현재가', '가격대']].to_string(index=False))

# 🔟 그룹별 통계
print("\n[10] 가격대별 종목 수")
print("-" * 70)
price_group = df['가격대'].value_counts()
print(price_group)

print("\n" + "=" * 70)
print("✅ 예시 완료!")
print("=" * 70)
