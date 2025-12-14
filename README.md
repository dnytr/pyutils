## which_path.py
Try to behave like `command -v` from bash or `which` in pure python


Usualy in bash `command -v` is used to check if a command is installed:

```bash
if command -v git >/dev/null 2>&1; then
```