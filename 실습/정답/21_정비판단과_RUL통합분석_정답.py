# =====================================================================
#  21 정비 판단과 RUL 통합 실습 8문제 -- 소리 이상탐지부터 스냅샷 정비 리포트까지  (정답)
# =====================================================================
#  푸는 법)
#   1. 정답 파일입니다. 먼저 문제 파일을 직접 풀어 본 뒤에 비교용으로 보세요.
#        맥      python3 실습/정답/21_정비판단과_RUL통합분석_정답.py
#        윈도우  python 실습\정답\21_정비판단과_RUL통합분석_정답.py
#   2. 「이렇게 나오면 맞습니다」 칸과 글자 하나까지 같으면 맞습니다.
#      칸 안의 ( ) 줄은 설명입니다. 화면에는 안 나옵니다.
#   3. 변수 이름은 직접 지으세요. ★ 는 돌리기 전에 답부터 적어 보라는 뜻입니다.
#   4. 함수 이름이 기억 안 나도 괜찮습니다. 문제마다 「쓰는 도구」 칸에 쓰는 모양을 적어 뒀고,
#      「힌트」 에 교안 21 파일(21_정비판단과_RUL통합분석.py)의 어느 섹션을 보면 되는지 적어 뒀습니다.
#   5. [21-1]~[21-7] 은 교안과 같은 표(29_ 세 개)를 씁니다. 교안의 숫자를 조금 바꿔(다른 열 · 다른 설정) 따라 하는 문제입니다.
#      [21-8] 만 다른 데이터(19_ai4i_샘플.csv)를 씁니다. 다른 표에서도 같은 방법이 통하는지 확인하는 문제입니다.
#      [21-7] 은 파일을 저장합니다(outputs/실습/ 아래).
#   6. scikit-learn 이 필요합니다(교안 21 머리말). 「이렇게 나오면」 의 숫자는 scikit-learn 1.9.1 로 돌린 값입니다.
#      숲(RandomForest)의 숫자도 교안 [실제 화면] 과 같은 훈햄 PC 의 값입니다(원래 교안 화면과 조금 다른 까닭은 교안 21 머리말의 대조표).
# =====================================================================

import os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 두 줄은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 아래처럼 파일 이름만 적어도 읽힙니다.

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score, mean_absolute_error,
                             mean_squared_error, precision_score, r2_score, recall_score)
from sklearn.model_selection import train_test_split

# 문제에 쓸 표를 미리 읽어 뒀습니다. 교안 21 과 같은 표입니다.
sound = pd.read_csv("29_mimii_features.csv")  # 설비 6대의 소리 녹음 220행 5열 (교안 [2]~[5])
engines = pd.read_csv("29_cmapss_fd001_sample.csv")  # 엔진 30대의 사이클 기록 5419행 10열 (교안 [6]~[17])
snap = pd.read_csv("29_cmapss_snapshot.csv")  # 엔진 30대의 '지금' 30행 10열 (교안 [18]~[20])
ai = pd.read_csv("19_ai4i_샘플.csv", encoding="utf-8-sig")  # 공작기계 공정 기록 800행 8열 ([21-8] 에서만)

FEATURES = ["rms", "spectral_centroid", "zero_crossing_rate"]  # 소리 특징 셋 (교안과 같음)
SENSORS = ["s2", "s3", "s4", "s7", "s11", "s15"]  # 엔진 센서 여섯 (교안과 같음)
GRADES = ["즉시정비", "계획정비", "정상운영"]  # 교안 [17] 의 등급
BINS = [-np.inf, 30, 60, np.inf]  # 교안 [17] 의 등급 경계


def judgement(target, evidence, status, action):
    """교안 21 [1] 의 판단 문장 함수 그대로. 대상 · 근거 · 판단 · 조치 넷을 다 받아야 만들어집니다."""
    return f"{target}: {evidence} -> {status}. {action}"


# =====================================================================
# [21-1] (1/8) 소리 표 열기 - 평균 대신 중앙값으로, 설비별 정답 세기
# =====================================================================
#  쓰는 도구 : df.shape · s.value_counts().to_dict() · s.nunique() · df.groupby("열")[열목록].median() · 표.loc[1] / 표.loc[0] · df.groupby("열")["열"].sum()
#
#  교안 [2] 는 라벨별 '평균' 으로 정상과 이상을 비교했습니다. 평균은 튀는 값에 끌리니, 중앙값으로 비교해도 같은 결론인지 봅니다.
#  그리고 정답(label)으로 설비마다 진짜 이상 녹음이 몇 개인지 세어 둡니다. [21-3] 에서 모델이 고른 설비와 비교합니다.
#
#  주어진 것)  sound · FEATURES
#  할 일)
#    1. sound 의 크기, label 줄 수(사전), machine_id 종류 수를 한 줄에 출력하세요.
#    2. label 별로 FEATURES 세 열의 중앙값(median)을 표로 출력하세요.
#    3. 이상(1) 중앙값 / 정상(0) 중앙값 을 열마다 소수 둘째 자리까지 사전으로 출력하세요.
#    4. 설비별로 label 이 1 인 녹음 수를 사전으로 출력하세요(0/1 열의 sum = 1 의 개수).
#    -> 아래 화면처럼 7줄
#
#  ★ 중앙값으로 봐도 세 특징 모두 이상 쪽이 클까요? 진짜 이상 녹음이 가장 많은 설비는 어디일까요?
#
#  ── 힌트 ── 교안 21 파일 [2] 참고. groupby 결과는 label 0 · 1 이 줄 이름표인 표라서 .loc[1] 이 이상 줄입니다. 둘을 나누면 열 이름끼리 짝지어 나눕니다.
#

# TODO: 여기에 코드를 쓰세요

print("크기:", sound.shape, "/ label:", sound["label"].value_counts().to_dict(), "/ 설비:", sound["machine_id"].nunique(), "종류")
med = sound.groupby("label")[FEATURES].median()
print(med.to_string())
print("이상 / 정상 (중앙값, 배):", (med.loc[1] / med.loc[0]).round(2).to_dict())
print("설비별 진짜 이상 녹음 수:", sound.groupby("machine_id")["label"].sum().to_dict())

# 해설: 중앙값으로 봐도 세 특징 모두 이상 쪽이 큽니다(1.81 · 1.34 · 1.71배). 교안의 평균 배수(1.81 · 1.37 · 1.77)와 거의 같아, 튀는 값 몇 개가 만든 차이가 아닙니다.
#       진짜 이상 녹음은 M06 이 9개로 가장 많고 M05 가 4개로 가장 적습니다. 교안 [5] 에서 모델이 고른 설비(M03)와 다릅니다. [21-3] 에서 다시 봅니다.
#       label 은 0/1 이라 groupby 뒤 sum() 이 '1 의 개수' 입니다. 녹음 수(count)가 아닙니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    크기: (220, 5) / label: {0: 180, 1: 40} / 설비: 6 종류
#               rms  spectral_centroid  zero_crossing_rate
#    label
#    0      0.31665            1857.65              0.0854
#    1      0.57375            2485.20              0.1460
#    이상 / 정상 (중앙값, 배): {'rms': 1.81, 'spectral_centroid': 1.34, 'zero_crossing_rate': 1.71}
#    설비별 진짜 이상 녹음 수: {'M01': 7, 'M02': 5, 'M03': 8, 'M04': 7, 'M05': 4, 'M06': 9}
# ---------------------------------------------------------------------


# =====================================================================
# [21-2] (2/8) contamination 다이얼을 0.10 으로 돌리면
# =====================================================================
#  쓰는 도구 : IsolationForest(contamination=값, random_state=42) · .fit(X) · .predict(X) · np.where(조건, 1, 0) · pd.crosstab(정답, 판정) · ((조건1) & (조건2)).sum() · (a == b).mean()
#
#  교안 [3] 은 contamination=0.18(이상이 약 18 %)로 두었습니다. 현장에서는 이상이 몇 % 인지 모를 때가 많습니다.
#  다이얼을 0.10 으로 낮게 잡으면 맞춤 · 놓침 · 헛맞춤이 어떻게 바뀌는지 봅니다.
#
#  주어진 것)  sound · FEATURES
#  할 일)
#    1. X 는 FEATURES 세 열만(label 은 빼기). IsolationForest(contamination=0.10, random_state=42) 로 학습 · 판정하고,
#       -1 은 1, 1 은 0 으로 바꿔 판정 결과를 만드세요. 이상 판정 줄 수를 출력하세요.
#       판정은 pd.Series(값, index=sound.index, name="판정") 으로 만드세요. 그래야 crosstab 의 열 이름표가 화면처럼 '판정' 으로 찍힙니다.
#    2. pd.crosstab(label, 판정) 표를 출력하세요.
#    3. 일치율(소수 셋째 자리)과 맞춤 / 놓침 / 헛맞춤 개수를 한 줄로 출력하세요.
#    -> 아래 화면처럼 6줄
#
#  ★ 이상 판정이 22줄쯤으로 줄면 헛맞춤은 줄까요? 놓침은 교안의 9줄에서 몇 줄로 늘까요?
#
#  ── 힌트 ── 교안 21 파일 [3] · [4] 참고. 판정은 sound["anomaly"] 에 넣지 말고 다른 변수에 두세요(교안의 anomaly 와 섞이지 않게). 조건이 둘이면 (조건1) & (조건2).
#

# TODO: 여기에 코드를 쓰세요

X_sound = sound[FEATURES]
iso10 = IsolationForest(contamination=0.10, random_state=42).fit(X_sound)
# 왼쪽부터 읽으면: iso10.predict 로 1/-1 -> np.where 로 -1 은 1, 나머지 0 -> pd.Series 로 sound 와 같은 줄 번호 · 이름 "판정" 을 붙인 열
flag10 = pd.Series(np.where(iso10.predict(X_sound) == -1, 1, 0), index=sound.index, name="판정")
print("이상 판정:", int(flag10.sum()), "줄")
print(pd.crosstab(sound["label"], flag10).to_string())
hit = int(((flag10 == 1) & (sound["label"] == 1)).sum())
miss = int(((flag10 == 0) & (sound["label"] == 1)).sum())
false = int(((flag10 == 1) & (sound["label"] == 0)).sum())
print("일치율", round((flag10 == sound["label"]).mean(), 3), "/ 맞춤", hit, "/ 놓침", miss, "/ 헛맞춤", false)

# 해설: 0.10 이면 이상 판정이 22줄입니다. 헛맞춤은 9 -> 3 으로 줄지만, 놓침은 9 -> 21 로 늘어 진짜 이상 40줄 중 절반 넘게 놓칩니다.
#       일치율도 0.918 -> 0.891 로 떨어집니다. 다이얼을 낮추면 경보가 깔끔해지는 대신 놓침이 늡니다(교안 [10] 임계값과 같은 줄다리기).
#       contamination 은 모델이 정해 주지 않습니다. 이상이 대략 몇 % 인지 아는 사람이 정하는 값입니다(교안 [3]).
#       판정을 Series 로 만들 때 index=sound.index 를 주면 sound 의 열과 줄끼리 짝이 맞습니다. name="판정" 을 주면 crosstab 의 열 이름표가 col_0 대신 '판정' 으로 찍힙니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    이상 판정: 22 줄
#    판정       0   1
#    label
#    0      177   3
#    1       21  19
#    일치율 0.891 / 맞춤 19 / 놓침 21 / 헛맞춤 3
# ---------------------------------------------------------------------


# =====================================================================
# [21-3] (3/8) 판정 결과로 설비 판단 문장 쓰기 - 이번엔 소리 거칠기로
# =====================================================================
#  쓰는 도구 : df[조건] · s.idxmax() · df.loc[이름표] · s.mean() · df.groupby("열")["열"].agg(["sum", "count"]) · 표["새 열"] = 계산 · 표.loc[줄, "열"] · judgement(...) · f"{값:.2f}"
#
#  교안 [5] 는 rms(소리 세기)로 판단 문장을 썼습니다. 같은 판정 결과로 zero_crossing_rate(소리 거칠기)를 근거로 써 봅니다.
#
#  주어진 것)  아래 두 줄 - 교안 [3] 과 같은 판정(contamination=0.18)을 sound["anomaly"] 에 만들어 둠
#  할 일)
#    1. 이상 판정 줄 중 zero_crossing_rate 가 가장 큰 줄의 machine_id 와 값, 그리고 '정상 판정 줄 평균' 의 몇 배인지(소수 둘째) 출력하세요.
#    2. 설비별 이상 판정 수(sum) · 녹음 수(count) · 비율(%, 소수 첫째) 표를 비율 큰 순(kind="stable")으로 출력하세요.
#    3. 비율이 가장 높은 설비를 골라, 그 설비의 이상 판정 줄의 zero_crossing_rate 평균이 정상 판정 평균의 몇 배인지 구하세요.
#    4. judgement 로 판단 문장을 만드세요. 근거 = "녹음 ○개 중 ○개(○%) 이상 판정, 소리 거칠기 평균이 정상 판정의 ○배"
#         판단 "이상 상태"  조치 "다음 정기 점검 때 이 설비부터 소리 원인 확인"
#    -> 아래 화면처럼 10줄
#
#  ★ 가장 거친 한 녹음의 설비와, 이상 비율이 가장 높은 설비는 같을까요? [21-1] 의 '진짜 이상이 가장 많은 설비' 와는요?
#
#  ── 힌트 ── 교안 21 파일 [5] 참고. 정상 판정 평균은 label 이 아니라 anomaly == 0 인 줄로 잡습니다(현장엔 정답이 없으니까). idxmax 는 값이 아니라 줄 이름표를 줍니다.
#
iso = IsolationForest(contamination=0.18, random_state=42).fit(sound[FEATURES])
sound["anomaly"] = np.where(iso.predict(sound[FEATURES]) == -1, 1, 0)
# 위 두 줄은 써 뒀습니다. 교안 [3] 과 같은 판정입니다.

# TODO: 여기에 코드를 쓰세요

flagged = sound[sound["anomaly"] == 1]
base = sound[sound["anomaly"] == 0]["zero_crossing_rate"].mean()  # 정상 판정 줄의 평균
rough = flagged.loc[flagged["zero_crossing_rate"].idxmax()]
print("가장 거친 이상 녹음:", rough["machine_id"], "/ zcr", rough["zero_crossing_rate"], "/ 정상 판정 평균의", round(rough["zero_crossing_rate"] / base, 2), "배")
per = sound.groupby("machine_id")["anomaly"].agg(["sum", "count"])
per["비율(%)"] = (per["sum"] / per["count"] * 100).round(1)
per = per.sort_values("비율(%)", ascending=False, kind="stable")
print(per.to_string())
worst = per.index[0]
times = flagged[flagged["machine_id"] == worst]["zero_crossing_rate"].mean() / base
evidence = f"녹음 {per.loc[worst, 'count']}개 중 {per.loc[worst, 'sum']}개({per.loc[worst, '비율(%)']}%) 이상 판정, 소리 거칠기 평균이 정상 판정의 {times:.2f}배"
print(judgement(worst, evidence, "이상 상태", "다음 정기 점검 때 이 설비부터 소리 원인 확인"))

# 해설: 가장 거친 한 녹음도 M03(정상 판정 평균의 2.42배), 이상 판정 비율이 가장 높은 설비도 M03(37개 중 9개, 24.3 %)입니다. 이번에는 대상이 뒤집히지 않았습니다.
#       그런데 [21-1] 에서 정답으로 센 '진짜 이상이 가장 많은 설비' 는 M06(9개)입니다. 모델은 M06 을 7개로 3위에 놓았습니다.
#       판단 문장의 근거는 '모델 판정' 에서 나온 숫자입니다. 정답이 아니라 판정이라는 것을 근거에 밝혀 두는 이유입니다.
#       정상 기준을 anomaly == 0 인 줄로 잡은 것은 교안 [5] 와 같습니다. 현장에는 label 이 없습니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    가장 거친 이상 녹음: M03 / zcr 0.2137 / 정상 판정 평균의 2.42 배
#                sum  count  비율(%)
#    machine_id
#    M03           9     37   24.3
#    M01           8     37   21.6
#    M06           7     36   19.4
#    M05           6     36   16.7
#    M04           6     37   16.2
#    M02           4     37   10.8
#    M03: 녹음 37개 중 9개(24.3%) 이상 판정, 소리 거칠기 평균이 정상 판정의 1.79배 -> 이상 상태. 다음 정기 점검 때 이 설비부터 소리 원인 확인
# ---------------------------------------------------------------------


# =====================================================================
# [21-4] (4/8) 엔진 표 확인하고, 중요도 낮은 센서 둘을 빼 보기
# =====================================================================
#  쓰는 도구 : df.shape · s.nunique() · s.map(Series) · a.equals(b) · (조건).astype(int) · train_test_split(..., stratify=y) · RandomForestClassifier(n_estimators=100, random_state=42) · confusion_matrix(정답, 예측).ravel() · recall_score · f1_score
#
#  교안 [8] 에서 중요도 맨 아래는 s3 · s4 였습니다. '중요도가 낮으면 빼도 된다' 는 말이 맞는지, 두 센서를 빼고 숲을 다시 재 봅니다.
#  그 전에 엔진 표가 교안 그대로인지 확인 단계부터 합니다.
#
#  주어진 것)  engines · SENSORS
#  할 일)
#    1. engines 의 크기와 엔진 수를 출력하세요.
#    2. 엔진마다 수명(마지막 cycle)을 구해 RUL 을 직접 계산하고(map), 표의 RUL 열과 똑같은지 equals 로 True/False 를 출력하세요.
#       failure_soon 이 (RUL <= 30) 을 1/0 으로 바꾼 것과 똑같은지도 출력하세요.
#    3. X = 센서, y = failure_soon. 학습용 70 % · 평가용 30 %(random_state=42, stratify=y)로 나누세요.
#    4. 센서 여섯 개로 한 번, s3 · s4 를 뺀 넷(s2 · s7 · s11 · s15)으로 한 번 숲(n_estimators=100, random_state=42)을 학습시키고,
#       두 경우의 맞춤 / 놓침 / 헛맞춤 · 재현율 · F1(소수 셋째)을 한 줄씩 출력하세요. 같은 나누기를 써야 공평합니다.
#    -> 아래 화면처럼 4줄
#
#  ★ 중요도가 가장 낮은 둘을 빼면 놓침과 헛맞춤은 그대로일까요, 늘까요, 줄까요?
#
#  ── 힌트 ── 교안 21 파일 [6] · [7] · [8] · [9] · [12] 참고. 수명표 = engines.groupby("unit_id")["cycle"].max(). 나눈 뒤 X_train[열 목록] 으로 열만 골라 쓰면 같은 줄로 비교됩니다.
#

# TODO: 여기에 코드를 쓰세요

print("크기:", engines.shape, "/ 엔진 수:", engines["unit_id"].nunique())
life = engines.groupby("unit_id")["cycle"].max()
my_rul = engines["unit_id"].map(life) - engines["cycle"]
print("직접 만든 RUL = RUL 열:", my_rul.equals(engines["RUL"]), "/ failure_soon = (RUL <= 30):", ((engines["RUL"] <= 30).astype(int)).equals(engines["failure_soon"]))
X_train, X_test, y_train, y_test = train_test_split(engines[SENSORS], engines["failure_soon"], test_size=0.3, random_state=42, stratify=engines["failure_soon"])
for name, cols in (("센서 여섯", SENSORS), ("s3 · s4 뺀 넷", ["s2", "s7", "s11", "s15"])):
    # 왼쪽부터 읽으면: 새 숲 만들기 -> .fit(학습용의 cols 열만) -> .predict(평가용의 cols 열) -> 0/1 예측
    pred = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train[cols], y_train).predict(X_test[cols])
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"{name}: 맞춤 {tp} / 놓침 {fn} / 헛맞춤 {fp} / 재현율 {recall_score(y_test, pred):.3f} / F1 {f1_score(y_test, pred):.3f}")

# 해설: 검산 두 개가 다 True 라 표는 교안 그대로입니다. 이 확인을 먼저 해야 아래 숫자를 교안과 비교할 수 있습니다.
#       센서 여섯 줄은 교안 [9] [실제 화면] 의 숫자(맞춤 241 · 놓침 38 · 헛맞춤 27 · F1 0.881)와 같습니다.
#       중요도가 가장 낮은 s3 · s4 를 빼니 놓침 38 -> 39, 헛맞춤 27 -> 32, F1 0.881 -> 0.871 로 조금 나빠졌습니다.
#       중요도가 낮다는 것은 '판단에 덜 쓰였다' 는 순위일 뿐 '없어도 된다' 는 뜻이 아닙니다. 빼고 싶으면 이렇게 빼고 다시 재 봐야 압니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    크기: (5419, 10) / 엔진 수: 30
#    직접 만든 RUL = RUL 열: True / failure_soon = (RUL <= 30): True
#    센서 여섯: 맞춤 241 / 놓침 38 / 헛맞춤 27 / 재현율 0.864 / F1 0.881
#    s3 · s4 뺀 넷: 맞춤 240 / 놓침 39 / 헛맞춤 32 / 재현율 0.860 / F1 0.871
# ---------------------------------------------------------------------


# =====================================================================
# [21-5] (5/8) 재현율 0.95 를 지키는 가장 높은 임계값 찾기
# =====================================================================
#  쓰는 도구 : model.predict_proba(X_test)[:, 1] · 배열.shape · (확률 > t).astype(int) · for t in [i / 100 for i in range(5, 100, 5)] · recall_score · precision_score · ((조건1) & (조건2)).sum() · rows.append({...}) · pd.DataFrame(rows) · 표.round(3)
#
#  24시간 라인의 정비팀장이 정책을 정했습니다. "곧 고장 엔진은 100대 중 95대 이상 잡아야 한다(재현율 0.95 이상)."
#  이 조건을 지키면서 헛맞춤을 가장 적게 내는 선, 즉 재현율 0.95 이상인 임계값 중 가장 높은 것을 0.05 간격으로 찾습니다.
#
#  주어진 것)  아래 두 줄 - 교안 [7]·[8] 과 같은 나누기와 숲(model)
#  할 일)
#    1. 평가용 줄마다 '1 일 확률' 만 꺼내 proba 에 담고, 그 모양(shape)을 출력하세요.
#    2. 임계값 0.05, 0.10, ..., 0.95 마다 재현율 · 정밀도 · 놓침 · 헛맞춤을 모아 표를 만드세요(반올림하지 말고 그대로. 출력은 하지 않아도 됩니다).
#    3. 그 표에서 재현율이 0.95 이상인 줄만 골라, 그중 임계값이 가장 높은 줄을 index 없이 출력하세요.
#    4. 비교용으로 임계값 0.5 줄도 index 없이 출력하세요. 3 · 4 는 찍을 때만 .round(3) 으로 소수 셋째 자리까지.
#    -> 아래 화면처럼 5줄
#
#  ★ 정책을 지키려면 선을 0.5 에서 어디까지 내려야 할까요? 그 대신 헛맞춤은 몇 배가 될까요?
#
#  ── 힌트 ── 교안 21 파일 [10] 참고. [:, 1] = 모든 줄(:)의 1번 열(02 파일의 a[:, 0] 과 같은 고르기). np.arange(0.05, 1, 0.05) 는 0.30000000000000004 같은 값이 섞여서 [i / 100 for i in ...] 로 만듭니다.
#            표에서 조건 고르기 -> 표[표["재현율"] >= 0.95], 가장 높은 것 -> .tail(1) (임계값이 작은 순으로 쌓였으니까).
#            고르기는 반올림하기 전 값으로 합니다. 먼저 반올림하면 기준에 조금 못 미친 선이 통과할 수 있습니다.
#
X_train, X_test, y_train, y_test = train_test_split(engines[SENSORS], engines["failure_soon"], test_size=0.3, random_state=42, stratify=engines["failure_soon"])
model = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)
# 위 두 줄은 써 뒀습니다. 교안 [7]·[8] 과 같은 나누기 · 같은 숲입니다.

# TODO: 여기에 코드를 쓰세요

proba = model.predict_proba(X_test)[:, 1]
print("proba 모양:", proba.shape)
rows = []
for t in [i / 100 for i in range(5, 100, 5)]:
    pred_t = (proba > t).astype(int)
    rows.append({
        "임계값": t,
        "재현율": recall_score(y_test, pred_t),       # 반올림하지 않은 값 그대로
        "정밀도": precision_score(y_test, pred_t),
        "놓침": int(((pred_t == 0) & (y_test == 1)).sum()),
        "헛맞춤": int(((pred_t == 1) & (y_test == 0)).sum()),
    })
table = pd.DataFrame(rows)
# 고르기(>= 0.95)는 반올림 전 값으로, 반올림(.round(3))은 찍을 때만
print(table[table["재현율"] >= 0.95].tail(1).round(3).to_string(index=False))
print(table[table["임계값"] == 0.5].round(3).to_string(index=False))

# 해설: 재현율 0.95 를 지키는 가장 높은 선은 0.2 입니다. 0.5 와 비교하면 놓침 38 -> 10 으로 줄고, 헛맞춤은 27 -> 76 으로 세 배 가까이 늡니다(정밀도 0.899 -> 0.78).
#       0.15 이하도 조건은 지키지만, 선이 낮을수록 1 이라고 하는 줄이 늘어 헛맞춤이 더 늘 수밖에 없습니다. 그래서 '지키는 것 중 가장 높은 선' 을 고릅니다.
#       선은 모델이 아니라 정책(재현율 0.95)이 정했습니다. 교안 [10] 의 '공장 사정이 정한다' 를 숫자로 해 본 것입니다.
#       함정: 0.25 · 0.3 의 재현율은 265 / 279 = 0.9498 로 0.95 에 조금 못 미칩니다. 먼저 round(…, 3) 하면 0.95 가 돼 통과해 버립니다.
#       반올림을 먼저 하면 경계에 걸린 값이 기준을 넘은 것처럼 보입니다. 고르기는 원래 값으로, 반올림은 보여 줄 때만 합니다.
#       proba 는 (1626,) 1차원입니다. [:, 1] 로 두 열짜리 확률표에서 한 열만 꺼냈기 때문입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    proba 모양: (1626,)
#     임계값   재현율  정밀도  놓침  헛맞춤
#     0.2 0.964 0.78  10   76
#     임계값   재현율   정밀도  놓침  헛맞춤
#     0.5 0.864 0.899  38   27
# ---------------------------------------------------------------------


# =====================================================================
# [21-6] (6/8) 센서 셋으로 RUL 맞히고, 과대예측 · 등급 · 여유까지
# =====================================================================
#  쓰는 도구 : train_test_split(X, y, test_size=0.3, random_state=42) · LinearRegression() · mean_absolute_error · np.sqrt(mean_squared_error(...)) · r2_score · np.full(개수, 값) · s.to_numpy() · 배열[조건] · np.clip(값, 0, None) · pd.cut(값, bins=BINS, labels=GRADES) · .value_counts().reindex(GRADES) · np.quantile(값, 0.9)
#
#  센서를 다 쓸 수 없는 현장이라고 해 봅니다. s2 · s7 · s11 세 개로만 RUL 을 맞히고, 교안 [14]~[17] 의 채점을 한 번에 해 봅니다.
#
#  주어진 것)  engines · BINS · GRADES
#  할 일)
#    1. X = s2 · s7 · s11, y = RUL. 학습용 70 % · 평가용 30 %(random_state=42, stratify 없음)로 나누고 선형회귀로 학습 · 예측하세요.
#    2. MAE · RMSE(소수 둘째) · r2(소수 셋째), 그리고 학습용 평균만 찍는 기준선의 MAE 를 한 줄로 출력하세요.
#    3. err = 예측 - 실제. 실제 RUL 30 이하 줄 중 과대예측 개수 · 비율(% 소수 첫째), 그중 예측이 30 을 넘은 줄 수를 출력하세요.
#    4. 예측을 0 아래로 자른 뒤 등급을 매겨 등급별 줄 수를 즉시 · 계획 · 정상 순서의 사전으로 출력하세요.
#    5. |오차| 가 MAE 안에 드는 줄의 비율(% 소수 첫째)과, 열에 아홉을 덮는 여유(소수 첫째)를 출력하세요.
#    -> 아래 화면처럼 4줄
#
#  ★ 센서 여섯(교안 MAE 12.87)에서 셋으로 줄이면 MAE 는 얼마나 나빠질까요? 'MAE 만큼 여유' 안에 드는 줄은 교안처럼 60 % 쯤일까요?
#
#  ── 힌트 ── 교안 21 파일 [13] · [14] · [15] · [16] · [17] 참고. 평가용 정답은 y_test.to_numpy() 로 배열로 바꿔 두면 err[조건] 처럼 자리끼리 고르기 쉽습니다.
#

# TODO: 여기에 코드를 쓰세요

THREE = ["s2", "s7", "s11"]
Xr_train, Xr_test, yr_train, yr_test = train_test_split(engines[THREE], engines["RUL"], test_size=0.3, random_state=42)
rul_pred = LinearRegression().fit(Xr_train, yr_train).predict(Xr_test)
mae = mean_absolute_error(yr_test, rul_pred)
base_mae = mean_absolute_error(yr_test, np.full(len(yr_test), yr_train.mean()))
print("MAE", round(mae, 2), "/ RMSE", round(np.sqrt(mean_squared_error(yr_test, rul_pred)), 2), "/ r2", round(r2_score(yr_test, rul_pred), 3), "/ 평균만 찍으면 MAE", round(base_mae, 2))
actual = yr_test.to_numpy()
err = rul_pred - actual
near_end = actual <= 30
print("실제 30 이하", int(near_end.sum()), "줄 중 과대예측", int((err[near_end] > 0).sum()), "줄,", round((err[near_end] > 0).mean() * 100, 1),
      "% / 예측이 30 을 넘은 줄", int((near_end & (rul_pred > 30)).sum()))
grade = pd.cut(np.clip(rul_pred, 0, None), bins=BINS, labels=GRADES)
print("등급:", pd.Series(grade).value_counts().reindex(GRADES).to_dict())
print("|오차| 가 MAE 안:", round((np.abs(err) <= mae).mean() * 100, 1), "% / 열에 아홉을 덮는 여유:", round(np.quantile(np.abs(err), 0.9), 1))

# 해설: 센서 셋만 써도 MAE 13.54 · r2 0.902 로 교안의 여섯(12.87 · 0.909)과 크게 다르지 않습니다. 평균만 찍는 47.18 보다 훨씬 낫습니다.
#       끝 무렵(실제 30 이하) 287줄 중 과대예측이 58.9 %, 그중 38줄은 예측이 30 을 넘어 즉시정비에서 빠집니다. 교안(56.8 % · 36줄)과 같은 쪽으로 기웁니다.
#       |오차| 가 MAE 안에 드는 줄은 59.2 % 이고, 열에 아홉을 덮으려면 28.7 이 필요합니다. 센서를 바꿔도 'MAE 여유는 보장이 아니다' 는 그대로입니다.
#       등급은 np.clip 으로 음수를 0 으로 자른 뒤 매깁니다. value_counts 는 많은 순으로 세우니 reindex(GRADES) 로 순서를 고정했습니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    MAE 13.54 / RMSE 17.39 / r2 0.902 / 평균만 찍으면 MAE 47.18
#    실제 30 이하 287 줄 중 과대예측 169 줄, 58.9 % / 예측이 30 을 넘은 줄 38
#    등급: {'즉시정비': 269, '계획정비': 256, '정상운영': 1101}
#    |오차| 가 MAE 안: 59.2 % / 열에 아홉을 덮는 여유: 28.7
# ---------------------------------------------------------------------


# =====================================================================
# [21-7] (7/8) 종합 - 엔진 10대씩 빼고 맞혀서 스냅샷 정비 리포트 만들기
# =====================================================================
#  쓰는 도구 : for 묶음 in 목록 · s.isin(목록) · ~조건 · pd.Series(0.0, index=...) · 시리즈[조건] = 값 · mean_absolute_error · np.clip · pd.cut · sort_values(kind="stable") · .iloc[0] · set(a) & set(b) · set(a) - set(b) · 표.to_csv(경로, index=False, encoding="utf-8-sig")
#
#  교안 [19] 에서 본 것처럼 스냅샷 30줄은 학습 표 안에 있는 줄입니다. 교안은 엔진 6대씩 5묶음으로 뺐습니다.
#  이번에는 10대씩 3묶음(1~10 · 11~20 · 21~30)으로 빼고 선형회귀(센서 여섯)로 다시 맞혀, 정비 리포트를 만들고 정답으로 채점합니다.
#
#  주어진 것)  engines · snap · SENSORS · BINS · GRADES · judgement · GROUPS (아래 코드)
#  할 일)
#    1. 묶음마다 '그 10대를 뺀 20대로 학습 -> 그 10대의 엔진 표 줄 전부와 스냅샷 줄 예측' 을 하세요(3바퀴).
#       엔진 표 5419줄 전체의 MAE 를 소수 둘째 자리까지 출력하세요(이 값이 리포트의 여유가 됩니다).
#    2. 리포트 표: unit_id · 예측RUL(0 아래 자르고 소수 첫째) · 등급 · 실제RUL. 등급별 엔진 수를 즉시 · 계획 · 정상 순서 사전으로 출력하세요.
#    3. 즉시정비 엔진을 예측RUL 작은 순(kind="stable")으로 index 없이 출력하세요.
#    4. 추가 관찰 = 계획정비이고 예측RUL - MAE 가 30 이하인 엔진. 번호 목록을 출력하세요.
#    5. 1순위(즉시정비 맨 위) 엔진의 판단 문장. 근거 = "예측 RUL ○ 사이클(MAE ○ 만큼 앞뒤로 두면 ○ ~ ○)", 아래 끝은 0 보다 작으면 0.
#         대상 "엔진 번호"  판단 "즉시정비"  조치 "다음 운전 전에 점검하고 교체 부품 준비"
#    6. 정답 대조 - 실제 RUL 30 이하인 엔진 중 즉시정비로 잡은 것 / 추가 관찰로 잡은 것 / 놓친 것을 한 줄로 출력하세요.
#    7. 리포트를 "../outputs/실습/21_스냅샷_정비리포트.csv" 로 저장하고(index=False, utf-8-sig) 파일이 있는지 출력하세요.
#    -> 아래 화면처럼 14줄
#
#  ★ 20대로만 배우면 교안([15] (나) 12.98)보다 MAE 가 커질까요? 교안 [20] 에서 놓친 엔진 28 은 이번에도 놓칠까요?
#
#  ── 힌트 ── 교안 21 파일 [15] (나) · [17] · [19] · [20] 참고. ~is_test 는 '이번 10대가 아닌 줄'. fair[pick] = ... 는 '이번 10대 칸에만' 써 넣기.
#            snap 의 unit_id · RUL 은 1.0 처럼 소수라 리포트에 넣기 전에 둘 다 astype(int) 로 정수로 바꿉니다(교안 [18]).
#
GROUPS = [list(range(1, 11)), list(range(11, 21)), list(range(21, 31))]  # 엔진 10대씩 세 묶음
os.makedirs("../outputs/실습", exist_ok=True)  # 저장 폴더 (이미 있어도 OK)

# TODO: 여기에 코드를 쓰세요

all_pred = pd.Series(0.0, index=engines.index)  # 엔진 표 줄의 예측. 세 바퀴 동안 덮어쓸 빈 답안지
snap_pred = pd.Series(0.0, index=snap.index)  # 스냅샷 줄의 예측
for units in GROUPS:
    is_test = engines["unit_id"].isin(units)
    pick = snap["unit_id"].isin(units)
    # 왼쪽부터 읽으면: ~is_test = 이 10대가 아닌 줄 -> 그 줄의 센서 · RUL 로 학습 -> 아래 두 줄에서 이 10대의 줄만 예측
    reg = LinearRegression().fit(engines.loc[~is_test, SENSORS], engines.loc[~is_test, "RUL"])  # 이 10대는 빼고 학습
    all_pred[is_test] = reg.predict(engines.loc[is_test, SENSORS])
    snap_pred[pick] = reg.predict(snap.loc[pick, SENSORS])
fair_mae = mean_absolute_error(engines["RUL"], all_pred)
print("10대씩 빼고 잰 MAE:", round(fair_mae, 2))
report = pd.DataFrame({
    "unit_id": snap["unit_id"].astype(int),
    "예측RUL": snap_pred.clip(lower=0).round(1),
    "실제RUL": snap["RUL"].astype(int),
})
report["등급"] = pd.cut(report["예측RUL"], bins=BINS, labels=GRADES)
report = report[["unit_id", "예측RUL", "등급", "실제RUL"]]
print("등급별 엔진 수:", report["등급"].value_counts().reindex(GRADES).to_dict())
urgent = report[report["등급"] == "즉시정비"].sort_values("예측RUL", kind="stable")
print(urgent.to_string(index=False))
watch = report[(report["등급"] == "계획정비") & (report["예측RUL"] - fair_mae <= 30)]
print("추가 관찰:", watch["unit_id"].tolist())
first = urgent.iloc[0]
evidence = f"예측 RUL {first['예측RUL']} 사이클(MAE {fair_mae:.1f} 만큼 앞뒤로 두면 {max(first['예측RUL'] - fair_mae, 0):.1f} ~ {first['예측RUL'] + fair_mae:.1f})"
print(judgement(f"엔진 {first['unit_id']}", evidence, "즉시정비", "다음 운전 전에 점검하고 교체 부품 준비"))
truly = set(report.loc[report["실제RUL"] <= 30, "unit_id"])
# 왼쪽부터 읽으면: truly & 묶음 = 둘 다에 있는 엔진(겹침), truly - 묶음 = truly 에서 그 엔진을 뺀 것 -> sorted 로 번호 순 목록
print("정답 대조 - 즉시정비로 잡음", sorted(truly & set(urgent["unit_id"])), "/ 관찰로 잡음", sorted(truly & set(watch["unit_id"])),
      "/ 놓침", sorted(truly - set(urgent["unit_id"]) - set(watch["unit_id"])))
path = "../outputs/실습/21_스냅샷_정비리포트.csv"
report.to_csv(path, index=False, encoding="utf-8-sig")
print("저장됨:", os.path.exists(path))

# 해설: 10대씩 빼도 MAE 12.97 로 교안의 6대씩(12.98)과 거의 같습니다. 숫자 7개짜리 선형회귀는 20대로 배워도 비슷하게 맞힙니다.
#       등급 7 · 13 · 10, 즉시정비 7대와 추가 관찰 4대(8 · 18 · 26 · 27)도 교안 [20] 과 같은 엔진입니다. 묶는 방법을 바꿔도 결론이 흔들리지 않습니다.
#       엔진 17 은 실제 36 인데 즉시정비로 잡혔습니다. 짧게 본 과소예측이라 일찍 정비하는 비용 쪽 실수입니다.
#       엔진 28 은 이번에도 놓쳤습니다. 같은 센서를 보는 같은 모델이라 묶음을 바꿔도 같은 곳에서 속습니다(교안 [20]).
#       리포트 표에 실제RUL 을 같이 저장했지만 등급과 추가 관찰은 정답 없이 정했습니다. 정답은 채점(6번)에만 썼습니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    10대씩 빼고 잰 MAE: 12.97
#    등급별 엔진 수: {'즉시정비': 7, '계획정비': 13, '정상운영': 10}
#     unit_id  예측RUL   등급  실제RUL
#          10    5.6 즉시정비      8
#          20   12.8 즉시정비      8
#          30   13.7 즉시정비      8
#          19   18.8 즉시정비     12
#          17   22.1 즉시정비     36
#           9   27.8 즉시정비     18
#          29   27.9 즉시정비     15
#    추가 관찰: [8, 18, 26, 27]
#    엔진 10: 예측 RUL 5.6 사이클(MAE 13.0 만큼 앞뒤로 두면 0.0 ~ 18.6) -> 즉시정비. 다음 운전 전에 점검하고 교체 부품 준비
#    정답 대조 - 즉시정비로 잡음 [9, 10, 19, 20, 29, 30] / 관찰로 잡음 [8] / 놓침 [28]
#    저장됨: True
# ---------------------------------------------------------------------


# =====================================================================
# [21-8] (8/8) 다른 데이터 - 공작기계 표에서도 '이상 = 고장' 일까
# =====================================================================
#  쓰는 도구 : df.groupby("열")[열목록].mean() · 표.loc[1] / 표.loc[0] · IsolationForest(contamination=비율, random_state=42) · np.where · pd.crosstab · (a == b).mean() · ((조건1) & (조건2)).sum()
#
#  교안의 소리 표에서는 IsolationForest 가 진짜 이상을 꽤 잘 잡았습니다(일치 0.918). 다른 표에서도 그럴까요?
#  공작기계 공정 기록(ai, 800줄)에는 고장여부(0/1) 정답이 있습니다. 고장이 6 % 라 contamination 은 0.06 으로 둡니다.
#
#  주어진 것)  ai · F (특징 다섯 열 이름, 아래 코드)
#  할 일)
#    1. 고장여부 줄 수(사전)와 1 의 비율(% 소수 첫째)을 출력하세요.
#    2. 고장(1) 평균 / 정상(0) 평균 을 F 의 열마다 소수 둘째 자리까지 사전으로 출력하세요.
#    3. F 다섯 열로 IsolationForest(contamination=0.06, random_state=42) 판정을 만들고(-1 -> 1), crosstab(고장여부, 판정)을 출력하세요.
#       판정은 ai["anomaly"] 열에 넣고 crosstab(ai["고장여부"], ai["anomaly"]) 로 찍으세요. 그래야 열 이름표가 화면처럼 'anomaly' 로 찍힙니다.
#    4. 일치율과 '전부 정상(0)' 일치율(소수 셋째), 맞춤 / 놓침 / 헛맞춤을 한 줄로 출력하세요.
#    -> 아래 화면처럼 7줄
#
#  ★ 일치율이 '전부 정상' 보다 높을까요? 고장 48줄 중 몇 줄이나 이상으로 잡을까요?
#
#  ── 힌트 ── 교안 21 파일 [2] · [3] · [4] · [9] 참고. '전부 정상' 의 일치율은 정답이 0 인 줄의 비율과 같습니다.
#
F = ["공기온도_K", "공정온도_K", "회전속도_rpm", "토크_Nm", "공구마모_min"]  # 공작기계 특징 다섯. 고장여부 · UID · 제품타입은 빼기

# TODO: 여기에 코드를 쓰세요

print("고장여부:", ai["고장여부"].value_counts().to_dict(), "/ 1 의 비율", round(ai["고장여부"].mean() * 100, 1), "%")
m = ai.groupby("고장여부")[F].mean()
print("고장 / 정상 (배):", (m.loc[1] / m.loc[0]).round(2).to_dict())
# 왼쪽부터 읽으면: IsolationForest 만들기 -> .fit(ai[F]) 학습 -> .predict(ai[F]) 로 1/-1 -> == -1 이면 1, 아니면 0
flag = np.where(IsolationForest(contamination=0.06, random_state=42).fit(ai[F]).predict(ai[F]) == -1, 1, 0)
ai["anomaly"] = flag
print(pd.crosstab(ai["고장여부"], ai["anomaly"]).to_string())
hit = int(((ai["anomaly"] == 1) & (ai["고장여부"] == 1)).sum())
miss = int(((ai["anomaly"] == 0) & (ai["고장여부"] == 1)).sum())
false = int(((ai["anomaly"] == 1) & (ai["고장여부"] == 0)).sum())
print("일치율", round((ai["anomaly"] == ai["고장여부"]).mean(), 3), "/ '전부 정상'", round((ai["고장여부"] == 0).mean(), 3), "/ 맞춤", hit, "/ 놓침", miss, "/ 헛맞춤", false)

# 해설: 일치율 0.885 는 높아 보이지만 '전부 정상' 0.94 보다 낮습니다. 고장 48줄 중 2줄만 이상으로 잡았습니다.
#       배수를 보면 공구마모(1.53배) · 토크(1.1배)만 벌어지고 온도 둘과 회전속도는 1.0 근처입니다. 고장 줄이 특징 다섯 개로 보면 드물지 않습니다.
#       IsolationForest 는 '드문 줄' 을 찾지 '고장' 을 찾지 않습니다. 소리 표에서는 이상 녹음이 세 특징 모두 크게 튀어서 드문 줄 = 이상이었을 뿐입니다.
#       그래서 판단 문장에 '이상 판정 = 고장' 이라고 쓰기 전에, 정답이 조금이라도 있으면 [21-2] 처럼 맞춰 봅니다. 정답이 넉넉하면 지도학습(숲)이 맞는 도구입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    고장여부: {0: 752, 1: 48} / 1 의 비율 6.0 %
#    고장 / 정상 (배): {'공기온도_K': 1.0, '공정온도_K': 1.0, '회전속도_rpm': 0.99, '토크_Nm': 1.1, '공구마모_min': 1.53}
#    anomaly    0   1
#    고장여부
#    0        706  46
#    1         46   2
#    일치율 0.885 / '전부 정상' 0.94 / 맞춤 2 / 놓침 46 / 헛맞춤 46
# ---------------------------------------------------------------------
