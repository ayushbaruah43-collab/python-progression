"""Level 3: modern type hints: Protocol, Generic, TypedDict, overloads."""
from dataclasses import dataclass
from typing import Callable, Generic, Iterable, Protocol, TypedDict, TypeVar, runtime_checkable

T = TypeVar("T")
K = TypeVar("K")


@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...


class Circle:
    def draw(self) -> str:
        return "()"


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)


def group_by(items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    out: dict[K, list[T]] = {}
    for item in items:
        out.setdefault(key(item), []).append(item)
    return out


class Movie(TypedDict):
    title: str
    year: int


@dataclass(frozen=True, slots=True)
class Version:
    major: int
    minor: int

    def __lt__(self, other: "Version") -> bool:
        return (self.major, self.minor) < (other.major, other.minor)


if __name__ == "__main__":
    print(isinstance(Circle(), Drawable))
    s: Stack[int] = Stack()
    s.push(1); s.push(2)
    print(s.pop(), len(s))
    print(group_by(["apple", "avocado", "banana"], key=lambda w: w[0]))
    m: Movie = {"title": "Alien", "year": 1979}
    print(m, sorted([Version(1, 10), Version(1, 2)]))
