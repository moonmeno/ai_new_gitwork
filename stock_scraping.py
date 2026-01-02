"""
주식 정보 스크래핑 연습용 코드
BeautifulSoup을 사용하여 HTML에서 종목명과 현재가 추출
"""

from bs4 import BeautifulSoup

# 샘플 HTML (실제로는 requests로 받아올 수 있음)
html_content = """
<tr onmouseover="mouseOver(this)" onmouseout="mouseOut(this)" style="background-color: rgb(255, 255, 255);">
    <td class="no">1</td>
    <td><a href="/item/main.naver?code=005930" class="tltle">삼성전자</a></td>
    <td class="number">128,300</td>
    <td class="number">
        <em class="bu_p bu_pup"><span class="blind">상승</span></em><span class="tah p11 red02">
        8,400
        </span>
    </td>
    <td class="number">
        <span class="tah p11 red01">
        +7.01%
        </span>
    </td>
    <td class="number">100</td>
    <td class="number">7,594,895</td>
    <td class="number">5,919,638</td>
    <td class="number">52.33</td>
    <td class="number">27,682,180</td>
    <td class="number">26.64</td>
    <td class="number">9.03</td>
    <td class="center"><a href="/item/board.naver?code=005930"><img src="https://ssl.pstatic.net/imgstock/images5/ico_debatebl2.gif" width="15" height="13" alt="토론"></a></td>
</tr>
"""

def scrape_stock_info(html):
    """
    HTML에서 주식 정보 추출

    Args:
        html (str): 파싱할 HTML 문자열

    Returns:
        dict: 종목명과 현재가 정보
    """
    soup = BeautifulSoup(html, 'html.parser')

    # 종목명 추출 (class="tltle"인 a 태그)
    stock_name = soup.find('a', class_='tltle')
    stock_name_text = stock_name.text if stock_name else "정보 없음"

    # 현재가 추출 (class="number"인 첫 번째 td)
    price_td = soup.find('td', class_='number')
    current_price = price_td.text.strip() if price_td else "정보 없음"

    return {
        '종목명': stock_name_text,
        '현재가': current_price
    }

def scrape_multiple_stocks(html_list):
    """
    여러 개의 행 정보를 한 번에 추출

    Args:
        html_list (list): HTML 문자열 리스트

    Returns:
        list: 주식 정보 딕셔너리 리스트
    """
    results = []
    for html in html_list:
        results.append(scrape_stock_info(html))
    return results

if __name__ == "__main__":
    # 1. 단일 행 스크래핑
    print("=== 단일 행 스크래핑 ===")
    result = scrape_stock_info(html_content)
    print(f"종목명: {result['종목명']}")
    print(f"현재가: {result['현재가']}")

    print("\n" + "="*30 + "\n")

    # 2. 실제 웹사이트에서 스크래핑하는 예제 (주석 처리)
    print("=== 실제 웹사이트에서 스크래핑 (예제) ===")
    print("""
    import requests

    url = "https://finance.naver.com/sise/"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')

    # tr 태그 찾기
    rows = soup.find_all('tr', {'onmouseover': 'mouseOver(this)'})

    for row in rows:
        result = scrape_stock_info(str(row))
        print(f"{result['종목명']} - {result['현재가']}")
    """)
