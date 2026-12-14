# tmpd

Run a bash shell in a temporary directory that is removed when the shell exits.

## Install

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv tool install git+https://github.com/wreed4/tmpd
```

Pin a branch, tag, or commit with `@`:

```sh
uv tool install git+https://github.com/wreed4/tmpd@master
```

Upgrade or uninstall:

```sh
uv tool upgrade tmpd
uv tool uninstall tmpd
```

## Usage

```sh
tmpd                  # interactive bash in a fresh temp dir
tmpd -c 'git clone ... && make'   # run a command there, then clean up
```

Run without installing:

```sh
uvx --from git+https://github.com/wreed4/tmpd tmpd
```
