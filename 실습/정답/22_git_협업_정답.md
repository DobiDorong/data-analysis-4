# 22 git 협업 실습 8문제 -- 연습 저장소 만들기부터 충돌 풀기·Fork 동기화까지  (정답)

## 푸는 법

1. 정답 파일입니다. 먼저 문제 파일(`실습/문제/22_git_협업_문제.md`)을 직접 풀어 본 뒤에 비교용으로 보세요.
   Git Bash 에서 [22-1] 부터 **순서대로** 칩니다. 앞 문제에서 만든 폴더와 커밋을 다음 문제가 이어 씁니다.
2. 모든 문제는 바탕화면의 연습 폴더 `~/Desktop/git-practice` 안에서만 합니다.
   **주의:** VS Code 터미널은 이 수업 저장소(data-analysis-4) 폴더에서 열립니다. 그 자리에서 `mkdir`·`git init` 을 치면 수업 저장소 안에 연습 저장소가 생깁니다. 반드시 [22-1] 1번 순서(`cd ~/Desktop` -> `mkdir -p git-practice` -> `cd git-practice` -> `pwd`)로 옮기고, `pwd` 가 `.../Desktop/git-practice` 로 끝나는지 확인한 뒤 시작하세요. 다르게 나오면 멈추고 `cd ~/Desktop` 줄에 에러가 났는지 보세요(바탕화면이 OneDrive 아래면 그 경로로 `cd`. 예: `cd ~/OneDrive/Desktop`, 이름에 띄어쓰기가 있으면 `cd ~/"OneDrive/바탕 화면"`). 이 경우 뒤의 `~/Desktop/git-practice` 는 내 경로로 바꿔 읽으세요. 엉뚱한 곳에 잘못 만든 `git-practice` 폴더는 지우세요.
   **이 수업 저장소(data-analysis-4)와 진짜 GitHub 에서는 치지 않습니다.**
   GitHub 대신 연습 폴더 안의 `github.git` 폴더를, 두 사람 대신 `me`·`partner` 두 폴더를 씁니다(교안 22 [4] 「혼자 연습할 때」 와 같은 생각). 인터넷으로는 아무것도 나가지 않습니다.
3. `git config` 는 `--global` 없이 칩니다. 그 폴더(저장소) 안에서만 통해서, 내 컴퓨터의 진짜 git 설정(이름·메일)은 바뀌지 않습니다.
4. 화면을 문제 아래 「이렇게 나오면 맞습니다」 칸과 비교합니다. 칸은 정답 명령을 윈도우 Git Bash(git 2.56.0, 윈도우 Git 설치 기본값)에서 실제로 돌린 화면입니다.
   교안 [실제 화면] 처럼 무언가를 찍은 명령만 `$ 명령` 줄과 함께 적었습니다. 아무것도 안 찍는 명령(`cd`·`echo ... >`·`git config` 등)은 칸에 없습니다. 예외: 아무것도 안 찍는 것 자체가 확인인 [22-6] 의 `git merge --abort`·`git status --short` 는 `$` 줄만 남겼습니다.
   - **매번 바뀌는 것:** 커밋 번호(해시, 예 `014c3fc`)는 칠 때마다 다릅니다. `~/Desktop/git-practice` 자리에는 실제로 `C:/Users/(사용자 이름)/Desktop/git-practice` 처럼 전체 경로가 찍힙니다(`pwd` 는 `/c/Users/...` 모양). 이 둘이 달라도 맞은 것입니다.
   - `warning: ... LF will be replaced by CRLF` 줄은 윈도우에서 add 할 때 나오는 안내입니다(교안 [5]). 에러가 아닙니다. 파일을 VS Code 로 만들면 안 나올 수도 있습니다.
5. ★ 는 치기 전에 답부터 적어 보라는 뜻입니다. 문제마다 「쓰는 도구」 칸에 명령 모양을, 「힌트」 에 교안 22 파일(`22_git_협업.md`)의 어느 섹션을 보면 되는지 적어 뒀습니다.
6. 파일 내용은 `echo`·`printf` 줄 대신 VS Code 로 고쳐도 됩니다. 내용만 같으면 됩니다.
7. `git commit` 에 `-m "메시지"` 를 빼먹으면 메시지 편집 창(편집기를 VS Code 로 정해 둔 컴퓨터는 VS Code 탭)이 열립니다. 첫 줄에 메시지를 쓰고 저장한 뒤 탭을 닫으면 이어집니다.
8. 처음부터 다시 하고 싶거나 다 끝났으면, 먼저 Git Bash 창을 닫거나 `cd ~` 로 연습 폴더 밖으로 나온 뒤, 파일 탐색기에서 바탕화면의 `git-practice` 폴더를 통째로 지우면 됩니다(터미널이 폴더 안에 있으면 지워지지 않을 수 있습니다).

---

## [22-1] (1/8) 연습 무대 만들기와 첫 커밋 올리기

**쓰는 도구:** `cd 폴더` · `mkdir -p 폴더` · `pwd` · `echo "글" > 파일` · `git init --bare -b main 이름.git` · `git init 폴더` · `git config user.name "이름"` · `git config user.email "메일"` · `git add 파일` · `git commit -m "메시지"` · `git branch -M main` · `git branch` · `git remote add origin 주소` · `git push -u origin main`

GitHub 계정 없이 협업을 연습하려고 합니다. 먼저 「GitHub 대신 쓸 빈 저장소」 와 「내 컴퓨터 대신 쓸 저장소」 를 만들고, 첫 커밋을 올립니다.

**주어진 것)** 없음. 빈 바탕화면에서 시작합니다.

**할 일)**
1. `cd ~/Desktop` 으로 바탕화면에 가서 `mkdir -p git-practice` 로 폴더를 만들고, `cd git-practice` 로 들어간 뒤 `pwd` 로 지금 위치가 `.../Desktop/git-practice` 인지 확인하세요. 다르게 나오면 멈추고 `cd ~/Desktop` 줄에 에러가 났는지 보세요(바탕화면이 OneDrive 아래면 그 경로로 `cd`. 예: `cd ~/OneDrive/Desktop`, 이름에 띄어쓰기가 있으면 `cd ~/"OneDrive/바탕 화면"`). 이 경우 뒤의 `~/Desktop/git-practice` 는 내 경로로 바꿔 읽으세요. 엉뚱한 곳에 잘못 만든 `git-practice` 폴더는 지우세요.
2. GitHub 대신 쓸 빈 저장소 `github.git` 을 `--bare -b main` 으로 만드세요. (교안 [4] 의 `github/partner-a/team.git` 과 같은 역할)
3. 내 컴퓨터 대신 쓸 저장소 `me` 를 `git init me` 로 만들고 들어가세요.
4. 이 저장소에서만 쓸 이름 `me` 와 메일 `me@example.com` 을 정하세요. (`--global` 없이)
5. `README.md` 에 `# 센서 분석 팀` 한 줄을 쓰고 add·commit 하세요. (메시지 `first commit`)
   `#` 이 든 글은 꼭 따옴표 안에 씁니다: `echo "# 센서 분석 팀" > README.md`. 따옴표 없이 치면 `#` 부터 줄 끝(`> README.md` 까지)이 설명으로 처리돼 README.md 가 아예 만들어지지 않습니다.
6. 브랜치 이름을 main 으로 바꾸고 `git branch` 로 확인하세요.
7. `../github.git` 을 `origin` 으로 등록하고 main 을 올리세요. (`-u`)

-> 아래 화면처럼

**★ 예상:** `git commit` 화면의 대괄호 `[... (root-commit) ...]` 안 브랜치 이름은 master 일까요, main 일까요?

**힌트:** 교안 22 [4] · [5] 참고. 첫 브랜치 이름은 [5] 의 **주의** 문단(윈도우 설치 기본값)을 보고 예상하고, 이름을 바꾸는 명령도 [5] 에서 찾으세요. 주소 자리에는 GitHub 주소 대신 폴더 경로(`../github.git` = 한 칸 위 폴더의 github.git)를 씁니다.

**정답 명령**
```bash
cd ~/Desktop
mkdir -p git-practice
cd git-practice
pwd
git init --bare -b main github.git
git init me
cd me
git config user.name "me"
git config user.email "me@example.com"
echo "# 센서 분석 팀" > README.md
git add README.md
git commit -m "first commit"
git branch -M main
git branch
git remote add origin ../github.git
git push -u origin main
```

**해설:**
- 1번은 `cd ~/Desktop` 부터 합니다. VS Code 터미널은 수업 저장소에서 열리므로, 상대 경로로 바로 `mkdir` 하면 수업 저장소 안에 생깁니다. `pwd` 로 위치를 확인하는 습관을 들이세요.
- ★ 답: master. 윈도우 Git 을 설치 기본값으로 깔면 새 저장소가 master 로 시작합니다(2026-12-07 이 컴퓨터 시스템 설정 `init.defaultbranch=master` 확인). 그래서 커밋 줄은 `[master (root-commit) ...]` 이고, `git branch -M main` 뒤에야 `* main` 이 됩니다.
- `github.git` 은 `--bare` 라서 작업 파일 없이 기록만 담습니다. GitHub 서버 쪽 저장소 대역이라 이 폴더에서는 파일을 만들거나 커밋하지 않습니다. `-b main` 은 이 저장소의 기본 브랜치를 main 으로 정해서, [22-2] 에서 짝이 clone 하면 main 으로 받게 합니다.
- 왼쪽부터 읽으면 `git init --bare -b main github.git` = 저장소를 만들어라 / 기록만 담는 서버 모양으로 / 첫 브랜치는 main / 이 폴더 이름으로.
- `-u` 를 빼도 이번 push 는 됩니다. 다만 이어 두지 않아서, 다음에 `git push` 만 치면 `has no upstream branch` 로 멈춥니다. 여기 upstream 은 「-u 로 연결된 원격 브랜치」 라는 뜻으로, [22-8] 에서 원본에 붙이는 별명 upstream 과 다릅니다(교안 [9] 메모).
- 자주 하는 실수: `git config --global user.name "me"` 처럼 `--global` 을 붙이면 내 컴퓨터의 진짜 이름이 me 로 바뀝니다. 그랬다면 `git config --global user.name "원래 이름"` 으로 되돌립니다(메일도 같이).

**「이렇게 나오면 맞습니다」**
```text
$ pwd
/c/Users/(사용자 이름)/Desktop/git-practice
$ git init --bare -b main github.git
Initialized empty Git repository in ~/Desktop/git-practice/github.git/
$ git init me
Initialized empty Git repository in ~/Desktop/git-practice/me/.git/
$ git add README.md
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "first commit"
[master (root-commit) 014c3fc] first commit
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git branch
* main
$ git push -u origin main
To ../github.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```
- `git init me` 위에 `hint:` 줄 여러 개가 더 나오는 컴퓨터도 있습니다(교안 [5] 주의). 안내라서 괜찮습니다.

---

## [22-2] (2/8) 짝이 받고, 둘이 같은 main 에 올리기 -- push 거절 겪기

**쓰는 도구:** `git clone 주소 새폴더이름` · `git remote -v` · `git branch` · `echo "글" >> 파일` · `echo "글" > 파일` · `git push origin main` · `git pull --no-edit origin main` · `git log --oneline --graph -4`

짝(partner)이 팀 저장소를 받아 갑니다. 그다음 내가 먼저 올리고, 짝은 내 것을 받지 않은 채 올려 봅니다.

**주어진 것)** [22-1] 의 `github.git`(첫 커밋 하나) · `me` 폴더

**할 일)**
1. `git-practice` 폴더로 돌아가 `github.git` 을 `partner` 라는 폴더로 clone 하세요. `partner` 안에서 이름 `partner`, 메일 `partner@example.com` 을 정하세요. (`--global` 없이)
2. `partner` 에서 `git remote -v` 와 `git branch` 로 origin 주소와 브랜치 이름을 확인하세요.
3. `me` 로 가서 `README.md` 끝에 `회의: 매주 월요일` 을 **덧붙이고**(`>>`) add·commit(`회의 요일 적기`)·push 하세요.
4. `partner` 로 가서 (me 의 변경은 받지 않은 채) `todo.txt` 에 `할 일: 결측치 세기` 를 쓰고 add·commit(`할 일 추가`)·push 하세요.
5. 4번 화면을 읽고, 필요하면 더 쳐서 partner 의 「할 일 추가」 커밋이 github.git 에 올라갈 때까지 마무리하세요. (`git pull` 을 칠 일이 생기면 `--no-edit` 를 붙입니다. `fatal:` 이 나오면 교안 [7] 처럼 하되 `--global` 은 빼고 칩니다)
6. `git log --oneline --graph -4` 로 갈래 그림을 보세요.

-> 아래 화면처럼

**★ 예상:** partner 폴더의 브랜치 이름은 master 일까요, main 일까요? 4번의 push 는 될까요? 6번 그림에서 갈래 두 개는 어느 커밋에서 다시 만날까요?

**힌트:** 교안 22 [6] · [7] 참고.

**정답 명령**
```bash
cd ~/Desktop/git-practice
git clone github.git partner
cd partner
git config user.name "partner"
git config user.email "partner@example.com"
git remote -v
git branch
cd ../me
echo "회의: 매주 월요일" >> README.md
git add README.md
git commit -m "회의 요일 적기"
git push origin main
cd ../partner
echo "할 일: 결측치 세기" > todo.txt
git add todo.txt
git commit -m "할 일 추가"
git push origin main            # 거절됩니다 (실패 예시)
git pull --no-edit origin main
git push origin main
git log --oneline --graph -4
```

**해설:**
- ★ 답: main / 안 됩니다 / `first commit` 에서 갈라져 맨 위 `Merge branch 'main' of ...` 커밋에서 만납니다.
- 4번 push 는 `(fetch first)` 로 거절됩니다. 만약 pull 에서 `fatal: Need to specify how to reconcile divergent branches.` 가 나오면 `git config pull.rebase false`(`--global` 없이)를 치고 다시 pull 합니다(윈도우 Git 설치 기본값이면 안 나옴, 교안 [7] **주의**).
- clone 은 받아 온 저장소의 기본 브랜치(-b main)를 따라 main 으로 받습니다. `git init` 과 달리 `branch -M` 이 필요 없습니다.
- push 거절 `(fetch first)` 는 me 의 「회의 요일 적기」 를 partner 가 아직 안 받았기 때문입니다. partner 의 「할 일 추가」 커밋은 그대로 있고, pull(받기 + 합치기) 뒤 다시 push 하면 올라갑니다. 양쪽 다 새 커밋이 있어서 `Merge made by the 'ort' strategy.` 로 합친 커밋이 새로 생겼습니다.
- 화면 차이: me 의 push 는 `To ../github.git`, partner 는 `To ~/Desktop/git-practice/github.git` 입니다. me 는 origin 을 `../github.git` 으로 직접 적었고, clone 은 받아 온 곳을 전체 경로로 적어 두기 때문입니다. 같은 저장소입니다.
- 자주 하는 실수: `>>` 대신 `>` 로 쓰면 README.md 의 원래 줄이 지워지고 새 줄만 남습니다.

**「이렇게 나오면 맞습니다」**
```text
$ git clone github.git partner
Cloning into 'partner'...
done.
$ git remote -v
origin	~/Desktop/git-practice/github.git (fetch)
origin	~/Desktop/git-practice/github.git (push)
$ git branch
* main
$ git add README.md
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "회의 요일 적기"
[main 55287d4] 회의 요일 적기
 1 file changed, 1 insertion(+)
$ git push origin main
To ../github.git
   014c3fc..55287d4  main -> main
$ git add todo.txt
warning: in the working copy of 'todo.txt', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "할 일 추가"
[main 8bfbf12] 할 일 추가
 1 file changed, 1 insertion(+)
 create mode 100644 todo.txt
$ git push origin main
To ~/Desktop/git-practice/github.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '~/Desktop/git-practice/github.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
$ git pull --no-edit origin main
From ~/Desktop/git-practice/github
 * branch            main       -> FETCH_HEAD
   014c3fc..55287d4  main       -> origin/main
Merge made by the 'ort' strategy.
 README.md | 1 +
 1 file changed, 1 insertion(+)
$ git push origin main
To ~/Desktop/git-practice/github.git
   55287d4..aed7fca  main -> main
$ git log --oneline --graph -4
*   aed7fca (HEAD -> main, origin/main, origin/HEAD) Merge branch 'main' of ~/Desktop/git-practice/github
|\  
| * 55287d4 회의 요일 적기
* | 8bfbf12 할 일 추가
|/  
* 014c3fc first commit
```
- `(HEAD -> main, origin/main, origin/HEAD)` 같은 괄호 표시는 Git Bash 에 바로 칠 때 붙습니다(교안 [15] 화면과 같음).

---

## [22-3] (3/8) 내 브랜치 만들어 올리기

**쓰는 도구:** `git checkout -b 이름` · `git checkout 이름` · `git push -u origin 이름` · `ls`

짝은 main 을 건드리지 않고 자기 브랜치에서 자기소개 파일을 만들어 올립니다.

**주어진 것)** [22-2] 까지 한 `partner` 폴더

**할 일)**
1. `partner` 에서 `intro` 브랜치를 만들고 바로 옮겨 가세요.
2. `intro.txt` 에 `안녕하세요. 저는 partner 입니다.` 를 쓰고 add·commit(`partner 자기소개`) 하세요.
3. `intro` 브랜치를 올리세요. (`-u`)
4. main 으로 옮겨 가서 `ls` 로 파일 목록을 보고, 다시 `intro` 로 옮겨 가서 `ls` 를 보세요.

-> 아래 화면처럼

**★ 예상:** main 으로 돌아가 `ls` 하면 `intro.txt` 가 보일까요? 안 보인다면 지워진 걸까요?

**힌트:** 교안 22 [8] 과 그 아래 [초보 메모] 참고. ★ 의 답은 `ls` 로 직접 확인해 보세요.

**정답 명령**
```bash
cd ~/Desktop/git-practice/partner
git checkout -b intro
echo "안녕하세요. 저는 partner 입니다." > intro.txt
git add intro.txt
git commit -m "partner 자기소개"
git push -u origin intro
git checkout main
ls
git checkout intro
ls
```

**해설:**
- ★ 답: 안 보입니다. 지워진 게 아니라 intro 브랜치에만 있는 커밋이기 때문입니다. intro 로 돌아가면 다시 보입니다.
- `git checkout 브랜치` 는 옮겨 갈 때 폴더 안 파일도 그 브랜치 상태로 바꿔 놓습니다.
- 올린 건 main 이 아니라 intro 브랜치입니다. main 에 넣는 일은 PR(다음 문제)이 합니다.
- 자주 하는 실수: `git branch intro` 만 치고 옮겨 간 줄 알고 커밋하면 커밋이 main 에 쌓입니다. Git Bash 명령줄 앞의 `(intro)` 나 `git branch` 의 `*` 로 먼저 확인합니다.

**「이렇게 나오면 맞습니다」**
```text
$ git checkout -b intro
Switched to a new branch 'intro'
$ git add intro.txt
warning: in the working copy of 'intro.txt', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "partner 자기소개"
[intro 46b4173] partner 자기소개
 1 file changed, 1 insertion(+)
 create mode 100644 intro.txt
$ git push -u origin intro
To ~/Desktop/git-practice/github.git
 * [new branch]      intro -> intro
branch 'intro' set up to track 'origin/intro'.
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ ls
README.md  todo.txt
$ git checkout intro
Switched to branch 'intro'
Your branch is up to date with 'origin/intro'.
$ ls
README.md  intro.txt  todo.txt
```
- `ls` 는 파일 이름을 한 줄에 나란히 찍습니다. 창이 좁으면 여러 줄로 나뉠 수 있습니다. 이름이 같으면 맞습니다.

---

## [22-4] (4/8) PR 합치기 흉내 -- 받는 쪽(me)

**쓰는 도구:** `git pull --no-edit origin main` · `git fetch origin` · `git branch -a` · `git merge --no-ff origin/브랜치 -m "메시지"` · `git push origin main` · `git push origin -d 브랜치`

진짜 GitHub 이라면 짝이 PR 을 열고, 내가 웹에서 **Merge pull request -> Confirm merge -> Delete branch** 를 누를 차례입니다. 그 세 번의 클릭을 명령으로 대신합니다.

**주어진 것)** [22-2] 까지 한 `me` 폴더 · GitHub 대역에 올라온 `intro` 브랜치

**할 일)**
1. `me` 로 가서, 먼저 GitHub 대역의 main 을 받아 따라잡으세요. (`--no-edit`)
2. `git fetch origin` 으로 짝 브랜치의 원격 브랜치 표시를 받아 오고, `git branch -a` 로 확인하세요.
3. `origin/intro` 를 main 에 `--no-ff` 로 합치세요. (메시지 `Merge pull request #1 from intro`)
4. 합친 main 을 올리고, GitHub 대역의 `intro` 브랜치를 지우세요(Delete branch 대신).
5. `ls` 로 `intro.txt` 가 main 에 들어왔는지 보세요.

-> 아래 화면처럼

**★ 예상:** 2번 `git branch -a` 에서 intro 는 내 브랜치(앞에 아무것도 없음)로 보일까요, `remotes/origin/intro` 로만 보일까요? 1번 pull 은 Fast-forward 일까요?

**힌트:** 교안 22 [11] 의 [연습 무대] 블록과 그 위 ★ Insight, [14] 의 Fast-forward [초보 메모] 참고.

**정답 명령**
```bash
cd ~/Desktop/git-practice/me
git pull --no-edit origin main
git fetch origin
git branch -a
git merge --no-ff origin/intro -m "Merge pull request #1 from intro"
git push origin main
git push origin -d intro
ls
```

**해설:**
- ★ 답: `remotes/origin/intro` 로만 보입니다. me 는 intro 를 만든 적이 없고, fetch 로 짝 브랜치의 원격 브랜치 표시(`origin/intro`)만 받아 왔습니다. 그래서 합칠 때도 `origin/intro` 라고 씁니다. / 1번 pull 은 Fast-forward 입니다. me 의 main 에는 [22-2] 뒤 새 커밋이 없어서 이름표만 앞으로 옮겼습니다.
- `--no-ff` 는 Fast-forward 로 끝낼 수 있어도 합친 커밋을 꼭 하나 만듭니다. GitHub 의 기본 Merge pull request 버튼이 이 방식으로 합칩니다(출처: GitHub Docs "About pull request merges", https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges).
- `git push origin -d intro` 가 웹의 Delete branch 버튼 대신입니다. 다음 문제에서 짝이 같은 명령을 치면 그래서 에러가 납니다.
- 자주 하는 실수: `git merge intro` 처럼 `origin/` 을 빼면 `merge: intro - not something we can merge` 와 함께 `Did you mean this? origin/intro` 가 나오고 멈춥니다(2026-12-07 직접 확인).

**「이렇게 나오면 맞습니다」**
```text
$ git pull --no-edit origin main
From ../github
 * branch            main       -> FETCH_HEAD
   55287d4..aed7fca  main       -> origin/main
Updating 55287d4..aed7fca
Fast-forward
 todo.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 todo.txt
$ git fetch origin
From ../github
 * [new branch]      intro      -> origin/intro
$ git branch -a
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/intro
  remotes/origin/main
$ git merge --no-ff origin/intro -m "Merge pull request #1 from intro"
Merge made by the 'ort' strategy.
 intro.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 intro.txt
$ git push origin main
To ../github.git
   aed7fca..4847bc6  main -> main
$ git push origin -d intro
To ../github.git
 - [deleted]         intro
$ ls
README.md  intro.txt  todo.txt
```

---

## [22-5] (5/8) PR 뒤 정리 -- 보낸 쪽(partner)

**쓰는 도구:** `git checkout main` · `git pull origin main` · `git branch -a` · `git branch -d 브랜치` · `git push origin -d 브랜치` · `git fetch -p origin`

내 PR 이 합쳐졌습니다. 짝(partner)의 컴퓨터는 아직 그 사실을 모릅니다. 받아 오고, 다 쓴 브랜치를 세 군데에서 정리합니다.

**주어진 것)** [22-3] 까지 한 `partner` 폴더(지금 `intro` 브랜치에 있음)

**할 일)**
1. `partner` 로 가서 main 으로 옮겨 가세요. 화면의 `up to date` 문장을 눈여겨보세요.
2. main 을 pull 하고 `git branch -a` 로 브랜치가 어디에 남았는지 보세요.
3. 내 컴퓨터의 `intro` 를 지우세요.
4. GitHub 대역의 `intro` 도 지워 보세요. (이미 [22-4] 에서 지워서 에러가 나는 것이 맞습니다)
5. 사라진 브랜치의 원격 브랜치 표시를 정리하고 `git branch -a` 로 다시 보세요.

-> 아래 화면처럼

**★ 예상:** 1번이 `up to date` 라고 하는데, 2번 pull 에서 새로 들어오는 파일이 있을까요? 2번 `git branch -a` 에서 intro 는 몇 군데에 보일까요?

**힌트:** 교안 22 [12] 와 그 [초보 메모] 참고. 지우기 명령 세 개는 교재에서 복사하지 말고 직접 치세요([13]).

**정답 명령**
```bash
cd ~/Desktop/git-practice/partner
git checkout main
git pull origin main
git branch -a
git branch -d intro
git push origin -d intro        # 이미 지워서 에러 (실패 예시)
git fetch -p origin
git branch -a
```

**해설:**
- ★ 답: 있습니다(`intro.txt`). `up to date` 는 「내 컴퓨터의 원격 브랜치 표시(origin/main)와 같다」 는 뜻이지 GitHub 대역의 지금 상태가 아닙니다. / 2번에서 intro 는 두 군데에 보입니다. 내 브랜치 `intro` 와 원격 브랜치 표시 `remotes/origin/intro`. 셋째 자리인 GitHub 대역에서는 [22-4] 에서 이미 지워졌습니다.
- `git branch -d intro` 는 intro 가 이미 합쳐졌으니 지워 줍니다. 안 합쳐진 브랜치였다면 거절합니다.
- `remote ref does not exist` 는 교안 [12] 와 같은 에러입니다. `git fetch -p origin` 의 `- [deleted] (none) -> origin/intro` 가 원격 브랜치 표시를 정리한 줄입니다(커밋은 안 지워짐).
- 자주 하는 실수: 1번 `up to date` 를 믿고 pull 을 건너뛰는 것. 그러면 내 main 에는 합쳐진 파일이 없는 채로 다음 작업을 시작합니다.

**「이렇게 나오면 맞습니다」**
```text
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git pull origin main
From ~/Desktop/git-practice/github
 * branch            main       -> FETCH_HEAD
   aed7fca..4847bc6  main       -> origin/main
Updating aed7fca..4847bc6
Fast-forward
 intro.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 intro.txt
$ git branch -a
  intro
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/intro
  remotes/origin/main
$ git branch -d intro
Deleted branch intro (was 46b4173).
$ git push origin -d intro
error: unable to delete 'intro': remote ref does not exist
error: failed to push some refs to '~/Desktop/git-practice/github.git'
$ git fetch -p origin
From ~/Desktop/git-practice/github
 - [deleted]         (none)     -> origin/intro
$ git branch -a
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
```

---

## [22-6] (6/8) 같은 줄을 다르게 고쳐 충돌 만들기

**쓰는 도구:** `printf '줄\n줄\n' > 파일` · `git branch 이름` · `git checkout 이름` · `git merge 브랜치` · `cat 파일` · `git status` · `git merge --abort` · `git status --short`

결측치 처리 방법을 두고 두 갈래가 생겼습니다. mean 브랜치는 「평균으로 채움」, median 브랜치는 「중앙값으로 채움」 으로 **같은 줄을 다르게** 고칩니다. (교안 [14] 는 줄을 덧붙여 충돌을 냈고, 여기서는 이미 있는 줄을 고쳐서 냅니다)

**주어진 것)** [22-4] 까지 한 `me` 폴더(main)

**할 일)**
1. `me` 에서 main 을 pull 한 뒤, `report.txt` 를 아래 세 줄로 만들어 add·commit(`report 추가`) 하세요.
   `printf '분석 순서\n\n결측치 처리: 아직 안 정함\n' > report.txt`
2. main 에서 `mean`, `median` 두 브랜치를 만드세요. (만들기만, 옮겨 가지 않음)
3. `mean` 으로 옮겨 가서 셋째 줄을 `결측치 처리: 평균으로 채움` 으로 바꾸고 add·commit(`mean: 평균으로`), main 으로 돌아와 mean 을 합치세요.
4. `median` 으로 옮겨 가서 `cat report.txt` 로 내용을 본 뒤, 셋째 줄을 `결측치 처리: 중앙값으로 채움` 으로 바꾸고 add·commit(`median: 중앙값으로`) 하세요.
5. main 으로 돌아와 median 을 합치고, `git status` 와 `cat report.txt` 로 충돌을 보세요.
6. `git merge --abort` 로 합치기 전으로 되돌리고, `git status --short` 와 `cat report.txt` 로 되돌아갔는지 확인하세요.

-> 아래 화면처럼

**★ 예상:** 3번 mean 합치기는 Fast-forward 일까요? 5번 충돌 표시에서 위 칸은 평균일까요, 중앙값일까요? 6번 뒤 report.txt 셋째 줄은 무엇일까요?

**힌트:** 교안 22 [14] · [15] 참고.

**정답 명령**
```bash
cd ~/Desktop/git-practice/me
git pull origin main
printf '분석 순서\n\n결측치 처리: 아직 안 정함\n' > report.txt
git add report.txt
git commit -m "report 추가"
git branch mean
git branch median
git checkout mean
printf '분석 순서\n\n결측치 처리: 평균으로 채움\n' > report.txt
git add report.txt
git commit -m "mean: 평균으로"
git checkout main
git merge mean
git checkout median
cat report.txt
printf '분석 순서\n\n결측치 처리: 중앙값으로 채움\n' > report.txt
git add report.txt
git commit -m "median: 중앙값으로"
git checkout main
git merge median                # 충돌로 멈춥니다 (실패 예시)
git status
cat report.txt
git merge --abort
git status --short
cat report.txt
```

**해설:**
- ★ 답: mean 합치기는 Fast-forward 입니다(main 은 그사이 새 커밋이 없음). / 위 칸은 평균입니다. 지금 서 있는 main 에 mean 이 이미 들어와 있기 때문입니다. / abort 뒤 셋째 줄은 `결측치 처리: 평균으로 채움` 입니다(mean 을 합친 상태, 즉 merge median 을 치기 직전으로 돌아감).
- median 은 mean 을 합치기 **전에** 만든 브랜치라서 `cat` 에 「아직 안 정함」 이 보입니다(교안 [14] 의 cat 과 같은 이유).
- 같은 줄을 양쪽이 다르게 고쳐서 git 이 혼자 못 정했습니다. 줄을 덧붙인 교안 [14] 와 달리, 여기서는 고친 한 줄끼리 맞붙었습니다.
- `Your branch is ahead of 'origin/main' by 2 commits.` 는 내 컴퓨터에 아직 안 올린 커밋이 2개(report 추가, mean) 있다는 안내입니다. 에러가 아닙니다.

**「이렇게 나오면 맞습니다」**
```text
$ git pull origin main
From ../github
 * branch            main       -> FETCH_HEAD
Already up to date.
$ git add report.txt
warning: in the working copy of 'report.txt', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "report 추가"
[main e9e0f42] report 추가
 1 file changed, 3 insertions(+)
 create mode 100644 report.txt
$ git checkout mean
Switched to branch 'mean'
$ git add report.txt
warning: in the working copy of 'report.txt', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "mean: 평균으로"
[mean c3dc9a5] mean: 평균으로
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
$ git merge mean
Updating e9e0f42..c3dc9a5
Fast-forward
 report.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git checkout median
Switched to branch 'median'
$ cat report.txt
분석 순서

결측치 처리: 아직 안 정함
$ git add report.txt
warning: in the working copy of 'report.txt', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "median: 중앙값으로"
[median ef24013] median: 중앙값으로
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 2 commits.
  (use "git push" to publish your local commits)
$ git merge median
Auto-merging report.txt
CONFLICT (content): Merge conflict in report.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git status
On branch main
Your branch is ahead of 'origin/main' by 2 commits.
  (use "git push" to publish your local commits)

You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   report.txt

no changes added to commit (use "git add" and/or "git commit -a")
$ cat report.txt
분석 순서

<<<<<<< HEAD
결측치 처리: 평균으로 채움
=======
결측치 처리: 중앙값으로 채움
>>>>>>> median
$ git merge --abort
$ git status --short
$ cat report.txt
분석 순서

결측치 처리: 평균으로 채움
```
- `git merge --abort` 와 그 뒤 `git status --short` 는 아무것도 찍지 않습니다. 찍을 게 없다 = 바뀐 파일이 없다 = 합치기 전으로 깨끗이 돌아갔다는 뜻입니다.

---

## [22-7] (7/8) 충돌 풀기 -- 한쪽만 고르기

**쓰는 도구:** `git merge 브랜치` · VS Code 의 **Accept Incoming Change** (또는 `printf ... > 파일`) · `cat 파일` · `git add` · `git commit -m` · `git log --oneline --graph -4` · `git push origin main` · `git branch -d 이름 이름`

팀이 「빈 칸은 중앙값으로 채운다」 로 정했습니다. 충돌을 다시 내고, 이번에는 중앙값 쪽만 남겨 풉니다. (교안 [15] 는 둘 다 남겼고, 여기서는 하나만 고릅니다)

**주어진 것)** [22-6] 까지 한 `me` 폴더(main, 합치기 전 상태)

**할 일)**
1. main 에서 median 을 다시 합쳐 충돌을 내세요.
2. `report.txt` 에서 표시 줄 세 개와 평균 줄을 지워 `결측치 처리: 중앙값으로 채움` 만 남기세요. (VS Code 로 열어 Accept Incoming Change 를 눌러도 되고, `printf` 로 세 줄을 다시 써도 됩니다)
3. `cat report.txt` 로 표시 줄이 하나도 안 남았는지 확인하세요.
4. add·commit(`mean 과 median 충돌 해결: 중앙값으로`) 하고 `git log --oneline --graph -4` 로 갈래 그림을 보세요.
5. main 을 올리고, 다 쓴 `mean`·`median` 브랜치를 한 줄로 지운 뒤 `git branch` 로 확인하세요.

-> 아래 화면처럼

**★ 예상:** 4번 그림에서 mean 과 median 두 갈래는 어디서 갈라지고 어디서 만날까요? 5번 `git branch -d` 는 두 브랜치를 다 지워 줄까요, 거절할까요?

**힌트:** 교안 22 [15] 와 그 [초보 메모]·[이럴 때 쓴다] 참고. 푸는 법은 ① 남길 내용 정하기 ② 표시 줄 세 개 지우기 ③ add·commit. 표시 줄이 남아도 git 은 막지 않습니다. 5번 `git branch -d` 가 지워 줄지는 [12] 의 소문자 `-d` [초보 메모] 참고.

**정답 명령**
```bash
cd ~/Desktop/git-practice/me
git merge median                # 다시 충돌 (실패 예시)
printf '분석 순서\n\n결측치 처리: 중앙값으로 채움\n' > report.txt    # 또는 VS Code 에서 Accept Incoming Change 를 누르고 저장
cat report.txt
git add report.txt
git commit -m "mean 과 median 충돌 해결: 중앙값으로"
git log --oneline --graph -4
git push origin main
git branch -d mean median
git branch
```

**해설:**
- ★ 답: `report 추가` 에서 갈라져 맨 위 해결 커밋에서 만납니다. / 둘 다 지워 줍니다. 해결 커밋으로 mean·median 이 모두 main 에 합쳐졌기 때문입니다.
- Accept Incoming Change = 들어오는 쪽(median)만 남기기, Accept Current Change = 지금 브랜치(main) 쪽만 남기기입니다. 어느 쪽을 남길지는 git 이 아니라 팀이 정합니다.
- 해결 커밋 줄 아래에 `1 file changed` 같은 요약이 없는 것은 정상입니다. 교안 [15] 화면도 같습니다.
- 자주 하는 실수: 표시 줄을 남긴 채 add·commit 하는 것. git 은 막지 않고 `<<<<<<<` 줄까지 그대로 저장합니다(2026-12-07 직접 확인). 그래서 3번에서 `cat` 으로 먼저 봅니다.

**「이렇게 나오면 맞습니다」**
```text
$ git merge median
Auto-merging report.txt
CONFLICT (content): Merge conflict in report.txt
Automatic merge failed; fix conflicts and then commit the result.
$ cat report.txt
분석 순서

결측치 처리: 중앙값으로 채움
$ git add report.txt
warning: in the working copy of 'report.txt', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "mean 과 median 충돌 해결: 중앙값으로"
[main ca746f1] mean 과 median 충돌 해결: 중앙값으로
$ git log --oneline --graph -4
*   ca746f1 (HEAD -> main) mean 과 median 충돌 해결: 중앙값으로
|\  
| * ef24013 (median) median: 중앙값으로
* | c3dc9a5 (mean) mean: 평균으로
|/  
* e9e0f42 report 추가
$ git push origin main
To ../github.git
   4847bc6..ca746f1  main -> main
$ git branch -d mean median
Deleted branch mean (was c3dc9a5).
Deleted branch median (was ef24013).
$ git branch
* main
```
- `$ cat report.txt` 는 2번에서 파일을 고친 **뒤에** 친 화면입니다. VS Code 로 고쳤으면 `warning` 줄이 안 나올 수 있습니다.
- `(HEAD -> main)`·`(median)`·`(mean)` 괄호 표시는 Git Bash 에 바로 칠 때 붙습니다.

---

## [22-8] (8/8) Fork 하고 원본 따라잡기 (Sync fork)

**쓰는 도구:** `git clone --bare 원본 복사본.git` · `git clone 주소 새폴더이름` · `git remote -v` · `git remote add upstream 주소` · `git fetch upstream` · `git merge upstream/main` · `git push origin main` · `git log --oneline -1`

짝이 팀 저장소를 자기 계정으로 Fork 했습니다. 그 뒤 원본에 새 커밋이 생겼는데, 복사본은 저절로 따라오지 않습니다. 명령으로 따라잡습니다.

**주어진 것)** [22-7] 까지 한 `github.git`(원본 대역) · `me` 폴더

**할 일)**
1. `git-practice` 폴더에서 `github.git` 을 `fork.git` 으로 `--bare` clone 하세요. (웹의 **Fork** 버튼 대신입니다)
2. `fork.git` 을 `my-fork` 폴더로 clone 하고, `git remote -v` 로 origin 이 어디인지 보세요.
3. `me` 로 가서 `README.md` 끝에 `마감: 금요일` 을 덧붙여 add·commit(`마감 적기`)·push 하세요. (원본에 새 커밋)
4. `my-fork` 로 가서 `git log --oneline -1` 로 마지막 커밋을 보세요.
5. 원본(`../github.git`)을 `upstream` 이라는 이름으로 등록하고 `git remote -v` 로 보세요.
6. upstream 에서 받아 내 main 에 합치고, 내 복사본(origin)에 올리세요.
7. `git log --oneline -1` 과 `cat README.md` 로 따라잡았는지 확인하세요.

-> 아래 화면처럼

**★ 예상:** 2번의 origin 은 `github.git` 일까요, `fork.git` 일까요? 4번 마지막 커밋은 「마감 적기」 일까요? 6번 합치기는 Fast-forward 일까요?

**힌트:** 교안 22 [9] 의 표와 [초보 메모], [17] · [18] 참고.

**정답 명령**
```bash
cd ~/Desktop/git-practice
git clone --bare github.git fork.git        # 웹의 Fork 버튼 대신
git clone fork.git my-fork
cd my-fork
git remote -v
cd ../me
echo "마감: 금요일" >> README.md
git add README.md
git commit -m "마감 적기"
git push origin main
cd ../my-fork
git log --oneline -1
git remote add upstream ../github.git
git remote -v
git fetch upstream
git merge upstream/main
git push origin main
git log --oneline -1
cat README.md
```

**해설:**
- ★ 답: `fork.git` 입니다(clone 해 온 곳 = 내 복사본). / 아니요. 4번의 마지막 커밋은 그대로 「충돌 해결」 입니다. 복사본은 원본을 저절로 따라가지 않습니다. / Fast-forward 입니다(복사본에 새 커밋이 없음).
- upstream 등록 -> fetch -> merge -> push origin 은 GitHub 웹의 Sync fork 버튼과 같은 결과입니다(교안 [18]).
- 마지막 log 괄호에서 `upstream/main` 과 `origin/main` 이 같은 커밋을 가리킵니다. 원본·복사본·내 컴퓨터가 모두 같아졌다는 뜻입니다. `upstream/HEAD`·`origin/HEAD` 는 git 판에 따라 안 보일 수 있습니다(이 화면은 2.56.0).
- 자주 하는 실수: my-fork 에서 `git push upstream main` 으로 원본에 바로 올리는 것. 진짜 GitHub 에서는 원본에 push 권한이 없어 거절되고, 원본에는 PR 로 보냅니다. 연습 폴더는 권한 검사가 없어 올라가 버리니 치지 않습니다.

**「이렇게 나오면 맞습니다」**
```text
$ git clone --bare github.git fork.git
Cloning into bare repository 'fork.git'...
done.
$ git clone fork.git my-fork
Cloning into 'my-fork'...
done.
$ git remote -v
origin	~/Desktop/git-practice/fork.git (fetch)
origin	~/Desktop/git-practice/fork.git (push)
$ git add README.md
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "마감 적기"
[main 4243a26] 마감 적기
 1 file changed, 1 insertion(+)
$ git push origin main
To ../github.git
   ca746f1..4243a26  main -> main
$ git log --oneline -1
ca746f1 (HEAD -> main, origin/main, origin/HEAD) mean 과 median 충돌 해결: 중앙값으로
$ git remote -v
origin	~/Desktop/git-practice/fork.git (fetch)
origin	~/Desktop/git-practice/fork.git (push)
upstream	../github.git (fetch)
upstream	../github.git (push)
$ git fetch upstream
From ../github
 * [new branch]      main       -> upstream/main
$ git merge upstream/main
Updating ca746f1..4243a26
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
$ git push origin main
To ~/Desktop/git-practice/fork.git
   ca746f1..4243a26  main -> main
$ git log --oneline -1
4243a26 (HEAD -> main, upstream/main, upstream/HEAD, origin/main, origin/HEAD) 마감 적기
$ cat README.md
# 센서 분석 팀
회의: 매주 월요일
마감: 금요일
```

---

다 끝났으면 파일 탐색기에서 바탕화면의 `git-practice` 폴더를 통째로 지우세요. 진짜 GitHub 과 이 수업 저장소에는 아무 영향이 없습니다.
