# api-db 检查说明

在仓库根目录使用 Python 3 运行以下命令。

```sh
python3 -B tools/check.py quick
python3 -B tools/check.py full
```

安装 `protoc` 并确保它在 PATH 中。两种模式都会编译全部协议描述符，不生成源码。编译通过后仍须核对兼容性，保留已发布字段的编号，删除字段时用 `reserved` 保留编号和名称。

DevNorm 命令见 `.devnorm/config.json`。可选的 `.githooks/pre-commit` 只检查暂存快照，执行 `quick`。先检查 `git config --get core.hooksPath` 和现有钩子，确认没有冲突后可用 `git config --local core.hooksPath .githooks` 启用。
