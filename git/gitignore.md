## syntax

- /build build 目录
- build/ 所有位置的 build 目录
- `* ? [] !`

## git rm

```bash
git rm file.txt 文件从 git 分支删除 硬盘上也会消失
git rm --cached file.txt git 不在跟踪该文件，硬盘不会删除
```

### gitignore 添加条目流程

```bash
add entry in gitignore
git commit -am "commit everything first!"
git rm -r --cached .  // 这里会从 git 仓库中清除所有文件，而不是从硬盘上删除文件
git add .   // 这里又将所有文件添加进 git 仓库，同时. gitignore 规则会生效
git commit -m "fixed untracked files"
```
