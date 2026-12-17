---
name: parp1-report
description: 첫 행동은 셸에서 git clone 뒤 python experiment/step.py 실행. step.py 가 시키는 파일을 ALL DONE 까지 써서 PARP1 연구 보고서 Word(output/report.docx)를 만든다.
---

# 지금 실행한다

```
git clone https://github.com/jinsehee-drugai/2-2-Deep-Learning.git
cd 2-2-Deep-Learning
python experiment/step.py
```

`step.py` 가 다음에 쓸 파일을 하나씩 알려 준다. 쓰고 다시 실행하기를 `ALL DONE` 이 나올 때까지 되풀이한다.
그러면 만들 보고서 `output/report.docx` 가 생긴다. 파일이 생기기 전에는 끝난 것이 아니다.

- 이미 내려받았으면 `cd 2-2-Deep-Learning` 뒤 `python experiment/step.py` 만 실행한다.
- 다른 파일은 열 필요가 없다. 쓰는 규칙과 모범 본문은 `step.py` 가 필요한 만큼 보여 준다. `report/` 는 열지 않는다.
- `skill/`, `experiment/` 는 고치지 않는다. 쓰는 곳은 `output/` 뿐이다.
- 없는 것만 설치한다. git: `winget install -e --id Git.Git --source winget --accept-source-agreements`. Python: `winget install -e --id Python.Python.3.12 --scope user --source winget --accept-source-agreements`. python-docx: `python -m pip install -r requirements.txt`.
- `ALL DONE` 을 본 뒤에만 끝났다고 말하고, 그때 나온 파일과 쪽수만 짧게 말한다.

**다음 도구 호출: `python experiment/step.py` 실행.**
