# =====================================================================
#  10 시각화 리포트 -- 실습 문제 8개 (정답)
# =====================================================================
#  10_시각화_리포트.py 교안을 한 번 읽은 뒤, 혼자 손으로 풀어 보는 문제집입니다.
#  함수 이름을 못 외워도 됩니다. 문제마다 「쓰는 도구」에 쓰는 모양을 적어 뒀습니다.
#
#  쓰는 법)
#   1. 먼저 문제 파일(실습/문제/10_시각화_리포트_문제.py)을 직접 풀고 나서 여기와 비교하세요.
#   2. 저장소 폴더(data-analysis-4)에서 돌립니다.
#        맥      python3 실습/정답/10_시각화_리포트_정답.py
#        윈도우  python 실습\정답\10_시각화_리포트_정답.py
#   3. 화면이 「이렇게 나오면 맞습니다」 칸과 같으면 같은 답입니다.
#      코드 모양이 달라도 화면이 같으면 맞습니다. 문제마다 '# 해설:' 이 있습니다.
#   4. 그림은 outputs/실습/10 폴더에 「정답_」으로 시작하는 png 로 저장됩니다.
#      내가 저장한 그림과 나란히 열어 「저장된 그림에서 확인할 것」을 비교하세요.
#   5. 그림 창은 띄우지 않습니다. 그리고 파일로 저장한 뒤 plt.close() 로 치웁니다.
# =====================================================================

import os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 두 줄은 문제 파일과 같습니다. data 폴더를 작업 폴더로 잡아 줍니다.
# 그래서 파일을 "18_열처리.csv" 처럼 이름만으로 읽고, 그림은 "../outputs/실습/10" 에 저장합니다.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager

OUT = "../outputs/실습/10"  # 그림을 저장할 폴더. data 폴더 기준으로 한 칸 위의 outputs
os.makedirs(OUT, exist_ok=True)  # exist_ok=True 가 없으면 두 번째 실행에서 에러가 납니다

# 한글 글꼴 고르기 (교안 10 의 맨 위 코드와 같습니다)
for font_name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
    if font_name in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams["font.family"] = font_name
        break
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("18_열처리.csv", encoding="utf-8-sig")  # 297행 7열 열처리 공정 기록
lines = ["주간", "야간", "특근"]  # 라인 순서를 고정해 두는 목록


# [10-1] (1/8) 소입로온도 히스토그램에 기준선을 얹어 저장
temp = df["소입로온도"]
counts, edges = np.histogram(temp, bins=17)
print("칸 개수:", len(counts), "/ 줄 수 합계:", int(counts.sum()), "/ 가장 높은 막대:", int(counts.max()))
outside = (temp < 855.3) | (temp > 866.0)
print("기준선 바깥 줄 수:", int(outside.sum()), "/ 그 줄의 판정:", df[outside]["판정"].value_counts().to_dict())

plt.figure(figsize=(9, 4))
plt.hist(temp, bins=17, edgecolor="white")
# [초보 메모] 정확히는 866.0 은 정상 범위의 끝(865.4)이 아니라 865.4 와 이상 866.5 사이에 그은 경계입니다
plt.axvline(x=855.3, color="red", linestyle="--", label="정상의 온도 범위 끝 (855.3 · 866.0)")
plt.axvline(x=866.0, color="red", linestyle="--")
plt.title("소입로온도 - 빨간 선 밖의 12줄이 전부 이상 판정")
plt.xlabel("소입로온도(℃)")
plt.ylabel("줄 수(개)")
plt.legend()
plt.tight_layout()
plt.savefig(OUT + "/정답_10-1_온도분포.png", dpi=120)
plt.close()
print("저장됨:", os.path.exists(OUT + "/정답_10-1_온도분포.png"))
# 해설: np.histogram 은 그림 없이 칸별 개수를 세어 주므로, 그림 높이를 숫자로 먼저 검산할 수 있습니다.
#   기준선 바깥을 조건 필터 (A) | (B) 로 세면 12줄이 나오고 판정은 전부 '이상' 입니다. 이것이 제목의 근거입니다.
#   자주 하는 실수: ① 조건마다 괄호를 안 감쌈 ② savefig 를 close 뒤에 써서 빈 그림이 저장됨
#   ③ axvline 에 label 만 주고 plt.legend() 를 안 불러서 범례가 안 나옴.
print()


# [10-2] (2/8) 라인별 제어출력을 세 칸에 나란히 (축을 맞춰서)
print("라인별 제어출력")
for name in lines:
    part = df[df["라인"] == name]["제어출력"]
    print(
        name,
        "/ 줄 수",
        len(part),
        "/ 평균",
        round(float(part.mean()), 1),
        "/ 가장 높은 막대(bins=15)",
        int(np.histogram(part, bins=15)[0].max()),
    )

fig, axes = plt.subplots(1, 3, figsize=(13, 4), sharex=True, sharey=True)
for ax, name in zip(axes, lines):
    part = df[df["라인"] == name]["제어출력"]
    ax.hist(part, bins=15, edgecolor="white")
    ax.set_title(name + " (" + str(len(part)) + "줄)")
    ax.set_xlabel("제어출력(%)")
    ax.set_ylabel("줄 수(개)")
    ax.grid(True, alpha=0.3)
fig.suptitle("라인별 제어출력 분포 - x축·y축을 똑같이 맞췄습니다")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-2_라인별_제어출력.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-2_라인별_제어출력.png"))
# 해설: sharex=True, sharey=True 는 세 칸이 같은 자를 쓰게 합니다. 안 주면 칸마다 축 범위가 달라서
#   줄 수가 적은 칸도 꽉 차 보입니다. 칸에 그릴 때는 ax.set_title 처럼 set_ 이 붙고,
#   전체 제목과 tight_layout, savefig 는 fig 가 합니다.
#   자주 하는 실수: ax.title("...") 로 쓰면 TypeError (Text 를 호출할 수 없다는 에러).
print()


# [10-3] (3/8) 줄 수가 크게 다른 두 집단 - 개수로 겹칠 때와 밀도로 겹칠 때
normal = df[df["판정"] == "정상"]["제어출력"]
bad = df[df["판정"] == "이상"]["제어출력"]
edges10 = np.linspace(0, 100, 11)  # 0, 10, 20 ... 100 - 두 집단이 똑같은 칸을 쓰게 합니다
print("정상:", len(normal), "줄 / 이상:", len(bad), "줄")
print(
    "개수로 본 가장 높은 막대: 정상",
    int(np.histogram(normal, bins=edges10)[0].max()),
    "/ 이상",
    int(np.histogram(bad, bins=edges10)[0].max()),
)
print(
    "밀도로 본 가장 높은 막대: 정상",
    round(float(np.histogram(normal, bins=edges10, density=True)[0].max()), 4),
    "/ 이상",
    round(float(np.histogram(bad, bins=edges10, density=True)[0].max()), 4),
)
print("이상 12줄 중 제어출력 90 이상:", int((bad >= 90).sum()), "줄 / 10 이하:", int((bad <= 10).sum()), "줄")

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
axes[0].hist(normal, bins=edges10, alpha=0.6, label="정상 285줄")
axes[0].hist(bad, bins=edges10, alpha=0.6, label="이상 12줄")
# [초보 메모] 아래 두 칸 제목(왼쪽 · 오른쪽)은 모범 답입니다. 문제 파일에서는 결론을 직접 쓰게 했으니 내 말로 같은 뜻이면 맞습니다
axes[0].set_title("개수로 겹치면 - 이상 12줄이 안 보입니다")
axes[0].set_xlabel("제어출력(%)")
axes[0].set_ylabel("줄 수(개)")
axes[0].legend()
axes[1].hist(normal, bins=edges10, density=True, alpha=0.6, label="정상 285줄")
axes[1].hist(bad, bins=edges10, density=True, alpha=0.6, label="이상 12줄")
axes[1].set_title("밀도로 겹치면 - 이상은 양 끝에 몰립니다")
axes[1].set_xlabel("제어출력(%)")
axes[1].set_ylabel("밀도")
axes[1].legend()
fig.suptitle("집단 크기가 다를 때는 밀도로 겹칩니다")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-3_정상vs이상_밀도.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-3_정상vs이상_밀도.png"))
# 해설: 285줄과 12줄을 개수로 겹치면 12줄짜리 막대가 바닥에 깔립니다. density=True 는 각 집단의 넓이를
#   1 로 맞춰서 모양(어디에 몰렸나)을 비교할 수 있게 합니다. 대신 '몇 줄인지' 는 안 보이니 범례에 줄 수를 적습니다.
#   bins 에 숫자 대신 np.linspace(0, 100, 11) 을 주면 두 집단이 같은 칸 경계를 씁니다.
#   칸이 다르면 두 막대를 비교할 수 없으니 겹칠 때는 칸 경계를 맞춥니다.
#   교안 [6-3]·[16] 4번 칸은 bins=17 을 집단마다 따로 잡은 그림이라 칸 폭이 다릅니다(소입로온도 정상 0.594도 · 이상 1.053도).
#   모양을 대강 보는 데는 되지만, 막대 높이를 정확히 견주려면 이 문제처럼 경계를 같이 씁니다.
print()


# [10-4] (4/8) 평균 막대와 박스플롯 - CP값은 세 라인이 같은가
cp_mean = df.groupby("라인")["CP값"].mean().reindex(lines)
cp_std = df.groupby("라인")["CP값"].std().reindex(lines)
print("평균    :", cp_mean.round(3).to_dict())
print("표준편차:", cp_std.round(3).to_dict())
print("표준편차의 최대/최소 배수:", round(float(cp_std.max() / cp_std.min()), 1), "배")
for name in lines:
    part = df[df["라인"] == name]["CP값"]
    print(name, "/ 최소", round(float(part.min()), 3), "/ 최대", round(float(part.max()), 3))

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
axes[0].bar(lines, cp_mean.values, yerr=cp_std.values, capsize=8, color="tab:blue", ecolor="black")
axes[0].set_ylim(0, 0.6)
axes[0].set_title("평균 막대 (수염은 표준편차)")
axes[0].set_xlabel("라인")
axes[0].set_ylabel("CP값 평균")
axes[1].boxplot([df[df["라인"] == name]["CP값"].values for name in lines], patch_artist=True)
axes[1].set_xticks([1, 2, 3], lines)
axes[1].set_title("박스플롯 - 같은 데이터")
axes[1].set_xlabel("라인")
axes[1].set_ylabel("CP값")
axes[1].grid(True, alpha=0.3)
# [초보 메모] 아래 전체 제목은 모범 답입니다. 문제 파일에서는 결론을 직접 쓰게 했으니 내 말로 같은 뜻이면 맞습니다
fig.suptitle("CP값 - 평균은 같아 보이는데 흔들림은 다릅니다")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-4_CP값_막대vs박스.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-4_CP값_막대vs박스.png"))
# 해설: 평균은 0.449~0.452 로 사실상 같아서 막대 세 개가 똑같아 보입니다(y축을 0 부터 그렸을 때).
#   표준편차는 주간이 야간의 6.5배라(반올림 전 값으로 나눔. 찍힌 0.016 ÷ 0.002 = 8 과 다름),
#   같은 평균 뒤에 흔들림이 숨어 있었던 것입니다. 박스플롯은 주간의
#   0.607 같은 튄 값과 특근의 0.400 을 점으로 드러냅니다.
#   자주 하는 실수: ① boxplot 에 labels= 를 줌(3.11 에서 TypeError) ② 수염이 무슨 값인지 제목에 안 적음.
print()


# [10-5] (5/8) 개수 막대와 비율 막대 - 라인별 고출력(제어출력 90 이상) 줄
df2 = df.copy()  # 복사본에 새 열을 만듭니다. 원본 df 에 열을 더하면 뒤 문제의 상관계수 표에 끼어듭니다
df2["고출력"] = df2["제어출력"] >= 90  # True / False 가 담긴 새 열
cross = df2.groupby(["라인", "고출력"]).size().unstack(fill_value=0).reindex(lines)
print(cross.to_string())
ratio = cross[True] / cross.sum(axis=1) * 100
print("라인별 줄 수:", cross.sum(axis=1).to_dict())
print("고출력 비율(%):", ratio.round(1).to_dict())

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
axes[0].bar(lines, cross[True].values, color="tab:blue")
axes[0].set_title("고출력 줄 수(개)")
axes[0].set_xlabel("라인")
axes[0].set_ylabel("줄 수(개)")
axes[1].bar(lines, ratio.values, color="tab:orange")
for i, name in enumerate(lines):
    axes[1].text(i, ratio.loc[name] + 0.5, str(round(float(ratio.loc[name]), 1)) + "%", ha="center")
axes[1].set_title("고출력 비율(%) - 그 라인 줄 수 중")
axes[1].set_xlabel("라인")
axes[1].set_ylabel("고출력 비율(%)")
axes[1].set_ylim(0, 40)
fig.suptitle("같은 표, 다른 질문 - 몇 개인가와 몇 %인가")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-5_고출력_개수vs비율.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-5_고출력_개수vs비율.png"))
# 해설: groupby 에 열 두 개를 주고 size() 로 세면 조합별 줄 수가 나오고, unstack 이 그것을 가로 표로 펼칩니다.
#   True / False 로 만든 열은 펼치면 열 이름이 False · True 가 되어 cross[True] 로 꺼냅니다.
#   라인별 줄 수가 100·99·98 로 비슷해서 개수와 비율의 순서가 같게 나왔습니다. 줄 수가 크게 다르면 비율로 비교합니다.
#   자주 하는 실수: 비율을 cross[True] / len(df) 로 나눠서 '전체 중 비율' 이 되어 버림(라인 안 비율이 아님).
print()


# [10-6] (6/8) 상관계수 히트맵과 가장 센 짝의 산점도
cm_all = df.corr(numeric_only=True)
print("들어간 열:", list(cm_all.columns))
print("빠진 열  :", [c for c in df.columns if c not in cm_all.columns])
cols4 = ["소입로온도", "건조출력", "세정기", "CP값"]
cm = df[cols4].corr()
print(cm.round(3).to_string())
pairs = []
for i in range(len(cols4)):
    for j in range(i + 1, len(cols4)):
        pairs.append((cols4[i], cols4[j], float(cm.iloc[i, j])))
pairs.sort(key=lambda p: abs(p[2]), reverse=True)
print("짝 개수:", len(pairs), "/ 가장 센 짝:", pairs[0][0], "-", pairs[0][1], round(pairs[0][2], 3))

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
im = axes[0].imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
axes[0].set_xticks(range(len(cols4)), cols4, rotation=30, ha="right")
axes[0].set_yticks(range(len(cols4)), cols4)
for i in range(len(cols4)):
    for j in range(len(cols4)):
        axes[0].text(j, i, format(cm.iloc[i, j], ".2f"), ha="center", va="center")
fig.colorbar(im, ax=axes[0], label="상관계수")
axes[0].set_title("상관계수 히트맵 (색의 자는 -1 ~ 1)")
a, b, v = pairs[0]
axes[1].scatter(df[a], df[b], s=25, alpha=0.4)
axes[1].set_title(a + " - " + b + " 산점도 (상관 " + format(v, ".3f") + ")")
axes[1].set_xlabel(a)
axes[1].set_ylabel(b)
axes[1].grid(True, alpha=0.3)
# [초보 메모] 아래 전체 제목은 모범 답입니다. 문제 파일에서는 결론을 직접 쓰게 했으니 내 말로 같은 뜻이면 맞습니다
fig.suptitle("센서 네 열 - 가장 센 짝도 상관이 -0.095 로 약합니다")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-6_히트맵과_산점도.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-6_히트맵과_산점도.png"))
# 해설: df.corr() 에 글자 열이 섞이면 ValueError 이고 numeric_only=True 는 글자 열을 말없이 뺍니다. 그래서 빠진 열을
#   직접 찍어 봅니다. 히트맵에 vmin=-1, vmax=1 을 안 주면 가장 센 짝(-0.095)이 가장 진한 파랑으로 칠해져서
#   약한 관계가 강해 보입니다. 두 겹 for 는 j 를 i+1 부터 세어 대각선 위쪽 짝만 한 번씩 봅니다.
#   자주 하는 실수: ax.text(i, j, ...) 로 순서를 바꿈(표는 줄, 칸 순서인데 그림은 x, y 순서).
print()


# [10-7] (7/8) 전체로 섞으면 묻히는 관계 - 라인별로 쪼개 산점도
print("전체 297줄 제어출력-건조출력 상관:", round(float(df["제어출력"].corr(df["건조출력"])), 3))
for name in lines:
    part = df[df["라인"] == name]
    print(name, "(", len(part), "줄 ) 상관:", round(float(part["제어출력"].corr(part["건조출력"])), 3))

fig, axes = plt.subplots(1, 3, figsize=(13, 4.2), sharex=True, sharey=True)
for ax, name in zip(axes, lines):
    part = df[df["라인"] == name]
    r = float(part["제어출력"].corr(part["건조출력"]))
    ax.scatter(part["제어출력"], part["건조출력"], s=14, alpha=0.5)
    ax.set_title(name + " (" + str(len(part)) + "줄) 상관 " + format(r, ".3f"))
    ax.set_xlabel("제어출력(%)")
    ax.set_ylabel("건조출력(%)")
    ax.grid(True, alpha=0.3)
# [초보 메모] 아래 전체 제목은 모범 답입니다. 문제 파일에서는 결론을 직접 쓰게 했으니 내 말로 같은 뜻이면 맞습니다
fig.suptitle("제어출력-건조출력 - 전체 상관은 0.088, 라인별로 쪼개면 달라집니다")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-7_라인별_산점도.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-7_라인별_산점도.png"))
# 해설: 전체 상관 0.088 은 '거의 관계 없음' 으로 읽히지만, 야간만 보면 0.29 입니다. 라인마다 방향이 달라서
#   섞으면 서로 지웁니다. 그룹을 나누는 열(라인)이 있으면 전체 상관만 보고 끝내지 말고 쪼개서 한 번 더 잽니다.
#   다만 라인당 100줄 안팎이라 0.29 도 우연일 수 있으니, 결론은 '더 살펴볼 후보' 까지만 말합니다.
#   sharex·sharey 로 자를 맞춰야 세 칸의 퍼짐을 비교할 수 있습니다.
print()


# [10-8] (8/8) 종합 - 사출성형 기록을 정리하고 집계해서 네 칸 리포트 한 장
mold = pd.read_csv("15_사출성형_공정.csv", encoding="utf-8-sig")
machines = ["1호기", "2호기", "3호기"]

print("정리 전:", mold.shape, "/ 사출압력 빈 칸:", int(mold["사출압력"].isna().sum()), "개")
clean = mold.dropna(subset=["사출압력"])
print("정리 후:", clean.shape)
good = clean[clean["불량여부"] == 0]["사출압력"]
badp = clean[clean["불량여부"] == 1]["사출압력"]
print("양품:", len(good), "줄 / 불량:", len(badp), "줄")
rate = clean.groupby("사출기")["불량여부"].mean().reindex(machines) * 100
print("사출기별 불량률(%):", rate.round(1).to_dict())
print("사출압력 평균: 양품", round(float(good.mean()), 3), "/ 불량", round(float(badp.mean()), 3))

edges_p = np.linspace(1.36, 1.47, 12)
fig, axes = plt.subplots(2, 2, figsize=(12, 8.5))
axes[0][0].hist(good, bins=edges_p, density=True, alpha=0.6, label="양품 " + str(len(good)) + "줄")
axes[0][0].hist(badp, bins=edges_p, density=True, alpha=0.6, label="불량 " + str(len(badp)) + "줄")
axes[0][0].set_title("사출압력 분포 (밀도)")
axes[0][0].set_xlabel("사출압력")
axes[0][0].set_ylabel("밀도")
axes[0][0].legend(fontsize=8)

axes[0][1].bar(machines, rate.values, color="tab:orange")
for i, name in enumerate(machines):
    axes[0][1].text(i, rate.loc[name] + 0.5, str(round(float(rate.loc[name]), 1)) + "%", ha="center")
axes[0][1].set_title("사출기별 불량률")
axes[0][1].set_xlabel("사출기")
axes[0][1].set_ylabel("불량률(%)")
axes[0][1].set_ylim(0, 30)

axes[1][0].boxplot([clean[clean["사출기"] == m]["사출압력"].values for m in machines], patch_artist=True)
axes[1][0].set_xticks([1, 2, 3], machines)
axes[1][0].set_title("사출기별 사출압력 박스플롯")
axes[1][0].set_xlabel("사출기")
axes[1][0].set_ylabel("사출압력")
axes[1][0].grid(True, alpha=0.3)

for flag, label, color, size in ((0, "양품", "tab:blue", 18), (1, "불량", "crimson", 40)):
    part = clean[clean["불량여부"] == flag]
    axes[1][1].scatter(part["사이클시간"], part["사출압력"], s=size, alpha=0.5, color=color, label=label)
axes[1][1].set_title("사이클시간-사출압력 (불량은 빨강)")
axes[1][1].set_xlabel("사이클시간")
axes[1][1].set_ylabel("사출압력")
axes[1][1].legend(fontsize=8)

# [초보 메모] 아래 전체 제목은 모범 답입니다. 문제 파일에서는 결론을 직접 쓰게 했으니 내 말로 같은 뜻이면 맞습니다
fig.suptitle("사출성형 리포트 - 불량은 사출압력이 높은 쪽에 몰립니다")
fig.tight_layout()
fig.savefig(OUT + "/정답_10-8_사출성형_리포트.png", dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(OUT + "/정답_10-8_사출성형_리포트.png"))
print("사이클시간-사출압력 상관:", round(float(clean["사이클시간"].corr(clean["사출압력"])), 3))
# 해설: 순서는 ① 빈 칸 확인과 정리(dropna(subset=...) 는 사출압력이 빈 3줄만 지웁니다) → ② 집계(groupby) → ③ 그림 순서입니다.
#   불량여부가 0/1 이라 평균(mean)이 곧 불량 비율이고, 100 을 곱하면 % 입니다.
#   불량률은 사출기마다 18.5~20.0% 로 비슷하고, 크게 다른 쪽은 사출압력(불량 1.42 대 양품 1.39)입니다.
#   그림 네 칸이 서로 다른 말을 하도록 골랐습니다(분포 · 비율 · 기계별 분포 · 두 열의 관계).
#   자주 하는 실수: dropna() 를 subset 없이 부르면 빈 칸이 많은 다른 열 때문에 250줄 중 76줄만 남습니다.
#   (결론 한 문장 예) 불량률은 세 사출기 모두 18.5~20.0% 로 비슷하지만, 불량 47줄은 전부 사출압력이 1.40 이상이고
#   (양품은 200줄 중 38.5% 만 1.40 이상) 압력을 먼저 점검할 후보로 볼 수 있습니다. 원인이라고 단정할 수는 없습니다.
#   주의: 그림 왼쪽 위 칸에서는 불량 막대가 1.39~1.40 칸부터 보입니다. 경계 np.linspace(1.36, 1.47, 12) 의 1.40 이
#   계산 오차로 1.4000000000000001 이 되어 딱 1.40 인 값이 왼쪽 칸에 들어간 것이고, 실제 값은 전부 1.40 이상입니다.
