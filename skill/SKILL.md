---
name: parp1-report
description: (먼저 `git clone` 으로 저장소를 내려받아 그 폴더에서 한다. 웹으로 읽고 요약하면 실패다.) PARP1 결합 후보 탐색 한국어 보고서(docx·pdf, 본문 11pt, 20쪽 안팎)를 이 폴더의 자료로 쓴다. 세 단계(초안 → 다시 대조 → 배치·내보내기)를 차례로 모두 한다.
---

> ## STOP — 먼저 읽는다
>
> - **"보고서"는 PARP1 결합 후보 탐색 연구 보고서, 곧 Word 파일 `output/report.docx` 다.** 이 저장소를 분석·설명·요약하는 글이 아니다. 그런 글을 대화창에 쓰고 끝내면 실패다.
> - **이 저장소를 웹 읽기 도구로 읽고 요약하면 실패다.** 첫 행동은 셸 명령이다: `git clone https://github.com/jinsehee-drugai/2-2-Deep-Learning.git`, 그다음 `cd 2-2-Deep-Learning`.
> - 그 폴더 안에서만 일한다. 명령은 모두 저장소 맨 위 폴더(`skill/`, `experiment/` 가 있는 곳)에서 친다.
> - 끝난 것은 **파일 `output/report.docx`**(Word 가 있는 컴퓨터는 `output/report.pdf` 도)가 생겼을 때다. 대화창에 쓴 글은 보고서가 아니다.
> - git 이나 Python 이 없다는 것은 멈출 이유가 아니다. 설치하고 계속한다(아래 「준비」).
> - **질문하지 않는다. 사용자에게 명령을 치라고 하지 않는다.** 네 셸로 직접 한다.

# 누가 무엇을 하는가

- **너(Solar)**: 한국어 본문을 네 문장으로 쓰고, 다시 대조해 고치고, `output/build_report.py` 를 써서 Word 를 만든다.
- **주어진 것**: 모범 본문, 그림, 표, 참고문헌, 숫자 목록, 검사 도구. 그림·표·숫자는 만들지 않고 가져다 쓴다. 새 조사·새 계산을 하지 않는다.
- `skill/`, `experiment/` 의 파일은 **고치지 않는다.** 쓰는 곳은 `output/` 뿐이다.
- **`report/` 폴더는 열지 않는다**(이미 제출한 보고서가 있다). 인터넷에서 아무것도 가져오지 않는다.

# 준비 (없는 것만 설치)

1. `git --version`. 없으면 `winget install -e --id Git.Git --source winget --accept-source-agreements`.
2. `python --version`. 없으면 `winget install -e --id Python.Python.3.12 --scope user --source winget --accept-source-agreements` 뒤 전체 경로를 쓴다(Git Bash: `"$LOCALAPPDATA/Programs/Python/Python312/python.exe"`).
3. `python -m pip show python-docx`. 없으면 `python -m pip install -r requirements.txt`.
4. Microsoft Word 는 설치할 수 없다. Word 가 있는지는 네가 판단하지 않는다. 3단계의 도구가 확인한다.

# 읽을 것

| 파일 | 무엇 |
|---|---|
| `skill/answer_key/model_ko/model_draft.md` | **모범 본문 전체.** `<!-- 파일 NN.md -->` 표시로 22개 부분으로 나뉜다. 이것이 정답이다 |
| `skill/outline.md` | 부분마다의 제목, 블록 순서, 그림·표 자리 |
| `skill/common_rules.md` | 쓰는 규칙 |
| `skill/glossary.md` | 낱말 풀이와 쓰는 말 |
| `skill/numbers.md` | 부분마다 쓰는 숫자 |

# 단계 1 — 초안

**지금 바로 시작한다:** `mkdir -p output/draft_v1` 를 실행하고 `output/draft_v1/00.md` 부터 write 도구로 쓴다. `experiment/` 의 도구 코드는 읽지 않아도 된다(사용법은 이 문서에 다 있다). 읽었다고 알리거나 계획을 적고 멈추지 않는다.

`output/draft_v1/` 에 `00.md` … `21.md` 22개를 쓴다. **파일 하나마다**:

1. 모범 본문의 `<!-- 파일 NN.md -->` 부분을 읽는다.
2. 같은 **블록 순서**로 쓴다. 제목 줄(`##`, `###`, `####`)과 `[[FIGURE n]]`, `[[TABLE n]]` 줄은 글자 그대로.
3. **문단은 모범을 베끼지 않는다. 뜻을 읽고 네 문장으로 다시 쓴다.** 그대로 옮긴 문단은 검사가 거절한다.
   - 방법: 그 문단의 요점과 숫자를 먼저 잡고, 문장의 짜임(어순, 잇는 말, 문장 나누기·합치기)을 바꿔 쓴다. 낱말 한두 개만 바꾸는 것은 베낀 것이다.
   - 예) 모범 "승인된 약이 여럿 있어 비교 기준으로 쓸 수 있다." → 네 문장 "비교 기준으로 삼을 수 있는 승인 약이 이미 여러 개 있다."
   - `- `, `> `, `^ ` 줄은 짧은 목록과 식이라 그대로 써도 된다.
   - 말을 바꾸더라도 다음은 모범과 같아야 한다:
   - 숫자(자릿수·쉼표까지)와 영문 이름, 인용 번호 `[n]`, 굵은 표시 `**…**`
   - 방향을 정하는 말(높다/낮다, 있다/없다, 많다/적다, 늘다/줄다)과 부정(않·없·못·아니)의 수
   - 문장이 말하는 요점. 새 주장·새 숫자·새 설명을 더하지 않고, 있는 것을 빼지 않는다
4. 앞머리 `- `(가로줄 항목), `> `(들여쓴 줄), `^ `(가운데 식 줄)는 그대로 두고 한 줄에 하나씩 쓴다.
5. `python experiment/check_draft.py output/draft_v1 NN.md` 로 바로 확인하고, 오류가 있으면 그 파일을 통째로 다시 쓴다.

같은 문단이 두 번 거절되면 조금씩 고치지 않는다. 모범의 그 문단을 다시 읽고 더 가깝게 통째로 새로 쓴다.

마지막에 `python experiment/finish_stage.py 1`. `NOT DONE` 이면 고치고 다시 돌린다.

# 단계 2 — 처음 보는 눈으로 다시 대조

1. `cp -r output/draft_v1 output/draft_v2`. 이후 `draft_v2` 만 고친다.
2. 파일마다 모범 본문을 **다시 열어** 문단을 하나씩 견준다. 요점이 빠졌거나, 방향이 바뀌었거나, 모범에 없는 말이 있으면 그 파일을 다시 쓴다.
3. 파일마다 점검표 `output/draft_v2_checks/NN.md` 를 쓴다. 문단(제목·표시 줄은 빼고 순서대로 1, 2, 3 …)마다 한 줄:
   `06-3 | "네 초안(draft_v2)의 그 문단에서 글자 그대로 복사한 문장 하나" | 숫자 같음 | 방향 같음`
   (`06-3` 은 `06.md` 의 셋째 문단). `- `, `> `, `^ ` 줄은 **한 줄을 한 문단으로** 센다. 문장이 없는 파일은 빈 점검표를 둔다.
4. `output/revision_notes_v2.md` 에 고친 파일과 까닭을 한 줄씩 적는다(고친 것이 없으면 「없음」).
5. `python experiment/finish_stage.py 2`.

# 단계 3 — 배치와 내보내기

1. `output/build_report.py` 를 **네가 쓴다.** `experiment/docx_blocks.py` 를 쓴다(맨 위 설명에 사용법이 그대로 있다). 입력은 `output/draft_v2.md`, 출력은 `output/report.docx`. 글꼴·크기·간격을 손으로 정하지 않는다.
2. `python output/build_report.py`
3. `python experiment/check_docx.py output/report.docx` 가 모두 PASS 가 될 때까지 `build_report.py` 를 고친다.
4. `output/run_report.md` 에 적는다: 쓴 초안, 남은 문제, 설치한 것. **pdf·Word·쪽수는 적지 않는다**(다음 도구가 재서 덧붙인다).
5. `python experiment/finish_stage.py 3`. 이 도구가 Word 로 pdf 를 만들고 쪽수를 잰다. 마지막 대답의 pdf·쪽수는 이 도구의 출력대로 말한다.

**`output/stage3_done.md` 와 `output/report.docx` 가 생기기 전에는 끝내지 않는다.** 한 단계만 하고 멈추지 않는다. 같은 명령이 두 번 실패하면 방법을 바꾼다.

만들지 못했으면 만들었다고 말하지 않는다. 마지막 대답에는 만든 파일 경로, 쪽수, 남은 문제만 짧게 말한다.
