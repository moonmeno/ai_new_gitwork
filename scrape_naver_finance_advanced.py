import requests
from bs4 import BeautifulSoup as bs
import pandas as pd
import time

# ============================================================================
# Naver Finance 종목 데이터 수집 프로그램
# ============================================================================

def scrape_naver_finance():
    """
    Naver Finance에서 시장 지수 종목 정보를 수집합니다.
    """

    # 1️⃣ User-Agent 설정 (봇 차단 우회)
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
    }

    print("🔍 Naver Finance에서 데이터를 수집 중입니다...")
    print("-" * 60)

    try:
        # 2️⃣ 웹페이지 요청
        url = "https://finance.naver.com/sise/sise_market_sum.naver"
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()  # 요청 실패 시 예외 발생

        # 3️⃣ HTML 파싱
        soup = bs(res.text, "lxml")

        # 4️⃣ CSS Selector를 이용한 데이터 추출

        # 종목명 추출
        stock_names = soup.select("div.ellipsis.rank02 > span.checkEllipsis")

        # 현재가 추출
        stock_prices = soup.select("td.number > span.blind")

        # 등락률 추출 (optional)
        stock_changes = soup.select("span.blind")

        print(f"✅ 종목 {len(stock_names)}개 발견")
        print(f"✅ 가격 정보 {len(stock_prices)}개 발견")
        print("-" * 60)

        # 5️⃣ 데이터 정렬
        stocks_list = []

        for i, name in enumerate(stock_names):
            stock_name = name.text.strip()

            # 각 종목에 해당하는 가격 찾기
            price = "정보없음"
            if i * 2 < len(stock_prices):
                price = stock_prices[i * 2].text.strip()

            stocks_list.append({
                "순번": i + 1,
                "종목명": stock_name,
                "현재가": price
            })

        # 6️⃣ DataFrame으로 변환
        df = pd.DataFrame(stocks_list)

        # 7️⃣ 결과 출력
        print("\n📈 상위 10개 종목 정보:")
        print("-" * 60)
        print(df.head(10).to_string(index=False))

        print(f"\n💾 총 {len(df)}개 종목이 수집되었습니다!")

        return df

    except requests.exceptions.ConnectionError:
        print("❌ 네트워크 연결 오류: 인터넷 연결을 확인해주세요.")
        return None
    except requests.exceptions.Timeout:
        print("❌ 요청 시간 초과: 다시 시도해주세요.")
        return None
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return None


def save_to_csv(df, filename="naver_stocks.csv"):
    """
    추출한 데이터를 CSV 파일로 저장합니다.
    """
    if df is not None:
        df.to_csv(filename, index=False, encoding="utf-8-sig")
        print(f"✅ {filename}으로 저장되었습니다!")
    else:
        print("저장할 데이터가 없습니다.")


def save_to_excel(df, filename="naver_stocks.xlsx"):
    """
    추출한 데이터를 Excel 파일로 저장합니다.
    """
    if df is not None:
        try:
            df.to_excel(filename, index=False, engine="openpyxl")
            print(f"✅ {filename}으로 저장되었습니다!")
        except ImportError:
            print("⚠️ openpyxl 라이브러리가 필요합니다. 'pip install openpyxl' 실행하세요.")
    else:
        print("저장할 데이터가 없습니다.")


if __name__ == "__main__":
    # 데이터 수집
    df = scrape_naver_finance()

    # 데이터 저장 (선택사항)
    if df is not None:
        # save_to_csv(df)
        # save_to_excel(df)
        pass
