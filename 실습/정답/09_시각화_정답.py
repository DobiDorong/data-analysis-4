# =====================================================================
#  09 단원 정답 - 시각화: 그래프 읽고 그리기 (7문제)
# =====================================================================
#  정답 파일입니다. 먼저 문제 파일을 직접 풀고 비교하세요.
#  저장소 폴더에서  python 실습\정답\09_시각화_정답.py  로 돌립니다.
#  (맥은 python3 실습/정답/09_시각화_정답.py)
#  문제마다 # 해설: 에 왜 이 그래프인지, 자주 하는 실수를 적었습니다.
#  그림은 ../outputs/실습/09/ 에 「정답_...png」 로 저장됩니다. 내 그림과 나란히 열어 비교하세요.
#  (이 파일은 plt.show() 를 쓰지 않습니다. 저장한 뒤 plt.close() 로 그림을 치웁니다.)
# =====================================================================

import os

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 두 줄은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 파일은 "17_열처리.csv" 처럼 이름만으로 읽습니다.

OUT = "../outputs/실습/09"  # 그림을 저장할 폴더(data 의 한 칸 위 outputs/실습/09)
os.makedirs(OUT, exist_ok=True)  # 이미 있어도 오류 없이 넘어갑니다

# 한글 글꼴 설정 - 교안 09 와 같은 방식입니다. 후보 중 이 컴퓨터에 있는 첫 번째를 씁니다.
for font_name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
    if font_name in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams["font.family"] = font_name
        break
plt.rcParams["axes.unicode_minus"] = False  # 음수의 빼기 기호가 깨지는 것 방지

df = pd.read_csv("17_열처리.csv", encoding="utf-8-sig")  # 44행 6열 · 배치별 측정 기록
proc = pd.read_csv("17_열처리_공정.csv", encoding="utf-8-sig")  # 120행 8열 · 빈 칸 있음


# =====================================================================
# [09-1] (1/7) 로트B 온도 선 그래프
# =====================================================================
lot_b = df[df["배치"] == "로트B"]
plt.figure(figsize=(10, 4))
plt.plot(lot_b["측정시각"], lot_b["온도"], marker="o")
plt.title("로트B 측정시각별 온도 변화")
plt.xlabel("측정시각")
plt.ylabel("온도(℃)")
plt.savefig(os.path.join(OUT, "정답_09-1_로트B_온도.png"))
plt.close()

print("점 개수:", len(lot_b))
print("앞 3개 온도:", lot_b["온도"].head(3).tolist())
print(
    "최저 온도:",
    lot_b["온도"].min(),
    "/ 시각:",
    lot_b.loc[lot_b["온도"].idxmin(), "측정시각"],
)
# 해설: 시각처럼 이어지는 값의 변화는 선 그래프입니다. 순서는 figure(맨 앞) > plot > 제목·축 이름 > savefig > close 입니다.
#   자주 하는 실수 ① savefig 를 close 뒤에 쓰면 오류 없이 백지 png 가 저장됩니다.
#   ② 제목·가로축·세로축 중 하나를 빼먹습니다. 셋은 한 세트입니다.
#   로트A 와 달리 로트B 는 푹 꺼지는 자리가 없고 857.6~862.9 안에서 움직이며 10:40 에 한 번 솟습니다.


# =====================================================================
# [09-2] (2/7) 배치별 최고 온도 막대
# =====================================================================
max_temp = df.groupby("배치")["온도"].max().sort_values(ascending=False)
print("최고 온도(큰 것부터):", max_temp.to_dict())

plt.figure(figsize=(6, 4))
plt.bar(max_temp.index, max_temp.values, color=["red", "blue", "blue"])
for name, value in max_temp.items():
    plt.text(name, value, round(value, 1), ha="center", va="bottom")
plt.title("배치별 최고 온도")
plt.ylabel("온도(℃)")
plt.savefig(os.path.join(OUT, "정답_09-2_배치별_최고온도.png"))
plt.close()

print("막대 개수:", len(max_temp))
print("빨간 막대:", max_temp.index[0], max_temp.max())
# 해설: 로트끼리 비교는 항목이 떨어져 있으니 막대입니다. sort_values 로 큰 것부터 세우면 첫 막대가 가장 눈에 띕니다.
#   색 목록은 '정렬한 뒤의' 막대 순서와 맞춰야 합니다. 정렬 전 순서(로트A 먼저)로 색을 주면 엉뚱한 막대가 빨개집니다.
#   세로축은 0 부터 그립니다. 세 값이 861.9 · 862.9 · 865.6 으로 0.5% 안쪽이라 막대 높이는 거의 같아 보이고,
#   그래서 막대 위의 숫자(plt.text)가 차이를 알려 줍니다. ylim 으로 자르면 차이가 부풀려집니다.


# =====================================================================
# [09-3] (3/7) 빈 칸이 있는 열의 분포
# =====================================================================
col = proc["소입로온도2존"]
print("빈 칸:", int(col.isna().sum()))
valid = col.dropna()
print("남은 값:", len(valid))

plt.figure(figsize=(8, 4))
counts, edges, _ = plt.hist(valid, bins=10)
plt.title("소입로온도2존 분포 (빈 칸 제외)")
plt.xlabel("온도(℃)")
plt.ylabel("개수")
plt.savefig(os.path.join(OUT, "정답_09-3_2존_분포.png"))
plt.close()

print("구간별 개수:", [int(c) for c in counts])
print("개수 합계:", int(sum(counts)), "<- 남은 값과 같아야 합니다")
print("가장 높은 막대:", int(max(counts)), "줄")
print("가로축 범위:", round(float(edges[0]), 1), "~", round(float(edges[-1]), 1))
# 해설: 숫자 열 하나가 어디에 몰렸는지는 히스토그램입니다. 막대 그래프와 달리 목록을 하나만 줍니다.
#   빈 칸(NaN)이 섞인 열을 그대로 hist 에 넣으면 오류 없이 빈 칸만 빼고 셉니다. 그래서 더 위험합니다.
#   몇 개가 빠졌는지 모르고 지나가기 쉬우니, dropna() 뒤 남은 개수(112, 버린 건 8)와 구간 개수 합계를 직접 맞춰 봅니다(07 파일).
#   개수 합계가 120 이 아니라 112 인 것이 정상입니다. 빈 칸 8개를 버렸기 때문입니다.
#   가로축이 859.2~861.3 으로 아주 좁습니다. 이 열은 거의 한 값 근처에서 움직입니다.


# =====================================================================
# [09-4] (4/7) 질문에 맞는 그래프 고르기 (세 장)
# =====================================================================
# (가) 주간과 야간 중 어느 쪽에서 '이상' 판정이 더 많이 나왔나 -> 항목 비교 = 막대
# 내 선택: 막대
abn_by_line = proc[proc["result"] == "이상"]["라인"].value_counts()
print("(가) 이상 판정 라인별:", abn_by_line.to_dict())
plt.figure(figsize=(6, 4))
plt.bar(abn_by_line.index, abn_by_line.values)
plt.title("라인별 이상 판정 건수")
plt.ylabel("건수")
plt.savefig(os.path.join(OUT, "정답_09-4가_라인별_이상건수.png"))
plt.close()

# (나) 세정기 온도가 회차가 지나며 어떻게 변해 왔나 -> 시간 변화 = 선
# 내 선택: 선
print(
    "(나) 그린 점:",
    len(proc["세정기"].dropna()),
    "개 / 범위:",
    proc["세정기"].min(),
    "~",
    proc["세정기"].max(),
)
plt.figure(figsize=(10, 4))
plt.plot(proc["측정시각"], proc["세정기"])
plt.title("회차별 세정기 온도")
plt.xlabel("측정시각(회차)")
plt.ylabel("세정기 온도(℃)")
plt.savefig(os.path.join(OUT, "정답_09-4나_세정기_추이.png"))
plt.close()

# (다) 소입로온도1존이 높은 줄은 OP값이 같이 오르나 내리나 -> 두 값의 관계 = 산점도
# 내 선택: 산점도
print(
    "(다) 상관:",
    round(proc["소입로온도1존"].corr(proc["OP값"]), 3),
)
plt.figure(figsize=(6, 4))
plt.scatter(proc["소입로온도1존"], proc["OP값"], alpha=0.5)
plt.title("소입로온도1존과 OP값의 관계")
plt.xlabel("온도(℃)")
plt.ylabel("OP값(%)")
plt.savefig(os.path.join(OUT, "정답_09-4다_온도와OP값.png"))
plt.close()
# 해설: 데이터 모양이 아니라 '무엇을 알고 싶은가' 가 그래프를 정합니다.
#   비교 > 막대, 시간에 따른 변화 > 선, 두 값의 관계 > 산점도 (한 열의 분포는 히스토그램).
#   (나)에서 세정기의 빈 칸 5개는 선이 끊긴 채로 그려집니다. 오류는 나지 않습니다.
#   (다)를 plot 으로 그리면 점이 표 순서대로 이어져 선이 그물처럼 엉킵니다. 산점도는 점만 찍습니다.
#   (다)의 OP값에도 빈 칸 6개가 있지만 scatter 는 그 줄의 점만 건너뜁니다. corr 도 빈 칸 짝은 빼고 계산합니다.


# =====================================================================
# [09-5] (5/7) 배치별 색과 기준선을 얹은 산점도
# =====================================================================
lots = [("로트A", "blue"), ("로트B", "green"), ("로트C", "red")]

plt.figure(figsize=(8, 5))
for name, color in lots:
    sub = df[df["배치"] == name]
    print(name, len(sub))
    plt.scatter(sub["온도"], sub["OP값"], color=color, label=name, alpha=0.6)
plt.axvline(x=856, color="red", linestyle="--")
plt.title("온도와 OP값 - 배치별 색, 온도 856 기준선")
plt.xlabel("온도(℃)")
plt.ylabel("OP값(%)")
plt.legend()
plt.savefig(os.path.join(OUT, "정답_09-5_배치별_산점도.png"))
plt.close()

left = df[df["온도"] < 856]
print("856 미만 줄 수:", len(left))
print(left[["측정시각", "배치", "온도", "OP값"]].to_string(index=False))
# 해설: 배치마다 색을 달리 주려면 반복문 안에서 scatter 를 배치마다 한 번씩 부르고 label 을 붙입니다. 그래야 범례가 나옵니다.
#   figure·legend·axvline 은 반복문 '밖' 입니다. figure 를 안에 넣으면 도화지가 세 장이 되어 savefig 에는 마지막 배치 점만 남습니다.
#   세로 기준선은 axvline(x=값) 입니다(가로는 axhline). 856 은 연습용 숫자이고, 실제 기준은 규격서에서 가져옵니다.
#   코드로 센 2줄이 그림에서 기준선 왼쪽에 보이는 점 2개와 같아야 합니다. 둘 다 로트A 의 '승온' 줄입니다.


# =====================================================================
# [09-6] (6/7) groupby 결과를 막대로, 두 칸 나란히
# =====================================================================
abn_count = proc[proc["result"] == "이상"]["라인"].value_counts()
line_total = proc["라인"].value_counts()
rate = (abn_count / line_total * 100).round(1)
avg_op = proc.groupby("라인")["OP값"].mean().round(2)
print("라인별 이상 판정 비율(%):", rate.to_dict())
print("라인별 평균 OP값:", avg_op.to_dict())

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.bar(rate.index, rate.values)
plt.title("라인별 이상 판정 비율")
plt.ylabel("비율(%)")
plt.subplot(1, 2, 2)
plt.bar(avg_op.index, avg_op.values)
plt.title("라인별 평균 OP값")
plt.ylabel("OP값(%)")
plt.suptitle("주간 vs 야간")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "정답_09-6_라인비교.png"))
plt.close()
# 해설: groupby·value_counts 로 만든 결과(Series)는 .index 와 .values 를 bar 의 두 자리에 넣으면 됩니다.
#   건수끼리 비교하려면 두 라인의 전체 줄 수가 같은지부터 봅니다. 여기서는 60 대 60 이지만, 다르면 비율(건수 / 전체 x 100)로 봐야 공정합니다.
#   칸 번호는 1 부터이고, title·ylabel 은 subplot 으로 칸을 고른 뒤, 다음 subplot 을 부르기 전에 써야 그 칸의 것이 됩니다.
#   savefig 는 tight_layout 뒤, close 앞입니다.


# =====================================================================
# [09-7] (7/7) 2x2 네 칸 리포트와 결론
# =====================================================================
na_before = int(proc.isna().sum().sum())
proc_filled = proc.fillna(proc.mean(numeric_only=True))
print("① 빈 칸:", na_before, "->", int(proc_filled.isna().sum().sum()))

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)  # 1번 칸 - 분포
plt.hist(proc_filled["소입로온도2존"], bins=11)
plt.title("소입로온도2존 분포")
plt.xlabel("온도(℃)")
plt.ylabel("개수")

plt.subplot(2, 2, 2)  # 2번 칸 - 추이
plt.plot(proc_filled["측정시각"], proc_filled["세정기"])
plt.title("회차별 세정기 온도")
plt.xlabel("측정시각(회차)")
plt.ylabel("온도(℃)")

plt.subplot(2, 2, 3)  # 3번 칸 - 관계
plt.scatter(proc_filled["소입로온도1존"], proc_filled["소입로온도2존"], alpha=0.5)
plt.title("1존과 2존 온도의 관계")
plt.xlabel("1존 온도(℃)")
plt.ylabel("2존 온도(℃)")

plt.subplot(2, 2, 4)  # 4번 칸 - 판정
result_count = proc_filled["result"].value_counts()
plt.bar(result_count.index, result_count.values, color=["blue", "red"])
plt.title("판정 결과")
plt.ylabel("줄 수")

plt.suptitle("열처리 공정 요약")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "정답_09-7_리포트.png"))
plt.close()

counts11, _, _ = plt.hist(proc_filled["소입로온도2존"], bins=11)
plt.close()
print("② 1번 칸 구간별 개수:", [int(c) for c in counts11])
print(
    "   2번 칸 세정기 평균 - 앞 10줄:",
    round(proc_filled["세정기"].head(10).mean(), 1),
    "/ 뒤 10줄:",
    round(proc_filled["세정기"].tail(10).mean(), 1),
)
print(
    "   3번 칸 상관:",
    round(proc_filled["소입로온도1존"].corr(proc_filled["소입로온도2존"]), 3),
)
print("   4번 칸 판정별:", result_count.to_dict())
# 결론(예시): 1) 세정기 온도는 회차가 지날수록 올라갑니다(앞 10줄 평균 62.3 -> 뒤 10줄 평균 66.8).
#   2) 1존과 2존 온도의 상관은 -0.007 로 0 에 가까워, 서로 따로 움직입니다.
#   3) 판정은 정상 109 · 이상 11 입니다. 다음에 할 일: 이상 11건이 어느 온도 구간에 몰렸는지 조건 필터로 꺼내 봅니다.
# 해설: 네 칸 = 분포(hist) · 추이(plot) · 관계(scatter) · 범주(bar) 한 칸씩입니다. 질문마다 그래프가 달라집니다.
#   빈 칸은 그리기 전에 처리합니다. proc.mean(numeric_only=True) 는 글자 열(라인·result)을 빼고 숫자 열만의 평균을 줍니다.
#   채웠으면 빈 칸이 0 개가 됐는지 print 로 확인합니다. 그림만 붙이고 끝내지 말고 결론 문장을 숫자와 함께 씁니다.
#   칸이 4개라 figsize 를 (12, 8) 로 키웠습니다. 안 키우면 글자가 겹칩니다.
