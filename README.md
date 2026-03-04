# kolektisto

Simple tool to recursively collect the contents of text files into one file.


## Install:
```
pipx install .
```


## Use:
```
kollektisto /path/ --depth 4 --ext .py .yaml --exclude tmp --output output.txt
```
or just
```
kollektisto /path/
```

Check DEFAULTS section.


## Defaults:

```
DEPTH = 10
EXT = [".py", ".ini", ".yaml"]
OUTPUT = "output.txt"
```
