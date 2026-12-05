## Introduction, Coding Standards, and Tooling

### Coding Standards: Style, Documentation, Comments and Annotations

In Python, **PEP-8 is the most well-known standard**, PEP-8 is the sort of coding style you always must follow: you can extend it or adopt some of it's parts to the particularities of the codebase you're working on.

#### Documentation

This section intends to explore **docstrings** because they're the tools in Python used to document code.

In simple terms, *we can say that docstrings are documentation embedded in the source code* — a docstring is basically a literal string, placed somewhere in the code to document that part of the logic.

*Docstrings are intended to provide documentation for a particular component* (a `module`, `class`, `method`, or `function`) in the code that will be useful for others (whether they're developers or agents): they'll most likely take a look at the docstring to understand how it's supposed to work, what the expected inputs and outputs are, and so on.

> [!IMPORTANT]
> **Docstrings are also useful to document design and architecture decisions**: for this reason, *it's a good practice to add docstrings to the most important Python `modules`, `functions`, and `classes` in order to hint to the reader how that component fits in the overall architecture*.

The docstring isn't something separated or isolated from the code — it becomes part of the code (and you can access it), this becomes part of it via it's `__doc__` attribute:

<!-- good-code: the `function` follow reST (reStructuredText) docstring format -->
```python
def function() -> None:
    """Perform no operation.

    This function takes no arguments and returns ``None``.

    :return: ``None``.
    :rtype: None
    """
    ...

function.__doc__
```

This means that it's even possible to access it at runtime and even generate or compile documentation from the source code, and there're tools for that: if you run `sphinx`, it will create the bsic scaffold for the documentation of your codebase automatically (even per branch or version), and you can configure these tools for your codebases (whether it's `sphinx` or `read the docs`).

> [!TIP]
> With the `autodoc` extension (`sphinx.ext.autodoc`) in particular, the tool will take the docstrings from the code and place them in the pages that document the `function`.

There are even some conventions for formats on how to structure docstrings to include the basic information for a `function`, including types and the meaning of each parameter, the return value, and possible exceptions that the `function` might raise.

> [!IMPORTANT]
> **Always follow reST format when formatting docstrings!** Learn more about formatting docstrings in **PEP-256**, **PEP-257** and **PEP-287**.

> [!WARNING]
> Many tools have been developed, any other codebase might even choose to use a different one, but in general, the same principles apply regardless of the specific tool, and if another technology is used (e.g. `mkdocs` etc.), *then it is a must to follow the style that the codebase adheres to*.

#### Annotations

Python is dynamically typed, so a `function` can take anything as the value for any of its parameters: Python won't enforce, nor check, anything like this.

**PEP-3107 introduced the concept of annotations**. *The basic idea of them is to hint* (annotations enable type hinting) to the readers of the code about what to expect as values of arguments in functions.

With the introduction of annotations, `__annotations__` attribute is also included. This will give us access to a dictionary that maps the name of the annotations (as keys in the dictionary) with their corresponding values, which are those we have defined. In our example above, this will look like the following:

```python
function.__annotations__
```

> [!IMPORTANT]
> **And we can use this to generate documentation, run validations, or enforce checks in codebase!**

Consider the following example for a `function` that is supposed to launch a task, but that also accepts a parameter to defer the execution:

<!-- bad-code: the `launch` doesn’t contain type hints or a docstring -->
```python
def launch(delay):
    ...
```

Above, the name of the argument `delay` doesn't provide much information, the `launch` method also doesn't provide type of the returned value and lacks a docstring... what about to answer those questions in the code:

<!-- good-code: the `launch` has type hints, and the docstring provided following reST format -->
```python
def launch(delay: float) -> None:
    """Launch after the specified delay.

    :param delay: Delay before launch, in seconds.
    :type delay: float
    :return: This function does not return a value.
    :rtype: None
    """
    ...
```

*Now the code speaks for itself*!

Consider another example, a `process_something` method that processes a list of something, and in it's simplest form it can be annotated just using a generic `list`:

<!-- bad-code: the `process_something` doesn’t speak for itself, bad type hints, no docstring -->
```python
def process_something(something: list):
    ...
```

There is an added benefit that annotations bring: with the introduction of **PEP-526** and **PEP-557**, there is a convenient way of defining small container objects in a compact way, *the idea is to declare attributes in a class and use annotations to set their type*, and with the help of the `pydantic` package, they will be handled as instance attributes without having to explicitly declare it in the `__init__` method and set values to them!

So, now we can add a bit more detail if we know what a list of something actually is, and it's better to be explicit and use a model for that type, we use `pydantic` to model it:

<!-- good-code: the `process_something` and `Something` both have type hints, and the docstrings provided following reST format -->
```python
from pydantic import BaseModel


class Something(BaseModel):
    """Placeholder Pydantic model.

    An empty model with no declared fields; extend it with fields as needed.
    """
    ...


def process(some_things: list[Something]) -> None:
    """Process a list of ``Something`` instances.

    :param some_things: ``Something`` model instances to process.
    :type some_things: list[Something]
    :return: This function does not return a value.
    :rtype: None
    """
    ...
```

I this case, the meaning is clearer, and it supports evolving datatypes, constraints, metadata, validating and many other features!

Consider another example, let's say we have a `do_something` method that expects a nested data type (e.g. `dict`, or `list` etc.), it's always useful to wrap it to the `pydantic` model so that we can better understand what we're dealing with:

<!-- bad-code: the `do_something` doesn’t speak for itself, bad type hints, no docstring -->
```python
def do_something(input: dict) -> dict:
    return {"x": int(input["a"]), "y": int(input["b"]), "z": int(input["c"])}
```

However, we don't have much information about it: what does a correct instance of a `input` object is? What would an instance of return value look like? To answer both of these questions (and many others we don't list), it would be important to document examples of the data that is expected to be passed in by a parameter and returned by `do_something`, let's see how we can explain this better:

<!-- good-code: `do_something`, `Input` and `Output` all have type hints, and the docstrings provided following reST format -->
```python
from pydantic import BaseModel


class Input(BaseModel):
    """Input payload for :func:`do_something`.

    :ivar a: First source value.
    :vartype a: float
    :ivar b: Second source value.
    :vartype b: float
    :ivar c: Third source value.
    :vartype c: float
    """

    a: float
    b: float
    c: float


class Output(BaseModel):
    """Result payload produced by :func:`do_something`.

    :ivar x: Result derived from :attr:`Input.a`.
    :vartype x: int
    :ivar y: Result derived from :attr:`Input.b`.
    :vartype y: int
    :ivar z: Result derived from :attr:`Input.c`.
    :vartype z: int
    """

    x: int
    y: int
    z: int


def do_something(input: Input) -> Output:
    """Map an :class:`Input` instance to an :class:`Output` instance.

    Each ``float`` field of ``input`` is assigned to the corresponding ``int``
    field of the returned model (``a -> x``, ``b -> y``, ``c -> z``); Pydantic
    validates and coerces the values on construction.

    :param input: Source values to transform.
    :type input: Input
    :return: Output model populated from ``input``.
    :rtype: Output
    :raises pydantic.ValidationError: If a ``float`` value is not coercible to
        ``int`` under the model's validation rules (e.g. non-integral values).
    """
    return Output(x=input.a, y=input.b, z=input.c)
```

Now we have a better understanding of what is expected to be received and returned by `do_something` method! The benefit is that now we know what the possible values of the keys are, as well as their types, and we have a more concrete interpretation of what the data looks like.

> [!WARNING]
> Many tools have been developed, any other codebase might even choose to use a different one, but in general, the same principles apply regardless of the specific tool, and if another technology is used (e.g. `dataclasses`, or `msgspec` etc.), *then it is a must to follow the style that the codebase adheres to*.

### Tooling

Python is dynamically typed, so **type consistency** is one of the main things we would like to consider in order to check it automatically.

#### Type Consistency

Even though annotations are optional in Python, adding them is a must because it makes the code more readable, and we can then use annotations along with some tooling to automatically check for some common errors that are most likely bugs!

`pyrefly` is the main tool for optional static type checking in Python for our codebases, you can install it with `uv`, and it is highly recommended to always include it as a dependency for any codebase on the `pyproject.toml`:

```toml
[project]
...
dependencies = [
    ...,
    "pyrefly"  # specify the version needed
]

[tool.pyrefly]
...
```

Once it is installed in the virtual environment, you just have to run preceding `pyrefly` (or better use it in `pre-commit` hook) command and it will report all of the findings on the type checks: adher to its report as much as possible, because most of the time, the insights provided by it help to avoid errors that might otherwise slip into production! However, the tool isn't perfect, so if you think it's reporting a false positive, you can ignore that line with the following marker as a comment:

```python
something_to_ignore = "something"  # pyrefly: ignore[...]
```

Similarly, there're `mypy` or `pytype` also configurable and works in a similar fashion, so you can stick to any tool depending on the specific context of the codebase you're working with.

> [!WARNING]
> Many tools have been developed, any other codebase might even choose to use a different one, but in general, the same principles apply regardless of the specific tool, and if another technology is used (e.g. `mypy`, or `ty` etc.), *then it is a must to follow the style that the codebase adheres to*.

#### Generic Validations

`ruff check` is the main tool for generic validations in Python for our codebases, you can install it with `uv`, and it is highly recommended to always include it as a dependency for any codebase, and it's also configurable in `pyproject.toml`:

```toml
[project]
...
dependencies = [
    ...,
    "ruff"  # specify the version needed
]

[tool.ruff]
...
```

This is one of the most complete and strict tools to validate Python codebases, *then just use it in `pre-commit` hook*! It's possible to configure `ruff check` via a configuration file named `pyproject.toml`, and you can decide the rules you would like to enable or disable, and parametrize others, so to overrule something in the `pyproject.toml`, we can declare it under `[tool.ruff]` section.

> [!WARNING]
> Many tools have been developed, any other codebase might even choose to use a different one, but in general, the same principles apply regardless of the specific tool, and if another technology is used (e.g. `black` etc.), *then it is a must to follow the style that the codebase adheres to*.

#### Automatic Formatting

Among these multiple tools is one that we would like to highlight: `ruff format`! `ruff format` has a peculiarity that formats code in a unique and deterministic way (e.g. `ruff format` will always format strings using double-quotes, and the order of the parameters will always follow the same structure), *then just use it in `pre-commit` hook too*!

**PEP-8** defines some guidelines to structure our code — the way `ruff format` formats our code is by moving it to a stricter subset of the standard that is always deterministic, and we can apply it to all Python files in the repository.

> [!WARNING]
> Many tools have been developed, any other codebase might even choose to use a different one, but in general, the same principles apply regardless of the specific tool, and if another technology is used, *then it is a must to follow the style that the codebase adheres to*.
