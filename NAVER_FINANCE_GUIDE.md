# 🌐 Naver Finance 스크래핑 가이드

## 📌 개요

이 프로젝트는 Naver Finance에서 주식 종목 정보를 자동으로 수집하는 Python 스크립트입니다.

---

## 🔧 필수 라이브러리

```bash
pip install requests beautifulsoup4 lxml pandas
```

### 각 라이브러리의 역할

| 라이브러리 | 역할 | 설명 |
|----------|------|------|
| `requests` | HTTP 요청 | 웹사이트에 접속하여 HTML 다운로드 |
| `beautifulsoup4` | HTML 파싱 | HTML을 분석하여 필요한 데이터 추출 |
| `lxml` | HTML 파서 | BeautifulSoup의 성능 향상 |
| `pandas` | 데이터 처리 | 추출한 데이터를 표 형태로 정렬 |

---

## 💻 코드 상세 설명

### 1️⃣ User-Agent 설정

```python
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36..."
}
```

**왜 필요한가?**
- 웹사이트는 봇(자동화 프로그램)의 접근을 차단하려고 함
- User-Agent를 설정하면 우리의 요청이 실제 브라우저에서 온 것처럼 보임
- 차단 우회 가능

---

### 2️⃣ 웹페이지 요청

```python
url = "https://finance.naver.com/sise/sise_market_sum.naver"
res = requests.get(url, headers=headers, timeout=10)
```

**설명:**
- `requests.get()`: GET 요청으로 웹페이지 다운로드
- `headers`: 위에서 설정한 User-Agent 포함
- `timeout=10`: 10초 이상 응답이 없으면 타임아웃

**반환값:**
- `res.text`: HTML 코드 (문자열)
- `res.status_code`: HTTP 상태 코드 (200 = 성공)

---

### 3️⃣ HTML 파싱

```python
soup = bs(res.text, "lxml")
```

**설명:**
- `res.text`: 받은 HTML 문자열
- `"lxml"`: HTML 파서 (html.parser도 가능하지만 lxml이 빠름)
- `soup`: 파싱된 HTML 객체 (이제 데이터 추출 가능)

---

### 4️⃣ CSS Selector를 이용한 데이터 추출

```python
stock_names = soup.select("div.ellipsis.rank02 > span.checkEllipsis")
stock_prices = soup.select("td.number > span.blind")
```

**CSS Selector 문법:**
```
div.ellipsis.rank02     → class가 "ellipsis"와 "rank02"인 div 태그
> span.checkEllipsis    → 그 안의 class가 "checkEllipsis"인 span 태그
```

**예시:**
```html
<!-- HTML 원본 -->
<div class="ellipsis rank02">
    <span class="checkEllipsis">삼성전자</span>
</div>

<!-- 추출 결과 -->
[<span class="checkEllipsis">삼성전자</span>, ...]
```

---

### 5️⃣ 데이터 추출

```python
for i, name in enumerate(stock_names):
    stock_name = name.text.strip()  # HTML 태그 제거, 공백 제거
```

**메서드 설명:**
- `.text`: HTML 태그를 제거하고 텍스트만 추출
- `.strip()`: 양쪽 공백 제거 ("  삼성전자  " → "삼성전자")

---

### 6️⃣ 데이터 정렬

```python
stocks_list = []
stocks_list.append({
    "순번": i + 1,
    "종목명": stock_name,
    "현재가": price
})
```

**설명:**
- 딕셔너리로 데이터 정렬
- `append()`: 리스트에 추가

**결과:**
```python
[
    {"순번": 1, "종목명": "삼성전자", "현재가": "70,000"},
    {"순번": 2, "종목명": "현대차", "현재가": "218,000"},
    ...
]
```

---

### 7️⃣ DataFrame으로 변환

```python
df = pd.DataFrame(stocks_list)
```

**변환 전:**
```python
[{...}, {...}, ...]  # 리스트 형태
```

**변환 후:**
```
    순번     종목명      현재가
0    1    삼성전자   70,000
1    2     현대차   218,000
2    3  SK하이닉스   86,500
```

---

## 🚀 실행 방법

### 방법 1: 기본 버전
```bash
python scrape_naver_finance.py
```

### 방법 2: 고급 버전 (권장)
```bash
python scrape_naver_finance_advanced.py
```

---

## 💾 데이터 저장

### CSV로 저장
```python
df.to_csv("stocks.csv", index=False, encoding="utf-8-sig")
```

### Excel로 저장
```bash
pip install openpyxl  # 필요하면 설치
```

```python
df.to_excel("stocks.xlsx", index=False)
```

---

## 🔍 CSS Selector 찾는 방법

1. **브라우저 개발자 도구 열기** (F12 또는 우클릭 → 검사)
2. **Elements 탭**에서 원하는 요소에 마우스 올리기
3. **HTML 코드 확인**
4. **class 이름으로 selector 만들기**

**예시:**
```html
<span class="checkEllipsis">삼성전자</span>
```
→ Selector: `span.checkEllipsis`

---

## ⚠️ 주의사항

1. **과도한 요청 금지**
   - 한 번에 너무 많은 요청을 하면 차단됨
   - 요청 사이에 `time.sleep(1)` 추가

2. **웹사이트 이용약관 확인**
   - 각 사이트의 `robots.txt` 확인
   - 저작권 준수

3. **User-Agent 변경**
   ```python
   headers = {
       "user-agent": "Mozilla/5.0 (다양한 버전 사용)"
   }
   ```

---

## 🐛 에러 해결

### ConnectionError
```
오류: Unable to connect
원인: 인터넷 연결 끊김
해결: 네트워크 연결 확인
```

### Timeout
```
오류: Request timeout
원인: 서버 응답 지연
해결: timeout 값 늘리기 → timeout=20
```

### Empty Result
```
오류: 데이터가 없음
원인: 웹사이트 HTML 구조 변경
해결: 개발자 도구로 selector 재확인
```

---

## 📊 활용 예시

### 1. 일일 데이터 자동 수집
```python
import schedule
import time

def daily_scrape():
    df = scrape_naver_finance()
    df.to_csv(f"stocks_{date.today()}.csv")

schedule.every().day.at("09:00").do(daily_scrape)

while True:
    schedule.run_pending()
    time.sleep(1)
```

### 2. 특정 종목만 추출
```python
df_samsung = df[df['종목명'] == '삼성전자']
print(df_samsung)
```

### 3. 가격 비교
```python
df_sorted = df.sort_values('현재가', ascending=False)  # 내림차순
print(df_sorted.head(10))  # 상위 10개
```

---

## 📚 추가 학습 자료

- [Requests 공식 문서](https://requests.readthedocs.io/)
- [BeautifulSoup 공식 문서](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Pandas 공식 문서](https://pandas.pydata.org/docs/)
- [CSS Selector 튜토리얼](https://www.w3schools.com/cssref/selectors.asp)

---

## ✅ 완료 체크리스트

- [ ] 라이브러리 설치 완료
- [ ] 코드 실행 성공
- [ ] 데이터 추출 확인
- [ ] CSV/Excel 저장 완료
- [ ] CSS Selector 이해
