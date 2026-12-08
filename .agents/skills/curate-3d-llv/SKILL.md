---
name: curate-3d-llv
description: Awesome-3D-Low-Level-Vision의 논문 후보와 기존 arXiv 항목을 공식 출판 기록 및 README와 대조해 수록 여부를 검토한다.
---

# 3D Low-Level Vision 논문 검토

읽기 전용으로 실행한다. 결과는 대화에 출력한다. README 편집, PR 생성, GitHub Actions 및 일정 등록은 이 검토의 범위 밖이다.

## 후보와 근거

후보가 주어지면 해당 논문을 검토한다. 후보가 없으면 아래 학회 및 저널의 공식 목록에서 관련 논문을 찾고, README에서 arXiv로 표기한 논문의 정식 출판 여부도 조회한다. 사용자가 기간을 지정하면 그 범위를 따른다.

- 학회는 CVPR, ICCV, ECCV, SIGGRAPH, SIGGRAPH Asia, NeurIPS, ICLR, ICML, AAAI를 대상으로 한다.
- 저널은 TPAMI, IJCV, TIP, TVCG, ACM TOG, Computer Graphics Forum, IEEE TMM을 대상으로 한다.
- 학회 공식 채택 목록, 본 학회 프로시딩, 공식 OpenReview 채택 결정 또는 저널 출판사 논문 페이지에서 제목, 학회·저널명, 연도를 확인한다. 워크숍과 본 학회를 구분한다. arXiv, 저자 홈페이지, 검색 결과는 후보 탐색에 활용한다. 공식 근거를 확인할 수 없는 후보는 제외 사유에 그 사실을 적는다.

## 수록 판단

초록이나 본문에서 3D 장면 복원·렌더링과의 관련성, 해결하려는 열화, 평가한 과제를 확인한다. 신규 수록 위치는 README의 **4.1 Super-Resolution**, **4.2 Deblurring**, **4.3 Weather Degradation Removal**, **4.4 Restoration**, **4.5.1 Low-light Enhancement**로 한정한다. 적합한 하위 절이 있으면 함께 표시한다.

4.5 Enhancement 아래에서는 저조도 입력의 복원·향상을 직접 다루는 경우만 신규 수록한다. **4.5.2 Detail Enhancement**와 **4.5.3 Texture Enhancement**는 기존 자료를 찾을 때만 참고한다. 일반적인 안티앨리어싱, 디테일 개선, 텍스처 생성·보정만으로는 Super-Resolution이나 Restoration에 배정하지 않는다. 반대로 저해상도 관측에서 고해상도 뷰를 복원하는 등 허용 과제가 논문의 직접적인 목표라면, 제목에 detail 또는 texture가 있어도 그 과제에 따라 판단한다.

README의 전체 논문 표에서 DOI, arXiv ID, 제목을 대조한다. 링크가 깨졌거나 제목이 바뀌었으면 저자와 논문 내용으로 동일성을 확인한다. 기존 arXiv 항목의 정식 출판을 확인하면 해당 행의 위치와 변경할 서지정보를 제시한다. 같은 논문에 정식 출판 행도 있으면 두 행을 함께 지목한다. 기존 행의 서지정보 갱신은 신규 수록 범위를 넓히지 않는다. 이미 정확하게 수록된 논문은 중복으로 제외한다.

## 검토 결과

아래 세 제목만 사용한다. 각 후보는 한 곳에만 기록하고 빈 그룹은 ‘없음’으로 표시한다.

- **신규 추가** — 논문명, 학회·저널과 연도, 제안할 README 절, 과제 적합성, 공식 근거 링크.
- **기존 항목 갱신** — 기존 README 절과 논문명, 현재 표기 → 확인된 표기, 같은 논문으로 판단한 근거와 공식 링크.
- **제외와 근거** — 논문명, 구체적인 제외 사유, 판단에 사용한 출처. 공식 출판 여부가 미확인인 경우 확인한 범위를 밝힌다.
