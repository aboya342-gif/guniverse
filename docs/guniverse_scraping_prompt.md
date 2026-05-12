# Guniverse Scraping Prompt

1) HTTP 요청정보와 헤더
- Request URL: `https://www.guniverse.net/jl-community/mission?page={page_num}`
- Request Method: `GET`
- Headers:
  - `Accept`: `text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8`
  - `User-Agent`: `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36`

2) Payload 정보
- Query String Parameters:
  - `page`: 페이지 번호 (1부터 32까지 순차적으로 증가시키며 요청)

3) 응답의 일부를 Response 에서 일부를 복사해서 넣어주기 (전체는 토큰 수 제한으로 어렵습니다.)
- 페이지 소스에 데이터가 직접 렌더링되어 반환되는 SSR 방식입니다.
```html
<li class="mission_list_item" onclick="goView( 3410 )">
    <div class="img-area">
        <img src="/upload/images/thumb/e6ac093c-3b64-42f1-ab74-e76beeb4db52" onerror="this.src='/images/no-image.png'">
    </div>
    <div class="text-area">
        <h6>N차 방문이 얼마나 많은지 알 수 있는 강화유니버스 방명록 :0</h6>
        <p>강수풀</p>
        <span>2026. 04. 27</span>
    </div>
</li>
```

4) 한페이지가 성공적으로 수집되는지 확인하기
- BeautifulSoup 등을 이용하여 `ul.list-wrap` 내의 `li.mission_list_item` 태그를 찾고, 내부의 `h6`(제목/내용), `p`(작성자), `span`(날짜) 정보를 파싱하면 됩니다.