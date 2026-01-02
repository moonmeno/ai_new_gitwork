"""
고급 주식 정보 스크래핑 코드
실제 웹사이트에서 데이터를 가져와 처리
"""

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

class StockScraper:
    """주식 정보를 스크래핑하는 클래스"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def scrape_from_url(self, url):
        """
        URL에서 HTML 가져오기

        Args:
            url (str): 스크래핑할 웹사이트 URL

        Returns:
            BeautifulSoup: 파싱된 HTML 객체
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=5)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except requests.exceptions.RequestException as e:
            print(f"요청 실패: {e}")
            return None

    def extract_stock_data(self, row):
        """
        테이블 행에서 주식 데이터 추출

        Args:
            row: BeautifulSoup 행(tr) 객체

        Returns:
            dict: 추출된 주식 정보
        """
        try:
            tds = row.find_all('td')
            if len(tds) < 3:
                return None

            # 종목명
            name_tag = row.find('a', class_='tltle')
            stock_name = name_tag.text.strip() if name_tag else "정보 없음"

            # 현재가 (첫 번째 number 클래스)
            price_td = row.find('td', class_='number')
            current_price = price_td.text.strip() if price_td else "정보 없음"

            # 변동액 (두 번째 number 클래스)
            change_td = None
            for td in tds:
                if td.get('class') and 'number' in td.get('class'):
                    if change_td is None:
                        change_td = td
                    else:
                        change_td = td
                        break

            return {
                '순번': tds[0].text.strip(),
                '종목명': stock_name,
                '현재가': current_price,
                '수집_시간': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        except Exception as e:
            print(f"데이터 추출 중 오류: {e}")
            return None

    def save_to_csv(self, data, filename='stocks.csv'):
        """
        데이터를 CSV 파일로 저장

        Args:
            data (list): 주식 정보 리스트
            filename (str): 저장할 파일명
        """
        if not data:
            print("저장할 데이터가 없습니다.")
            return

        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
            print(f"✓ {filename}에 {len(data)}개의 항목 저장됨")
        except Exception as e:
            print(f"파일 저장 중 오류: {e}")

def demonstrate_basic_parsing():
    """기본 HTML 파싱 데모"""
    print("=" * 50)
    print("기본 HTML 파싱 예제")
    print("=" * 50)

    html = """
    <tr>
        <td class="no">1</td>
        <td><a href="/item/main.naver?code=005930" class="tltle">삼성전자</a></td>
        <td class="number">128,300</td>
    </tr>
    """

    soup = BeautifulSoup(html, 'html.parser')
    row = soup.find('tr')

    if row:
        name = row.find('a', class_='tltle').text
        price = row.find('td', class_='number').text
        print(f"종목명: {name}")
        print(f"현재가: {price}")

def demonstrate_css_selector():
    """CSS 선택자를 사용한 파싱 데모"""
    print("\n" + "=" * 50)
    print("CSS 선택자를 사용한 파싱")
    print("=" * 50)

    html = """
    <table>
        <tr>
            <td class="no">1</td>
            <td><a class="tltle" href="#">삼성전자</a></td>
            <td class="number">128,300</td>
        </tr>
    </table>
    """

    soup = BeautifulSoup(html, 'html.parser')

    # CSS 선택자 사용
    name = soup.select_one('a.tltle').text
    price = soup.select_one('td.number').text

    print(f"종목명: {name}")
    print(f"현재가: {price}")

def demonstrate_filter_function():
    """함수를 사용한 필터링 파싱"""
    print("\n" + "=" * 50)
    print("필터 함수를 사용한 파싱")
    print("=" * 50)

    html = """
    <table>
        <tr>
            <td>1</td>
            <td><a class="tltle">삼성전자</a></td>
            <td class="number">128,300</td>
        </tr>
    </table>
    """

    soup = BeautifulSoup(html, 'html.parser')

    # 특정 클래스를 가진 모든 td 찾기
    numbers = soup.find_all('td', class_='number')
    print(f"number 클래스를 가진 항목: {[td.text for td in numbers]}")

if __name__ == "__main__":
    # 1. 기본 파싱 데모
    demonstrate_basic_parsing()

    # 2. CSS 선택자 데모
    demonstrate_css_selector()

    # 3. 필터 함수 데모
    demonstrate_filter_function()

    print("\n" + "=" * 50)
    print("실제 웹사이트 스크래핑 사용법")
    print("=" * 50)
    print("""
    scraper = StockScraper()
    soup = scraper.scrape_from_url('https://finance.naver.com/sise/')

    if soup:
        rows = soup.find_all('tr', {'onmouseover': 'mouseOver(this)'})
        stocks = [scraper.extract_stock_data(row) for row in rows]
        stocks = [s for s in stocks if s is not None]

        scraper.save_to_csv(stocks)
    """)
