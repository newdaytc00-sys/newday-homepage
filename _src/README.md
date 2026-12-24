# 홈페이지 소스

`index.html`(한국어)과 `en.html`(영문)은 이 폴더의 스크립트로 만들어집니다.
GitHub Pages는 `_`로 시작하는 폴더를 공개하지 않으므로 이 폴더는 사이트에 노출되지 않습니다.

## 어디서 열리나 (2026-12-25부터)

`newdaytc.com`은 GitHub Pages가 아니라 Hostinger VPS가 보여 줍니다(대표님 「주소창도 newdaytc.com/trend로」). VPS의 `/docker/newdaytc/home`이 이 저장소의 클론이고, cron이 5분마다 `git pull --ff-only`로 받으니 `main`에 올리면 5분 안에 반영됩니다. nginx가 `/_src/`는 404, `/.git`은 403으로 막습니다. `newdaytc.com/trend/…`는 같은 VPS의 AI 직원 사이트(newday-ai 저장소, ERP 로그인)입니다.
`404.html` 맨 위의 `/trend` 넘겨주기(→ `ai.newdaytc.com`)는 GitHub Pages 때 쓰던 것으로, VPS에서는 `/trend/`를 nginx가 먼저 처리해 쓰이지 않습니다. GitHub Pages는 2026-12-25에 정리했습니다: VPS에서만 답하는 것을 확인한 뒤 `CNAME` 파일을 지웠고, 저장소 Settings → Pages의 Custom domain은 관리자가 비웁니다. 이 저장소를 다시 Pages로 열 일은 없습니다.

- `build_base.py` — 디자인(CSS), 실제 회사 정보, 한국어·영문 문구
- `sample_ko.py`, `sample_en.py` — 예시 섹션(거래처, 설비 수치, 일정, 인증, 갤러리, 후기, 소식). 실제 내용으로 바꿀 때 수정하거나 빼면 됩니다.
- `build.py` — 위 세 개를 순서대로 실행

다시 만들기:

    python _src/build.py

이전 디자인은 `v1/`에 보관되어 있습니다.

아이콘(2026-12-23, 대표님 「A안 그림형」): 탭·홈 화면 아이콘은 `assets/icon.svg`, `icon-180/192/512/maskable.png`, `manifest.webmanifest`. `assets/apple-touch-icon.png`(N)는 검색엔진에 알려 주는 회사 로고로만 씁니다.
