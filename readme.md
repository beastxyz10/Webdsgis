# 동신포장사 작업관리 시스템

`agents.md` 요구사항을 바탕으로 만든 Flask 웹 프로젝트입니다.

## 기능

- 파일명, 발주번호 기준 like 검색
- 검색 결과 10건씩 페이지 표시
- 모바일 화면에 맞춘 큰 글씨 UI
- 발주번호 like 검색 후 `box_no` 선택
- 옆판작업일, 밑판작업일, 하조완료일 저장
- 미작업 레코드/수량/금액 합계 조회

## 실행 방법

1. Python 3.11 이상 권장
2. 패키지 설치

```bash
pip install -r requirements.txt
```

3. 환경변수 파일 생성

`requirements.txt` 설치만으로 `.env` 파일이 자동 생성되지는 않습니다.
직접 `.env.example`을 복사해서 `.env` 파일을 만들어 주세요.

```bash
copy .env.example .env
```

`.env.example`는 예시 파일이고, 실제 실행 시 자동으로 읽히는 파일명은 `.env`입니다.
즉 `.env.example`를 그대로 쓰는 것이 아니라 `.env`로 복사해서 사용해야 합니다.

4. `.env` 파일 수정

앱 포트와 DB 접속값을 `.env`에서 관리할 수 있습니다.

`.env.example`의 값을 환경에 맞게 수정하세요. 실제 DB 비밀번호는 코드에 포함하지 말고 `.env`에서만 관리합니다.

5. 서버 실행

```bash
python app.py
```

6. 브라우저 접속

```text
http://localhost:5004
```

## 환경변수

- `DB_HOST`: 기본값 `127.0.0.1`
- `DB_PORT`: 기본값 `3306`
- `DB_USER`: DB 계정 (필수)
- `DB_PASSWORD`: DB 비밀번호 (필수)
- `DB_NAME`: DB 이름 (필수)
- `SECRET_KEY`: Flask 세션 키
- `APP_HOST`: Flask 바인딩 주소, 기본값 `0.0.0.0`
- `APP_PORT`: Flask 포트, 기본값 `5004`
- `FLASK_DEBUG`: `true` 또는 `false`

## 화면 설명

- `/search`: 오더번호 조회
- `/work`: 작업내역 등록
- `/summary`: 미작업 수량 / 금액 조회
- `/health/db`: DB 연결 성공 여부 확인

## 참고

- 작업등록은 `sales_doc_no LIKE '%입력값%'` 와 `box_no = 선택값` 조건으로 해당 레코드를 수정합니다.
- DB 사용자/비밀번호/DB명은 환경변수 미설정 시 실행되지 않도록 처리되어 있습니다.
