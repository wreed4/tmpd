<p align="center">
  <img src="assets/logo.svg" alt="tmpd" width="480">
</p>

<p align="center">
  <b>A throwaway shell. Make a mess — it's gone when you exit.</b>
</p>

<p align="center">
  <img alt="python" src="https://img.shields.io/badge/python-3.9%2B-3776ab?logo=python&logoColor=white">
  <img alt="install with uv" src="https://img.shields.io/badge/install-uv-de5fe9?logo=uv&logoColor=white">
  <img alt="shell" src="https://img.shields.io/badge/shell-bash-4eaa25?logo=gnubash&logoColor=white">
</p>

---

`tmpd` drops you into a **bash shell inside a fresh temporary directory**. When the shell exits, the directory and everything in it is **deleted**.

Perfect for cloning a repo to poke at it, testing an install script, unpacking a mystery tarball, or any "I just need a scratch space" moment.

## ⚡ Quick start

```sh
$ tmpd
$ pwd
/tmp/tmpd_k3j9x2ab
$ git clone https://github.com/some/repo && cd repo && make
$ exit
# 💨 /tmp/tmpd_k3j9x2ab is gone
```

Or run a single command and clean up automatically:

```sh
tmpd -c 'git clone ... && make'
```

Try it without installing:

```sh
uvx --from git+https://github.com/wreed4/tmpd tmpd
```

## 📦 Install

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

## 🛠 Usage

| Command | What it does |
| --- | --- |
| `tmpd` | Interactive bash in a fresh temp dir |
| `tmpd -c '<cmd>'` | Run `<cmd>` in a fresh temp dir, then clean up |

---

<p align="center"><sub>leave no trace.</sub></p>
