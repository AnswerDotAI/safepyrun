"""Safe(ish) running of python code

*safepyrun* is an allowlist-based Python sandbox that lets LLMs execute code safely(ish) in your real environment. It runs in your existing Python process, with access to your libraries, data, and tools. You do not need to recreate that environment in a container.

An audit layer checks side effects. Filesystem writes outside approved directories, subprocesses, and network access are blocked unless they occur inside an explicitly trusted callable.

It is the Python counterpart to [safecmd](https://github.com/AnswerDotAI/safecmd), which checks bash commands."""

__version__ = "0.2.13"
from .core import *
