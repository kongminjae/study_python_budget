# 1학년 겨울방학 개인 프로젝트

> 2026.12.22.

## 제작 사유
- 파이썬 패키지 연습 및 복습.


## 주요 기능
- GUI를 이용한 저장 데이터 관리
- csv를 이용한 데이터 저장


## 기술 스택

- csv를 이용해 저장, tkinter을 이용해 화면 구현, datetime을 이용해 날짜 확인.

|   구분   |  사용 기술   |
|   ---    |   ---       |
|   언어   |  Python 3.14 |
|   저장   |   CSV        |
|인터페이스|    tkinter   |
|   시간   |    datetime  |

- 코딩 언어가 Python 3.14, 최저 요구 버전 추후 기술

## 동작방식
- main.py를 통해 interface.py를 호출
- interface.py에서 csv_CRUD.py와 save_time.py를 호출
- csv_CRUD.py에서도 해당 파일만 호출할 시 기본값으로 날짜를 넣기 위해 save_time.py를 호출
- 날짜는 [xx-xx-xx | xx:xx:xx | xxxxxx] 형식으로 ms단위까지 기록/출력됨