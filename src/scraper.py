import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import os

def scrape_guniverse():
    base_url = "https://www.guniverse.net/jl-community/mission"
    headers = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    all_data = []
    
    for page in range(1, 33):
        print(f"페이지 {page}/32 수집 중...")
        try:
            response = requests.get(base_url, params={'page': page}, headers=headers, timeout=15)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            items = soup.select('li.mission_list_item')
            
            if not items:
                print(f"페이지 {page}에서 데이터를 찾을 수 없습니다. 중단합니다.")
                break
                
            for item in items:
                # 텍스트 추출 및 공백 정리
                content = item.select_one('.text-area h6')
                author = item.select_one('.text-area p')
                date = item.select_one('.text-area span')
                
                content_text = content.get_text(strip=True) if content else ""
                author_text = author.get_text(strip=True) if author else ""
                date_text = date.get_text(strip=True) if date else ""
                
                all_data.append({
                    '페이지': page,
                    '작성내용': content_text,
                    '작성자': author_text,
                    '작성일': date_text
                })
                
            # 서버 부하 방지를 위한 딜레이
            time.sleep(random.uniform(0.5, 1.2))
            
        except Exception as e:
            print(f"페이지 {page} 수집 중 오류 발생: {e}")
            break
            
    if all_data:
        df = pd.DataFrame(all_data)
        
        # 데이터 저장 폴더 확인 및 생성
        output_dir = os.path.join(os.getcwd(), 'data')
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        output_path = os.path.join(output_dir, 'guniverse_mission_data.csv')
        
        # CSV로 저장 (UTF-8-SIG for Excel readability in Korean)
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        print(f"\n총 {len(df)}건의 데이터 수집 완료!")
        print(f"저장 위치: {output_path}")
    else:
        print("수집된 데이터가 없습니다.")

if __name__ == "__main__":
    scrape_guniverse()
