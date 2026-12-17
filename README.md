> ## STOP — 코딩 에이전트는 먼저 읽는다
>
> - **"보고서를 작성하라"는 PARP1 연구 보고서 Word 파일 `output/report.docx` 를 만들라는 뜻이다.** 이 저장소를 분석·요약하는 글을 쓰는 것이 아니다. 그러면 실패다.
> - 지금 실행할 명령:
>   1. `git clone https://github.com/jinsehee-drugai/2-2-Deep-Learning.git`
>   2. `cd 2-2-Deep-Learning`
>   3. `python experiment/step.py`
> - 3번 명령이 알려 주는 일을 하고 다시 실행하기를 `ALL DONE` 까지 되풀이한다. 다른 파일을 미리 읽을 필요가 없다.
> - git 이나 Python 이 없으면 설치하고 계속한다. 질문하지 말고 직접 실행한다.

# PARP1 결합 후보 탐색 — 딥러닝 기말 프로젝트

## 폴더

| 폴더 | 내용 |
|---|---|
| `experiment/` | 딥러닝 모델로 계산한 결과(`data/`), 그림 코드(`scripts/`), 그린 그림(`figures/`), 보고서 도구(`*.py`, `export_pdf.ps1`) |
| `skill/` | 에이전트가 읽는 것: `SKILL.md`(세 단계), `outline.md`, `common_rules.md`, `glossary.md`, `numbers.md`, 모범 본문 `answer_key/model_ko/model_draft.md`, 그림·표·서식 `assets/` |
| `report/` | 최종 보고서(Solar 가 이 저장소로 쓴 것). **재현하는 에이전트는 열지 않는다** |

## 재현하는 법

필요한 것: Windows, [opencode](https://opencode.ai) 와 Upstage Solar Pro 4, Git, Python 3.6 이상(`pip install -r requirements.txt`). Microsoft Word 가 있으면 PDF 를 만들고 쪽수를 잰다.

빈 폴더에서 한 번 요청한다(모델 `upstage/solar-pro4`, 추론 강도 `max`):

```
opencode run -m upstage/solar-pro4 --variant max --auto "https://github.com/jinsehee-drugai/2-2-Deep-Learning, 이 저장소의 스킬을 읽고 보고서를 작성하라."
```

에이전트는 저장소를 받고 `python experiment/step.py` 가 알려 주는 대로 세 단계(초안 → 다시 대조 → 배치·내보내기)를 한다. 도구가 절마다 내용을 내어주고 검사하며, 끝나면 `output/run_report.md` 를 적는다.

## 밝혀 두는 것

- **모범 본문이 skill 에 들어 있다.** 저자의 완성 보고서 본문(한국어)이다. 에이전트는 이것을 보고 자기 문장으로 다시 쓰며, 숫자·이름·방향·결론을 같게 맞춘다. 문장을 그대로 옮긴 곳도 있을 수 있다. 즉 이 저장소는 처음부터 새로 쓰는 것이 아니라 **재현**을 위한 것이다.
- 그림, 표, 표 범례, 그림 캡션, 참고문헌, 서식은 주어진 파일을 배치한다.
- 검사 도구(`check_draft.py`, `check_docx.py`, `step.py`)는 초안을 모범 본문과 글자 수준에서 대조한다. 모범 문장을 거의 그대로 옮긴 문단도 거절하되, 세 번 거절된 문단은 통과시키고 그 수를 `run_report.md` 에 적는다. 뜻이 맞는지까지 다 알지는 못한다.
- 역할: 본문(`output/` 의 초안)과 배치 스크립트는 에이전트가 쓴다. 자료, skill, 도구는 Claude 의 도움으로 준비했다. 보고서 문장을 손으로 고치지 않았다.
- 모든 후보는 계산 예측이며 실험으로 확인한 것이 아니다.

## 시험 기록 (2026-12-18)

빈 폴더에서 저장소 주소 한 줄만 주고 Solar Pro 4(max)를 7번 불렀다. 1~6회는 지금보다 앞선 판이다.

| 회 | 결과 |
|---|---|
| 1 | 보고서 완성. 그러나 모든 문장을 모범 그대로 옮김 |
| 2, 3 | 실패. 보고서 대신 저장소를 설명하는 글을 쓰고 끝냄 |
| 4 | Word 생성. 57분이 걸렸고 1·2단계를 닫지 않음 |
| 5 | 완성. 93문단 중 89문단이 모범과 같음 |
| 6 | 완성. 93문단 중 9문단이 같음 |
| 7 | 완성. 93문단 중 1문단, 246문장 중 3문장이 같음. 9.7분, API 비용 약 $1. 전체 25쪽(참고문헌 24쪽부터) |

- `report/` 의 파일은 7회 결과를 손대지 않고 그대로 넣은 것이다.
- 숫자·이름·방향·부정은 도구가 모범과 대조했다. **뜻이 모두 같은지를 따로 읽어 채점하는 일은 끝내지 못했다.**
