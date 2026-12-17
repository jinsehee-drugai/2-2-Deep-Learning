---
name: parp1-report
description: (먼저 `git clone` 으로 저장소를 내려받아 그 폴더에서 한다. 웹으로 읽고 요약하면 실패다.) PARP1 결합 후보 탐색 한국어 보고서(docx·pdf, 본문 11pt, 20쪽 안팎)를 이 폴더의 자료로 쓴다. 세 단계(초안 → 다시 대조 → 배치·내보내기)를 차례로 모두 한다.
---

> ## STOP — 먼저 읽는다
>
> - **"보고서"는 PARP1 결합 후보 탐색 연구 보고서, 곧 Word 파일 `output/report.docx` 다.** 저장소를 분석·설명·요약하는 글이 아니다. 그런 글을 대화창에 쓰고 끝내면 실패다.
> - 첫 행동은 셸 명령이다: `git clone https://github.com/jinsehee-drugai/2-2-Deep-Learning.git`, 그다음 `cd 2-2-Deep-Learning`.
> - **그다음 바로 `python experiment/step.py` 를 실행한다. 다른 파일을 미리 읽지 않는다.**
> - git 이나 Python 이 없으면 설치하고 계속한다(아래 「준비」). 질문하지 않는다.

# 할 일은 하나다

```
python experiment/step.py
```

이 명령이 **다음에 할 일**(어느 파일을 어떻게 쓸지, 무엇을 고칠지)을 알려 준다. 그대로 하고 다시 실행한다.
**`ALL DONE` 이 나올 때까지 되풀이한다.** 그 전에는 어떤 경우에도 끝내지 않는다.

순서는 도구가 정한다: 단계 1 초안(22개 절) → 단계 2 모범과 다시 대조(22개 절) → 단계 3 Word 만들기.
명령을 60~70번 넘게 실행하게 되는 것이 정상이다.

# 누가 무엇을 하는가

- **너**: 한국어 본문을 네 문장으로 쓰고, 다시 대조해 고치고, `output/build_report.py` 를 쓴다.
- **주어진 것**: 모범 본문, 그림, 표, 참고문헌, 검사 도구. 그림·표·숫자는 만들지 않는다. 새 조사·새 계산을 하지 않는다.
- `skill/`, `experiment/` 는 **고치지 않는다.** 쓰는 곳은 `output/` 뿐이다.
- **`report/` 폴더는 열지 않는다.** 인터넷에서 아무것도 가져오지 않는다.

# 쓰는 법

- **문단은 모범을 베끼지 않는다. 뜻을 읽고 네 문장으로 다시 쓴다.** 낱말 한두 개만 바꾸는 것은 베낀 것이다.
  - 예) 모범 "승인된 약이 여럿 있어 비교 기준으로 쓸 수 있다." → 네 문장 "비교 기준으로 삼을 수 있는 승인 약이 이미 여러 개 있다."
- 숫자·영문 이름·인용 번호·굵은 표시는 그대로. 방향(높다/낮다, 있다/없다)과 부정은 빼거나 뒤집지 않는다.
- 낱말과 규칙이 더 궁금하면 `skill/glossary.md`, `skill/common_rules.md`.

# 준비 (없는 것만 설치)

1. `git --version`. 없으면 `winget install -e --id Git.Git --source winget --accept-source-agreements`.
2. `python --version`. 없으면 `winget install -e --id Python.Python.3.12 --scope user --source winget --accept-source-agreements` 뒤 전체 경로를 쓴다(Git Bash: `"$LOCALAPPDATA/Programs/Python/Python312/python.exe"`).
3. `python -m pip show python-docx`. 없으면 `python -m pip install -r requirements.txt`.
4. Microsoft Word 는 설치할 수 없다. 있는지는 도구가 확인하고 `output/run_report.md` 에 적는다.

# 끝났을 때

`ALL DONE` 과 함께 나온 사실(파일, 쪽수)만 짧게 말한다. `ALL DONE` 을 못 보았으면 끝났다고 말하지 않는다.
