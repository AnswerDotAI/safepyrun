# Release notes

<!-- do not remove -->

## 0.2.15

### Bug Fixes

- Preserve original source and line numbers when executing Python blocks ([#80](https://github.com/AnswerDotAI/safepyrun/pull/80)), thanks to [@jph00](https://github.com/jph00)


## 0.2.14

### Bug Fixes

- Match native call permissions against the reported module and qualified name ([#79](https://github.com/AnswerDotAI/safepyrun/pull/79)), thanks to [@jph00](https://github.com/jph00)


## 0.2.13

### Breaking Changes

- Fix each guard's policy at construction ([#78](https://github.com/AnswerDotAI/safepyrun/pull/78)), thanks to [@jph00](https://github.com/jph00)


## 0.2.12

### New Features

- Add PythonGuard with policy rollback, register ip.`exec_guard` in IPython extension, require Python 3.12+ ([#77](https://github.com/AnswerDotAI/safepyrun/issues/77))


## 0.2.11

### New Features

- Allow function/class defs and allow() registrations by default; stop freezing `__pytools__` and drop background task waiting ([#76](https://github.com/AnswerDotAI/safepyrun/issues/76))


## 0.2.10

### New Features

- Rename injected python helper to py in IPython extension and noexport set ([#75](https://github.com/AnswerDotAI/safepyrun/issues/75))


## 0.2.9

### New Features

- Auto-create user config with `default_ok_dests`, honor `ok_dests`=None for unrestricted writes, and ban submodules of banned imports ([#74](https://github.com/AnswerDotAI/safepyrun/issues/74))


## 0.2.8

### New Features

- Set `input` from builtins ([#73](https://github.com/AnswerDotAI/safepyrun/issues/73))


## 0.2.7

### New Features

- Remove blanket matplotlib.* and pandas.* trust from allow_ helpers ([#70](https://github.com/AnswerDotAI/safepyrun/issues/70))
- explain allow ([#52](https://github.com/AnswerDotAI/safepyrun/pull/52)), thanks to [@RensDimmendaal](https://github.com/RensDimmendaal)

### Bugs Squashed

- Avoid the CPython monitoring crash in the pandas lesson ([#72](https://github.com/AnswerDotAI/safepyrun/pull/72)), thanks to [@jph00](https://github.com/jph00)


## 0.2.6

### New Features

- Add yolo mode to RunPython to bypass sandbox auditing, and use IPython cell transforms before AST checks ([#69](https://github.com/AnswerDotAI/safepyrun/issues/69))


## 0.2.5

### New Features

- Skip AST user-code checks when stripped code fails to parse, and skip over magics when possible ([#68](https://github.com/AnswerDotAI/safepyrun/issues/68))


## 0.2.4

### New Features

- Honor allow registrations for native extension methods ([#66](https://github.com/AnswerDotAI/safepyrun/issues/66))

### Bugs Squashed

- Fix haskey check in half built objs ([#65](https://github.com/AnswerDotAI/safepyrun/pull/65)), thanks to [@KeremTurgutlu](https://github.com/KeremTurgutlu)
- Make `AllowPolicy` check additive ([#64](https://github.com/AnswerDotAI/safepyrun/pull/64)), thanks to [@KeremTurgutlu](https://github.com/KeremTurgutlu)

## 0.2.3

### New Features

- add instance-keyed allow(), `set_data`(), and policy tamper detection ([#63](https://github.com/AnswerDotAI/safepyrun/issues/63))


## 0.2.2

### New Features

- Revert generator scope workaround ([#61](https://github.com/AnswerDotAI/safepyrun/issues/61))


## 0.2.1

### New Features

- Improve `_find_frame_dict` fallback logic to prefer `__main__` and use safe .get() in `find_var` ([#60](https://github.com/AnswerDotAI/safepyrun/issues/60))


## 0.2.0

### Breaking Changes

- Switch name from `pyrun` to `python` ([#58](https://github.com/AnswerDotAI/safepyrun/issues/58))

### New Features

- Remove pytools from live policy check ([#59](https://github.com/AnswerDotAI/safepyrun/issues/59))
- Add support for pandas and for opt-out policies with module and class soft allows ([#57](https://github.com/AnswerDotAI/safepyrun/issues/57))
- Prevent AI code from shadowing host helpers or mutating sandbox policy mid-call ([#56](https://github.com/AnswerDotAI/safepyrun/issues/56))
- Await background tasks in `_run_python` and surface their failures ([#54](https://github.com/AnswerDotAI/safepyrun/issues/54))
- Add `allow_imports` ([#53](https://github.com/AnswerDotAI/safepyrun/issues/53))


## 0.1.4

### New Features

- Refactor `before_deny` to use DenyInfo/CallInfo with tracked + frame calls ([#50](https://github.com/AnswerDotAI/safepyrun/issues/50))
- Add `pre_deny` hook and custom data passthrough to RunPython; unwrap wrapped PermissionErrors ([#49](https://github.com/AnswerDotAI/safepyrun/issues/49))
- Add AST-based user code checks to RunPython (ban imports, defs, exec/eval/compile, importlib) ([#48](https://github.com/AnswerDotAI/safepyrun/issues/48))


## 0.1.2

### Bugs Squashed

- fix ns bug in init of RunPython ([#47](https://github.com/AnswerDotAI/safepyrun/pull/47)), thanks to [@vacmar01](https://github.com/vacmar01)
- fixed generators issue ([#45](https://github.com/AnswerDotAI/safepyrun/pull/45)), thanks to [@kafkasl](https://github.com/kafkasl)


## 0.1.1

### New Features

- Allow rpds ([#44](https://github.com/AnswerDotAI/safepyrun/issues/44))


## 0.1.0

### Breaking Changes

- Make audit hook system the default backend ([#42](https://github.com/AnswerDotAI/safepyrun/issues/42))

### New Features

- Use `get_ipython` where available ([#43](https://github.com/AnswerDotAI/safepyrun/issues/43))
- Replace RestrictedPython in audit.py with fastaudit-based hooks, configurable `mon_disable_policy`, and split legacy RestrictedPython implementation into new safer.py module ([#41](https://github.com/AnswerDotAI/safepyrun/issues/41))
- Add `httpx.Response` ([#36](https://github.com/AnswerDotAI/safepyrun/issues/36))

### Bugs Squashed

- Fix from x import y ([#34](https://github.com/AnswerDotAI/safepyrun/pull/34)), thanks to [@PiotrCzapla](https://github.com/PiotrCzapla)


## 0.0.26

### New Features

- allow annotation assignment ([#35](https://github.com/AnswerDotAI/safepyrun/pull/35)), thanks to [@ncoop57](https://github.com/ncoop57)
- Add CLI entry point for safepyrun ([#27](https://github.com/AnswerDotAI/safepyrun/pull/27)), thanks to [@ncoop57](https://github.com/ncoop57)
- Show source code for line causing an exception. ([#28](https://github.com/AnswerDotAI/safepyrun/pull/28)), thanks to [@PiotrCzapla](https://github.com/PiotrCzapla)

### Bugs Squashed

- Fix imports to use explicit module path ([#26](https://github.com/AnswerDotAI/safepyrun/pull/26)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.0.25

### New Features

- Add `_SafeTypeMeta` and `_safe_type` class with proper isinstance support, and expose `__class__` on `_ReadOnlyCallable` ([#31](https://github.com/AnswerDotAI/safepyrun/issues/31))


## 0.0.24

### New Features

- Add CLI ([#30](https://github.com/AnswerDotAI/safepyrun/issues/30))
- Add bound method support to `_callable_ok` ([#29](https://github.com/AnswerDotAI/safepyrun/issues/29))

### Bugs Squashed

- Show source code for line causing an exception. ([#28](https://github.com/AnswerDotAI/safepyrun/pull/28)), thanks to [@PiotrCzapla](https://github.com/PiotrCzapla)


## 0.0.23

### New Features

- Add `_ReadOnlyCallable`, add `should_export` logic, improve error messages with allow() hints, and add `any`/`all` builtins ([#25](https://github.com/AnswerDotAI/safepyrun/issues/25))
- allow all of `json` ([#24](https://github.com/AnswerDotAI/safepyrun/issues/24))


## 0.0.21

### New Features

- Use `pyskills` ([#23](https://github.com/AnswerDotAI/safepyrun/issues/23))


## 0.0.20

### New Features

- Add `write_policy` param to allow() ([#22](https://github.com/AnswerDotAI/safepyrun/issues/22))


## 0.0.19

### New Features

- Unify `__pytools__`, `__pytools_cls__`, `__pytools_write__` into single defaultdict; use `__call__` instead of .check() on WritePolicy ([#21](https://github.com/AnswerDotAI/safepyrun/issues/21))


## 0.0.18

### New Features

- Add `_WriteGuard` proxy, expand allowlist to use `...` for full module access, tighten callable permissions and `_` suffix semantics ([#20](https://github.com/AnswerDotAI/safepyrun/issues/20))
- Add `sum` and `hasattr` ([#19](https://github.com/AnswerDotAI/safepyrun/issues/19))


## 0.0.17

### New Features

- Add in-place operator support and safe type() override to sandbox ([#18](https://github.com/AnswerDotAI/safepyrun/issues/18))


## 0.0.16

### New Features

- Add sdir/doc helpers, expose help/dir/doc as pytools, and broaden local var export to globals ([#17](https://github.com/AnswerDotAI/safepyrun/issues/17))


## 0.0.15

### New Features

- Add `allow_write_types` API for controlling in-place object mutation

### Bugs Squashed

- fix python namespace to use kernel's `user_ns` ([#14](https://github.com/AnswerDotAI/safepyrun/pull/14)), thanks to [@KeremTurgutlu](https://github.com/KeremTurgutlu)


## 0.0.14

### New Features

- Add `default_ok_dests` config, expanduser path support, and expose allow in IPython extension ([#15](https://github.com/AnswerDotAI/safepyrun/issues/15))


## 0.0.13

### New Features

- Allow sleep ([#13](https://github.com/AnswerDotAI/safepyrun/issues/13))


## 0.0.12

### New Features

- Add `allow_matplotlib` ([#12](https://github.com/AnswerDotAI/safepyrun/issues/12))


## 0.0.11

### New Features

- Add MRO check for callable whitelist and handle tuple SyntaxError messages ([#11](https://github.com/AnswerDotAI/safepyrun/issues/11))


## 0.0.10

### New Features

- Dynamic class-based allow policies via `__pytools_cls__` defaultdict; support `...` for all methods ([#10](https://github.com/AnswerDotAI/safepyrun/issues/10))


## 0.0.8

### New Features

- Simplify `_run_python` to return last expr directly, add %%py cell magic, matplotlib support, and IPython display tools ([#7](https://github.com/AnswerDotAI/safepyrun/issues/7))


## 0.0.7

### New Features

- Add expanduser to allowed Path methods ([#6](https://github.com/AnswerDotAI/safepyrun/pull/6)), thanks to [@ncoop57](https://github.com/ncoop57)
- Add iter and next to sandbox builtins ([#4](https://github.com/AnswerDotAI/safepyrun/pull/4)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.0.5

### New Features

- Add ContextVar fallback for asyncio.gather, `find_var` helper, `_apply_` for star-unpacking ([#3](https://github.com/AnswerDotAI/safepyrun/issues/3))


## 0.0.4

### New Features

- Add concise mode to `_run_python`/RunPython to return bare value when output has single key ([#2](https://github.com/AnswerDotAI/safepyrun/issues/2))


## 0.0.3

### New Features

- Add write destination policies with `ok_dests` support, and user config loading ([#1](https://github.com/AnswerDotAI/safepyrun/issues/1))


## 0.0.1

- init version
