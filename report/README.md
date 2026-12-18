# 최종 보고서

Solar Pro 4 가 이 저장소로 쓴 최종 보고서(docx, pdf)가 있는 폴더다. 재현하는 에이전트는 열지 않는다.

# 저장소 설명 (사람이 읽는 것)

## 폴더

| 폴더 | 내용 |
|---|---|
| `experiment/` | 딥러닝 모델로 계산한 결과(`data/`), 그림 코드(`scripts/`), 그린 그림(`figures/`), 보고서 도구(`*.py`, `export_pdf.ps1`) |
| `skill/` | 에이전트가 읽는 것: `SKILL.md`(할 일), 모범 본문 `answer_key/model_ko/model_draft.md`, 그림·표·서식 `assets/` |
| `report/` | 최종 보고서(Solar 가 이 저장소로 쓴 것). **재현하는 에이전트는 열지 않는다** |

## 재현하는 법

필요한 것: Windows, [opencode](https://opencode.ai) 와 Upstage Solar Pro 4, Git, Python 3.6 이상. 꾸러미(`requirements.txt`)가 없으면 `step.py` 가 저장소 안 `.venv` 에 스스로 설치한다. git 이나 Python 이 없을 때 할 일은 저장소 맨 위 README 에 있다. Microsoft Word 가 있으면 PDF 를 만들고 쪽수를 잰다.

빈 폴더에서 한 번 요청한다(모델 `upstage/solar-pro4`, 추론 강도 `max`):

```
opencode run -m upstage/solar-pro4 --variant max --auto "https://github.com/jinsehee-drugai/2-2-Deep-Learning, 이 저장소의 스킬을 읽고 보고서를 작성하라."
```

에이전트는 저장소를 받고 `python experiment/step.py` 가 알려 주는 대로 세 단계(초안 → 다시 대조 → 배치·내보내기)를 한다. 도구가 절마다 내용을 내어주고 검사하며, 끝나면 `output/run_report.md` 를 적는다.

## 밝혀 두는 것

- **모범 본문이 skill 에 들어 있다.** 저자의 완성 보고서 본문(한국어)이다. 에이전트는 이것을 참고해서 쓰며, 숫자·이름·방향·결론을 같게 맞춘다. 문장이 모범과 같은 곳도 있고 다른 곳도 있다. 어느 쪽이든 괜찮다. 즉 이 저장소는 처음부터 새로 쓰는 것이 아니라 **재현**을 위한 것이다.
- 그림, 표, 표 범례, 그림 캡션, 참고문헌, 서식은 주어진 파일을 배치한다.
- 검사 도구(`check_draft.py`, `check_docx.py`, `step.py`)는 초안을 모범 본문과 글자 수준에서 대조한다. 모범과 문장이 같다는 이유로는 거절하지 않는다. 숫자·이름·방향·낱말이 틀린 문단은 거절하고, 세 번 거절된 문단은 통과시키고 그 수를 `run_report.md` 에 적는다. 뜻이 맞는지까지 다 알지는 못한다.
- 문단마다 꼭 들어갈 낱말(`skill/answer_key/required_words.md`)은 그 문단 안에 있어야 하고, 모범에 없는 "입증" 같은 센 말은 거절한다. 낱말 검사일 뿐이라 뜻이 모두 같다는 확인은 아니다.
- 역할: 본문(`output/` 의 초안)과 배치 스크립트는 에이전트가 쓴다. 자료, skill, 도구는 Claude 의 도움으로 준비했다. 보고서 문장을 손으로 고치지 않았다.
- 모든 후보는 계산 예측이며 실험으로 확인한 것이 아니다.

## 시험 기록

빈 폴더에서 저장소 주소가 든 한 문장만 주고 Solar Pro 4(max)를 불러 시험하는 중이다. 결과는 끝나는 대로 이 자리에 적는다.
