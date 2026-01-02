import requests
from bs4 import BeautifulSoup as bs
import pandas as pd

# 1. HTTP 요청 설정
# 브라우저로 접근하는 것처럼 위장하기 위해 User-Agent 설정
head = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
}

# 2. Naver Finance 시장 지수 페이지 요청
res = requests.get("https://finance.naver.com/sise/sise_market_sum.naver", headers=head)
soup = bs(res.text, "lxml")

# 3. 종목명과 현재가격 정보를 추출
# CSS selector를 사용하여 데이터 추출
stock_names = soup.select("div.ellipsis.rank02 > span.checkEllipsis")
stock_prices = soup.select("td.number > span.blind")

# 4. 추출한 데이터 확인
print(f"추출된 종목 개수: {len(stock_names)}")
print(f"추출된 가격 개수: {len(stock_prices)}")

# 5. 종목 정보 출력
print("\n=== 주식 정보 ===")
for i, name in enumerate(stock_names[:10]):  # 처음 10개만 출력
    print(f"{i+1}. {name.text}")

# 6. 데이터를 리스트에 저장
stocks_data = []
for i, name in enumerate(stock_names):
    stocks_data.append({
        "종목명": name.text.strip(),
    })

# 7. pandas DataFrame으로 변환
df = pd.DataFrame(stocks_data)
print("\n=== DataFrame 형태 ===")
print(df.head())

# 8. CSV 파일로 저장 (선택사항)
# df.to_csv("naver_stocks.csv", index=False, encoding="utf-8-sig")
# print("\n✓ CSV 파일로 저장되었습니다!")
