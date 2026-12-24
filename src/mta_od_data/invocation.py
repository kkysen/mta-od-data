"""The command line that a run was invoked with, as the reports quote it.

Every `analyze` report includes a `Produced by` line,
and the snapshot tests compare it with the line from a fresh run,
so it has to be exactly the command that would reproduce the file.
`sys.argv` only gives that in a real subprocess.
The click context also gives it when a test calls `app(args=[...])` in its own process,
which lets a test run the CLI without secretly assigning to `sys.argv`.
"""

import shlex
from dataclasses import dataclass
from typing import Any, override

from typer import Context
from typer._click.core import Context as ClickContext
from typer.core import TyperGroup


@dataclass(frozen=True, slots=True)
class Invocation:
    info_name: str
    args: tuple[str, ...]

    @override
    def __str__(self) -> str:
        return shlex.join((self.info_name, *self.args))


class InvocationGroup(TyperGroup):
    """The root command group, which stores its own command line as `ctx.obj`.

    It overrides `make_context` instead of `main`,
    even though `main` is where the program name and arguments first arrive.
    `main` is also where click fills in their defaults,
    from `sys.argv` and from `_detect_program_name`,
    and then passes the results to `make_context`.
    Recording them here records exactly what click resolved and is about to parse,
    so this code doesn't have to work them out again and risk a different answer.

    Only the root group uses this class.
    click creates each subcommand's context with the subcommand's own class,
    so nested contexts simply inherit `obj`
    instead of each command reconstructing it.
    """

    # This uses `ClickContext`, not the `typer.Context` that commands receive.
    # The base `make_context` is declared with the click class that Typer vendors.
    # `typer.Context` is a subclass of it,
    # so using it would narrow a parameter that the base declares wider.
    # The click class has no public name, hence the private import.
    @override
    def make_context(
        self,
        info_name: str | None,
        args: list[str],
        parent: ClickContext | None = None,
        **extra: Any,
    ) -> ClickContext:
        # `main` always resolves a program name before calling this,
        # and this group is only ever the root.
        # So a `None` means the caller bypassed `main`,
        # and there's no real run to record.
        assert info_name is not None, "the root group is invoked by name"
        # Set this before calling `super()`, which parses `args` and may consume it.
        extra["obj"] = Invocation(info_name=info_name, args=tuple(args))
        return super().make_context(info_name, args, parent=parent, **extra)


def produced_by(ctx: Context) -> Invocation:
    """The command line `ctx` was invoked with.

    This asserts instead of falling back to `sys.argv`.
    A missing `obj` means the command was reached without `InvocationGroup`.
    A fallback would hide that behind a line that looks plausible
    but can be wrong in exactly the case the tests exist to catch.
    """
    invocation = ctx.obj
    assert isinstance(invocation, Invocation), (
        f"no invocation recorded on the context ({invocation!r}): "
        f"the root app must use `cls=InvocationGroup`"
    )
    return invocation
