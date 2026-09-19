---
id: pydantic
name: Pydantic Validation
framework: python
version: 1.0.0
triggers:
  dependency_contains:
  - pydantic_ai
  file_patterns:
  - '**/*.py'
conflicts_with: []
tokens_budget: 678
---

# Pydantic Validation

In a nutshell, Pydantic is dataclasses with runtime validation. It leverages type hints
to understand how validation (and serialization) should be performed. It is mostly useful
when dealing with external untrusted data, for example when defining an HTTP API.

It is generally *not* recommended to use Pydantic to define classes that are instantiated within the user code.
By doing so, you will lose flexibility (e.g. can't use types not supported by Pydantic, harder to perform
post init changes). It is usually better to use vanilla classes (or standard library dataclasses) in this case,
as a static type checker will already catch type mismatches.

## Basic usage

Here is a simple example of using a Pydantic model:

```python
from datetime import date

from pydantic import BaseModel, Field


class Person(BaseModel):
    name: str
    age: int = Field(description='The age of the person')
    birthdate: date | None = None


p = Person(name='John', age=20, birthdate='1970-01-01')
```

## Constraints and field metadata

The `Field()` function is used to provide metadata and constraints.
You need to distinguish two types of of metadata:

* *field specific* metadata: metadata such as `deprecated`, `alias`, that only
  has a meaning when attached to a field.
* *type specific* metadata: this includes constraints such as `gt`, `max_length`,
  and also metadata that affects the JSON Schema (e.g. `description`, `title`).

The `Field()` function can be attached to model fields using the assignment form:

```python
class User(BaseModel):
    first_name: str = Field(alias='name')
```

or using the annotated pattern:

```python
class Model(BaseModel):
    value: Annotated[int, Field(deprecated=True)] = 1
```

The annotated pattern has some advantages:

* Using the `f: <type> = Field(...)` form can be confusing and might trick users into thinking `f`
  has a default value, while in reality it is still required.
* You can provide an arbitrary amount of metadata elements for a field. As shown in the example above.
  the `Field()` function only supports a limited set of constraints/metadata,

## Extended Reference
Detailed architecture and extended examples are available in [references/detailed-guide.md](references/detailed-guide.md).
