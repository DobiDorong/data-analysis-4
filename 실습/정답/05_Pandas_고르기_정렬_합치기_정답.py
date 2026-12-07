# =====================================================================
#  05 단원 실습 정답 -- 고르기 · 정렬 · 합치기 8문제
# =====================================================================
#  쓰는 법)
#   1. 먼저 문제 파일(실습/문제/05_Pandas_고르기_정렬_합치기_문제.py)을 직접 풀어 보세요.
#   2. 막히거나 다 푼 뒤에 이 파일로 비교하세요. 저장소(data-analysis-4) 폴더에서 돌립니다.
#        맥      python3 실습/정답/05_Pandas_고르기_정렬_합치기_정답.py
#        윈도우  python 실습\정답\05_Pandas_고르기_정렬_합치기_정답.py
#   3. 이 파일의 화면 출력이 문제 파일의 「이렇게 나오면 맞습니다」 칸과 같은 내용입니다.
#   4. 문제마다 '# 해설:' 이 있습니다. 왜 이렇게 쓰는지, 자주 하는 실수를 적어 뒀습니다.
#   5. 문제끼리는 서로 독립입니다. 7번은 outputs/실습/05_점검표.csv 를 만듭니다.
# =====================================================================

import os
import pandas as pd

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 두 줄(import os, os.chdir)은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 파일은 이름만으로 읽습니다.

# 문제에서 쓸 표 다섯 개를 미리 읽어 뒀습니다. 이것도 지우지 마세요.
#   shot     13_diecasting_shot.csv    주조 설비 샷 로그 (200행 8열)
#   master   13_diecasting_master.csv  설비 대장 (5행 5열)
#   small    13_diecasting_small.csv   작은 로그 (30행 8열, 눈으로 볼 수 있는 표)
#   hyd      14_hydraulic.csv          유압 냉각기 측정표 (120행 8열)  <- 교안 05 에 없는 새 표
#   hyd_std  14_hydraulic_std.csv      냉각기 상태 기준표 (4행 5열)    <- 교안 05 에 없는 새 표
shot = pd.read_csv("13_diecasting_shot.csv", encoding="utf-8-sig")
master = pd.read_csv("13_diecasting_master.csv", encoding="utf-8-sig")
small = pd.read_csv("13_diecasting_small.csv", encoding="utf-8-sig")
hyd = pd.read_csv("14_hydraulic.csv", encoding="utf-8-sig")
hyd_std = pd.read_csv("14_hydraulic_std.csv", encoding="utf-8-sig")


# =====================================================================
# [05-1] (1/8) loc 과 iloc 으로 같은 구간 뽑기
# =====================================================================
#  쓰는 도구 :
#     small.loc[줄, 열]       이름표로 고르기 (구간 a:b 는 b 를 포함)
#     small.iloc[줄, 열]      위치 번호로 고르기 (구간 a:b 는 b 를 뺌 · 음수는 뒤에서부터)
#     a.equals(b)            두 표가 같으면 True
#     표.index[-5]           뒤에서 다섯 번째 줄의 이름표 (표.index = 이름표 목록, 음수는 뒤에서부터)
#     표.shape · 표.to_string()
#
#  작은 로그(small) 30줄에서 샷 21~25 번 줄을 두 가지 방법으로 뽑아 봅니다.
#  small 은 이름표가 0 부터라 샷 열의 값 = 이름표 + 1 입니다. 열 번호는 샷=0, 설비ID=1, 실린더압력=2, 주조압력=3 ... 입니다.
#
#  주어진 것)  small (30행 8열)
#  할 일)
#    1. loc 로 이름표 20~24 번 줄에서 샷 · 설비ID · 주조압력 열만 뽑아 shape 와 표를 찍으세요.
#    2. 같은 줄 · 같은 열을 iloc 으로 뽑고, ①의 결과와 같은지 찍으세요.
#    3. 뒤에서 다섯 번째 줄의 샷 · 그 줄의 이름표를 찍으세요. 이어서 loc 으로 그 이름표의 설비ID 를 찍으세요.
#    -> 아래 화면처럼 표 1개 + 4줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. loc[20:24] 는 몇 줄일까요? iloc 으로 같은 줄을 뽑으려면 끝 숫자를 몇으로 써야 할까요?
#
#  힌트: 교안 05 파일 [1] [2] [3] 참고
#

part_loc = small.loc[20:24, ["샷", "설비ID", "주조압력"]]
print("① loc 줄·열:", part_loc.shape)
print(part_loc.to_string())

part_iloc = small.iloc[20:25, [0, 1, 3]]
print("② iloc 줄·열:", part_iloc.shape, "/ 같은가:", part_loc.equals(part_iloc))

print("③ 뒤에서 5번째 줄의 샷:", small.iloc[-5]["샷"], "/ 이름표:", small.index[-5])
print("   loc 로 그 이름표의 설비ID:", small.loc[25, "설비ID"])
# 해설: loc 은 끝 이름표를 포함해서 20~24 가 5줄, iloc 은 끝을 빼서 20:25 가 같은 5줄입니다. 끝 숫자가 다른 것이 함정 ① 입니다.
#       열은 iloc 에서 번호([0, 1, 3])로 줘야 해서 세어 봐야 합니다. 그래서 열은 loc 으로 이름을 쓰는 편이 안전합니다.
#       ③ small 은 거르지 않은 표라 이름표 25 = 위에서 26번째 줄입니다. 거른 표라면 이름표와 위치가 달라집니다(함정 ②).


# =====================================================================
# [05-2] (2/8) 조건 하나와 빈 칸 - 합이 200 이 될까
# =====================================================================
#  쓰는 도구 :
#     shot["열"] < 800            조건 -> 줄마다 True/False 인 목록(마스크)
#     shot.loc[마스크, "열"]        마스크가 True 인 줄만, 그 열을 고르기
#     마스크.sum()                 True 의 개수  (int(...) 로 감싸면 정수로 찍힘)
#     ~마스크                      참·거짓 뒤집기
#     shot["열"].isna()            빈 칸이면 True
#
#  주조압력이 800 bar 미만인 샷은 압력이 덜 걸린 샷입니다. 점검 대상 수를 세려고 합니다.
#  로그(shot) 200줄에서 센 숫자가 전체와 맞는지도 확인해야 합니다.
#
#  주어진 것)  shot (200행 8열, 주조압력에 빈 칸이 있습니다)
#  할 일)
#    1. 주조압력이 800 미만인 줄 수와 800 이상인 줄 수를 각각 구하세요.
#    2. 주조압력이 빈 칸인 줄 수를 구하세요.
#    3. ①의 두 수를 더한 값과 표 전체 줄 수를 같이 찍으세요.
#    4. ~(주조압력 < 800) 로 센 줄 수를 찍으세요.
#    5. 800 미만인 줄의 형체력 평균(소수 둘째 자리)과, 그 줄의 샷 열 값 앞 3개를 찍으세요.
#    -> 아래 화면처럼 6줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. 800 미만 줄 수 + 800 이상 줄 수 는 200 일까요, 아닐까요? 아니라면 얼마가 모자랄까요?
#
#  힌트: 교안 05 파일 [5] [5-1] [6] [6-2] 참고
#

low = shot["주조압력"] < 800
high = shot["주조압력"] >= 800
blank = shot["주조압력"].isna()

print("① 800 미만:", int(low.sum()), "줄 / 800 이상:", int(high.sum()), "줄")
print("② 빈 칸:", int(blank.sum()), "줄")
print("③ 두 수의 합:", int(low.sum() + high.sum()), "/ 전체 줄 수:", len(shot))
print("④ ~(800 미만):", int((~low).sum()), "줄")
print("⑤ 800 미만 줄의 형체력 평균: %.2f" % shot.loc[low, "형체력"].mean())
print("   샷 앞 3개:", shot.loc[low, "샷"].head(3).tolist())
# 해설: 빈 칸은 '800 미만' 에도 '800 이상' 에도 False 라서 두 수의 합이 186 으로 14 모자랍니다. 모자란 만큼이 빈 칸 수입니다(5-1번).
#       ~(800 미만) 은 빈 칸까지 True 로 뒤집어서 103 이 아니라 117 입니다. 같은 질문도 묻는 방식에 따라 숫자가 달라지니 어느 쪽으로 셌는지 밝혀야 합니다.
#       자주 하는 실수: shot["주조압력"] < 800 만 쓰고 .sum() 을 안 붙여 줄 수가 아니라 목록이 찍힘.


# =====================================================================
# [05-3] (3/8) isin · between · & 로 조건 엮기
# =====================================================================
#  쓰는 도구 :
#     shot["열"].isin([값, 값])        목록 안에 있으면 True
#     shot["열"].between(a, b)        a 이상 b 이하(양끝 포함)이면 True
#     (조건A) & (조건B) · (조건A) | (조건B)   조건마다 괄호, 둘 다 / 하나라도
#     shot.query("사이클타임 > 30 and 품질등급 in ['불량', '주의']")   조건을 글자로 (안에서는 and · in)
#     shot.loc[마스크, "열"].value_counts().to_dict()   값별 개수를 {값: 개수} 로
#
#  DIE-A-02 와 DIE-B-02 두 설비에서 형체력이 250~260 ton 인 '표준 구간' 샷만 모아 품질을 보려고 합니다.
#  같은 조건을 마스크 문법과 query 문법으로 각각 써서 결과가 같은지도 확인합니다.
#
#  주어진 것)  shot (200행 8열)
#  할 일)
#    1. 설비ID 가 DIE-A-02 또는 DIE-B-02 인 줄 수를 isin 으로 구하세요.
#    2. 형체력이 250 이상 260 이하인 줄 수를 between 으로 구하세요.
#    3. ①과 ② 를 모두 만족하는 줄 수(&), 하나라도 만족하는 줄 수(|)를 구하세요.
#    4. ③ 의 '둘 다' 줄에서 품질등급별 줄 수를 딕셔너리로 찍으세요.
#    5. 같은 '둘 다' 조건을 query 로 써서 줄 수를 찍고, 마스크로 고른 표와 .equals 로 비교하세요.
#    -> 아래 화면처럼 5줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. '둘 다' 줄 수는 ① 이나 ② 중 작은 수보다 클 수 있을까요? '하나라도' 줄 수는 큰 수보다 작을 수 있을까요?
#
#  힌트: 교안 05 파일 [7] [7-1] [8] [8-1] [9] [9-1] 참고
#

two_eq = shot["설비ID"].isin(["DIE-A-02", "DIE-B-02"])
in_range = shot["형체력"].between(250, 260)

print("① 두 설비:", int(two_eq.sum()), "줄")
print("② 형체력 250~260:", int(in_range.sum()), "줄")
print("③ 둘 다:", int((two_eq & in_range).sum()), "줄 / 하나라도:", int((two_eq | in_range).sum()), "줄")

both = shot.loc[two_eq & in_range]
print("④ 품질등급:", both["품질등급"].value_counts().to_dict())

asked = shot.query("설비ID in ['DIE-A-02', 'DIE-B-02'] and 형체력 >= 250 and 형체력 <= 260")
print("⑤ query:", len(asked), "줄 / 마스크와 같은가:", asked.equals(both))
# 해설: isin 과 between 이 이미 마스크(참·거짓 목록)를 돌려주므로 & 로 바로 엮을 수 있습니다. 비교 기호(<, >)를 직접 쓸 때는 (shot["형체력"] > 1) & (...) 처럼 괄호가 필요합니다.
#       & 는 두 수 중 작은 쪽을 넘을 수 없고, | 는 큰 쪽보다 작을 수 없습니다. 이 관계가 깨지면 코드가 틀린 겁니다(검산용).
#       query 안에서는 & 가 아니라 and 를 씁니다. 문장 전체가 따옴표 안이라 파이썬이 아닌 query 전용 문법이기 때문입니다.


# =====================================================================
# [05-4] (4/8) 두 기준으로 줄 세우고 상위 N개 뽑기
# =====================================================================
#  쓰는 도구 :
#     shot.sort_values(["열1", "열2"], ascending=[True, False], kind="stable")
#            열 두 개 기준(앞이 1차). ascending 도 열마다 따로. kind="stable" 은 동값 순서 고정
#     shot.nlargest(3, "열")       큰 것 3줄 (빈 칸은 알아서 뺌)
#     shot["열"].max()            빈 칸을 빼고 계산한 최댓값
#     표.head(n) · 표.tail(n)       앞 · 뒤 n 줄
#
#  설비마다 형체력이 센 샷부터 보고 싶습니다. 또 주조압력이 제일 센 샷 세 개를 현장에 확인하려고 합니다.
#
#  주어진 것)  shot (200행 8열)
#  할 일)
#    1. 설비ID 는 가나다순(오름), 같은 설비 안에서는 형체력 큰 순으로 세우고 앞 5줄의 샷 · 설비ID · 형체력을 찍으세요. 동값 순서가 안 흔들리게 하세요.
#    2. 주조압력이 큰 샷 3개를 nlargest 로 뽑아 샷 · 주조압력을 찍으세요.
#    3. 주조압력을 작은 것부터 정렬한 표의 맨 뒤 1줄의 주조압력과, max() 로 구한 최댓값을 나란히 찍으세요.
#    -> 아래 화면처럼 표 2개 + 1줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. 작은 것부터 정렬한 표의 맨 뒤 줄은 '가장 큰 값' 일까요?
#
#  힌트: 교안 05 파일 [10] [10-3] [11] [11-1] [12-1] 참고
#

ranked = shot.sort_values(["설비ID", "형체력"], ascending=[True, False], kind="stable")
print("① 설비별 형체력 큰 순 앞 5줄")
print(ranked[["샷", "설비ID", "형체력"]].head(5).to_string())

print("② 주조압력 큰 3개")
print(shot.nlargest(3, "주조압력")[["샷", "주조압력"]].to_string())

up = shot.sort_values("주조압력")
print("③ 정렬 맨 뒤:", up["주조압력"].tail(1).tolist(), "/ max():", shot["주조압력"].max())
# 해설: 열 이름과 ascending 은 둘 다 목록이고 순서가 짝입니다. ["설비ID", "형체력"] 과 [True, False] 가 각각 오름 · 내림에 대응합니다.
#       빈 칸(nan)은 오름차순에서 맨 뒤로 가기 때문에 tail(1) 이 nan 입니다. '제일 큰 값' 은 max() 나 nlargest 로 묻습니다.
#       자주 하는 실수: ranked = 를 빼고 shot.sort_values(...) 만 써서 원본이 정렬된 줄 알고 다음 줄에서 shot 을 씀(정렬 결과는 새 표).


# =====================================================================
# [05-5] (5/8) merge 의 how 네 가지 - 줄 수 세기
# =====================================================================
#  쓰는 도구 :
#     pd.merge(왼쪽, 오른쪽, on="키열", how="inner")   how 는 inner · left · right · outer
#     pd.merge(..., how="outer", indicator=True)   _merge 열(both · left_only · right_only)로 출처 표시
#     표["_merge"].value_counts().to_dict()        출처별 줄 수
#     for how in ["inner", "left"]:                 목록 값을 하나씩 how 에 담아 반복
#
#  작은 로그(small 30줄)에 설비 대장(master 5줄)을 붙입니다. 어떻게 붙이느냐에 따라 줄 수가 달라지는 것을 숫자로 확인합니다.
#  로그에는 DIE-C-01 이 있는데 대장에 없고, 대장에는 DIE-D-01 이 있는데 로그에 없습니다.
#
#  주어진 것)  small (30행) · master (5행) · 키는 설비ID
#  할 일)
#    1. how 네 가지(inner · left · right · outer)로 붙인 표의 shape 를 for 문으로 찍으세요.
#    2. outer 로 붙이고 indicator=True 를 켜서 _merge 별 줄 수를 딕셔너리로 찍으세요.
#    3. left_only 줄의 설비ID 와 right_only 줄의 설비ID 를 각각 찍으세요.
#    4. small 에서 대장에 없는 설비의 줄 수를 isin 으로 센 값이 left_only 줄 수와 같은지 찍으세요.
#    -> 아래 화면처럼 8줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. small 은 30줄입니다. how="left" 로 붙이면 몇 줄이 될까요? "inner" 는 그보다 많을까요, 적을까요?
#
#  힌트: 교안 05 파일 [13] [14] [14-1] [14-2] 참고
#

for how in ["inner", "left", "right", "outer"]:
    print("① how=%-6s" % how, pd.merge(small, master, on="설비ID", how=how).shape)

checked = pd.merge(small, master, on="설비ID", how="outer", indicator=True)
print("② _merge 별 줄 수:", checked["_merge"].value_counts().to_dict())
print("③ left_only 설비:", checked.loc[checked["_merge"] == "left_only", "설비ID"].unique().tolist())
print("   right_only 설비:", checked.loc[checked["_merge"] == "right_only", "설비ID"].unique().tolist())

not_in = int((~small["설비ID"].isin(master["설비ID"])).sum())
print("④ isin 으로 센 것:", not_in, "/ left_only 줄 수와 같은가:", not_in == int((checked["_merge"] == "left_only").sum()))
# 해설: inner 는 양쪽에 다 있는 키만 남겨 21줄, left 는 로그를 전부 남겨 30줄, right 는 대장을 전부 남겨 22줄, outer 는 31줄입니다. 21 + 9 + 1 = 31 로 맞춰 볼 수 있습니다.
#       how 를 안 쓰면 기본값 inner 라서 DIE-C-01 의 9줄이 오류 없이 사라집니다. 합친 다음에는 줄 수를 세는 것이 핵심입니다.
#       indicator=True 는 안 붙은 줄이 어디서 왔는지 바로 보여 줍니다. merge 전에 isin 으로 센 값과 맞춰 보면 검산이 됩니다.


# =====================================================================
# [05-6] (6/8) 나눈 표를 concat 으로 다시 합치기
# =====================================================================
#  쓰는 도구 :
#     hyd.loc[hyd["열"] == "값"]       조건으로 거른 표
#     pd.concat([표1, 표2], ignore_index=True)   표를 아래로 이어 붙이기 (ignore_index=True 는 이름표를 0부터 새로 매김)
#     표.sort_index()               이름표 순서로 다시 세우기
#     표.index[:3].tolist()          앞 3개 이름표를 목록으로
#     a.equals(b)                   두 표가 같으면 True
#
#  유압 냉각기 측정표(hyd 120줄)를 운전부하 '고부하' 와 '저부하' 로 나눠 두 팀이 따로 봤다고 합시다.
#  나눈 표를 다시 한 표로 모으면 원래와 같아야 합니다. 같은지 확인하는 방법을 연습합니다.
#
#  주어진 것)  hyd (120행 8열) · 열: 냉각기상태 · 운전부하 · 밸브상태 · 온도 · 진동 · 압력 · 냉각효율 · result
#  할 일)
#    1. 운전부하가 "고부하" 인 줄(heavy)과 "저부하" 인 줄(light)을 각각 따로 골라 두 표의 shape 를 찍으세요.
#    2. ignore_index 없이 heavy 와 light 를 concat 하고, shape 와 앞 3개 이름표를 찍으세요.
#    3. ②를 sort_index() 로 세운 표가 원래 hyd 와 같은지(.equals) 찍으세요.
#    4. ignore_index=True 로 concat 한 표의 앞 3개 이름표와, 그 표가 hyd 와 같은지 찍으세요.
#    -> 아래 화면처럼 4줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. 합친 표의 줄 수는 120 일까요? ignore_index=True 로 합친 표는 hyd 와 .equals 가 True 일까요?
#
#  힌트: 교안 05 파일 [4] [4-3] [12] [19] 참고
#

heavy = hyd.loc[hyd["운전부하"] == "고부하"]
light = hyd.loc[hyd["운전부하"] == "저부하"]
print("① heavy:", heavy.shape, "/ light:", light.shape)

both = pd.concat([heavy, light])
print("② concat:", both.shape, "/ 앞 3개 이름표:", both.index[:3].tolist())

print("③ sort_index 후 hyd 와 같은가:", both.sort_index().equals(hyd))

fresh = pd.concat([heavy, light], ignore_index=True)
print("④ ignore_index=True 이름표:", fresh.index[:3].tolist(), "/ hyd 와 같은가:", fresh.equals(hyd))
# 해설: concat 은 키를 보지 않고 그냥 이어 붙입니다. 고부하 60줄 뒤에 저부하 60줄이 붙어 120줄이고, 각 줄은 원래 이름표를 그대로 달고 옵니다.
#       ③ 이름표 순서로 다시 세우면(sort_index) 원래 표와 같아집니다. ④ ignore_index=True 는 이름표를 0 부터 새로 매기고 줄은 합친 순서(고부하→저부하) 그대로라서, 원래 hyd 와 줄 순서가 달라 False 입니다.
#       자주 하는 실수: concat 에 표를 목록([ ])으로 안 넣고 pd.concat(heavy, light) 로 씀(오류).


# =====================================================================
# [05-7] (7/8) 종합 ① 대장을 붙여 정격 대비 여유 점검표 만들기
# =====================================================================
#  쓰는 도구 :
#     pd.merge(왼쪽, 오른쪽, on="설비ID", how="left")   로그 줄을 전부 남기며 붙이기
#     표["새열"] = (표["열1"] / 표["열2"] * 100).round(1)   새 열 만들기 + 소수 첫째 반올림
#     (조건A) & (조건B)  ·  표.loc[마스크]  ·  .copy()
#     표.sort_values("열", kind="stable")   작은 것부터 세우기
#     표.to_csv(경로, index=False, encoding="utf-8-sig")  ·  pd.read_csv(경로, encoding="utf-8-sig")
#
#  형체력이 정격형체력에 비해 너무 낮으면 금형이 덜 닫혀 금속이 샐 수 있습니다.
#  대장(master)에서 B 라인인 설비의 샷 중 '형체력 / 정격형체력 x 100' 이 85 미만인 샷을 점검표로 만들어 저장합니다.
#
#  주어진 것)  shot (200행) · master (5행) · 아래 폴더 만드는 두 줄은 미리 써 뒀습니다
#  할 일)
#    1. shot 에 master 를 설비ID 로 붙이세요(모든 샷을 남기게). 줄 수가 200 인지 검산하세요.
#    2. 붙인 표에 형체력비율(= 형체력 / 정격형체력 x 100, 소수 첫째 자리 반올림) 열을 만들고, 그 열의 최솟값과 최댓값을 찍으세요.
#    3. 라인이 "B" 이고 형체력비율이 85 미만인 줄을 골라 줄 수를 찍으세요(.copy() 로 따로 쓰는 표로).
#    4. ③ 의 표를 형체력비율 작은 순(동값 순서 고정)으로 세우고 샷 · 설비ID · 형체력 · 정격형체력 · 형체력비율 앞 5줄을 찍으세요.
#    5. ④ 의 표를 OUT 경로에 왼쪽 이름표 없이 저장하고, 다시 읽어 shape 를 찍으세요.
#    -> 아래 화면처럼 표 1개 + 5줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. 붙인 표의 줄 수는 200 일까요, 185 일까요? 형체력이 빈 칸인 줄은 ③ 에 들어갈까요?
#
#  힌트: 교안 05 파일 [13] [13-2] [14-3] [6-3] [10] [11-2] 실습 ② · ③ 참고
#
os.makedirs("../outputs/실습", exist_ok=True)  # data 폴더 기준 ../outputs/실습 (저장소의 outputs/실습)
OUT = "../outputs/실습/05_점검표.csv"

joined = pd.merge(shot, master, on="설비ID", how="left")
print("① 붙인 표:", joined.shape, "/ 줄 수가 200 인가:", len(joined) == len(shot))

joined["형체력비율"] = (joined["형체력"] / joined["정격형체력"] * 100).round(1)
print("② 형체력비율 최솟값:", joined["형체력비율"].min(), "/ 최댓값:", joined["형체력비율"].max())

target = joined.loc[(joined["라인"] == "B") & (joined["형체력비율"] < 85)].copy()
print("③ B 라인 & 85 미만:", len(target), "줄")

report = target.sort_values("형체력비율", kind="stable")
print("④ 형체력비율 작은 순 앞 5줄")
print(report[["샷", "설비ID", "형체력", "정격형체력", "형체력비율"]].head(5).to_string())

report.to_csv(OUT, index=False, encoding="utf-8-sig")
back = pd.read_csv(OUT, encoding="utf-8-sig")
print("⑤ 저장 후 다시 읽은 shape:", back.shape)
# 해설: how="left" 로 붙여야 모든 샷이 남아 200줄이 유지됩니다(inner 면 185줄). DIE-C-01 의 15줄은 대장에 없어 라인 · 정격형체력이 빈 칸이 됩니다.
#       빈 칸이 든 줄은 형체력비율이 빈 칸이고, 빈 칸은 '< 85' 에도 False 라서 ③ 에 들어가지 않습니다. 라인 B 가 대장에서 온 값이라 DIE-C-01 줄은 어차피 라인이 빈 칸이어서 빠집니다.
#       저장할 때 index=False 를 빼면 다시 읽었을 때 'Unnamed: 0' 열이 늘어 열이 13 이 아니라 14 가 됩니다.
#       비율의 단위(둘 다 ton 인지)는 자료로 확인되지 않았으므로 결과는 점검 후보 목록으로만 보세요.


# =====================================================================
# [05-8] (8/8) 종합 ② 새 표(hyd)에 기준표를 붙여 담당팀별 점검 우선순위 만들기
# =====================================================================
#  쓰는 도구 :
#     hyd["열"].isin([값, 값]) & (hyd["열"] > 50)   조건 엮기
#     pd.merge(왼쪽, 오른쪽, on="키열", how="left", validate="many_to_one")   키 관계 검사(어긋나면 MergeError)
#     표["열"].value_counts().to_dict()    값별 개수
#     표.sort_values(["열1", "열2"], ascending=[False, False], kind="stable")
#     pd.merge(..., how="right", indicator=True)   기준표에만 있는 줄 찾기
#
#  유압 냉각기 측정표(hyd)에서 냉각기상태가 '저하' 또는 '고장' 이면서 온도가 50 을 넘는 측정만 추립니다.
#  추린 줄에 상태 기준표(hyd_std: 담당팀 · 위험도)를 붙여 팀별로 몇 건인지 보고, 위험도 높은 것부터 확인 순서를 정합니다.
#  hyd_std 는 이 교안에 없는 표이니 먼저 print(hyd_std) 로 열어 보세요(4줄, 키는 냉각기상태).
#
#  주어진 것)  hyd (120행 8열) · hyd_std (4행 5열) · 키는 냉각기상태
#  할 일)
#    1. 냉각기상태가 "저하" 또는 "고장" 이고 온도가 50 을 넘는 줄(alert)을 골라 줄 수를 찍으세요.
#    2. alert 에 hyd_std 를 냉각기상태로 붙이세요(alert 줄을 모두 남기고, 기준표 키가 겹치면 멈추게 validate 를 주세요). shape 를 찍으세요.
#    3. 담당팀별 줄 수를 딕셔너리로 찍으세요.
#    4. 위험도 큰 순, 같은 위험도에서는 온도 큰 순으로 세우고 냉각기상태 · 온도 · 압력 · 담당팀 · 위험도 앞 5줄을 찍으세요.
#    5. hyd 전체에 hyd_std 를 how="right", indicator=True 로 붙여 right_only 줄 수와 그 줄의 냉각기상태를 찍으세요.
#    -> 아래 화면처럼 표 1개 + 5줄
#
#  ★ 돌리기 전에 결과를 예상해 보세요. 붙인 뒤 줄 수는 alert 줄 수와 같을까요? 기준표에는 있지만 측정표에는 없는 상태가 있을까요?
#
#  힌트: 교안 05 파일 [7] [8-1] [14] [16-2] [10-3] 참고
#

alert = hyd.loc[hyd["냉각기상태"].isin(["저하", "고장"]) & (hyd["온도"] > 50)].copy()
print("① alert:", len(alert), "줄")

merged = pd.merge(alert, hyd_std, on="냉각기상태", how="left", validate="many_to_one")
print("② 붙인 표:", merged.shape, "/ 줄 수가 같은가:", len(merged) == len(alert))

print("③ 담당팀별 줄 수:", merged["담당팀"].value_counts().to_dict())

order = merged.sort_values(["위험도", "온도"], ascending=[False, False], kind="stable")
print("④ 위험도 · 온도 큰 순 앞 5줄")
print(order[["냉각기상태", "온도", "압력", "담당팀", "위험도"]].head(5).to_string())

full = pd.merge(hyd, hyd_std, on="냉각기상태", how="right", indicator=True)
only_std = full.loc[full["_merge"] == "right_only"]
print("⑤ right_only:", len(only_std), "줄 / 상태:", only_std["냉각기상태"].tolist())
# 해설: isin 은 마스크를 돌려주지만 온도 > 50 은 비교 기호라 괄호가 필요합니다. & 로 엮을 때 (hyd["온도"] > 50) 처럼 감싸야 TypeError 가 안 납니다.
#       alert 의 냉각기상태 값은 모두 기준표에 있어서 how="left" 로 줄 수가 그대로 유지됩니다. validate="many_to_one" 은 기준표 키가 겹치면 그 자리에서 멈춰 줍니다(기준표를 붙일 때 습관).
#       ⑤ 기준표에는 '점검중' 이 있지만 측정표에는 없어서 how="right" 로 붙이면 right_only 1줄이 생깁니다. 그 줄의 온도 · 압력 등 측정 열은 빈 칸입니다.
#       정렬에서 위험도와 온도는 둘 다 내림차순이라 ascending=[False, False] 입니다. 하나만 False 로 주면 열마다 방향이 다릅니다.
