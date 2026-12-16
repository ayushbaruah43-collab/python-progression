"""Level 3: descriptors, __slots__, metaclasses, __init_subclass__."""


class Typed:
    """Descriptor enforcing an attribute type."""

    def __init__(self, expected_type):
        self.expected_type = expected_type

    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, obj, objtype=None):
        return self if obj is None else getattr(obj, self.name)

    def __set__(self, obj, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(f"{self.name[1:]} must be {self.expected_type.__name__}")
        setattr(obj, self.name, value)


class Product:
    __slots__ = ("_name", "_price")
    name = Typed(str)
    price = Typed(float)

    def __init__(self, name, price):
        self.name, self.price = name, price


class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Config(metaclass=SingletonMeta):
    pass


class Plugin:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Plugin.registry[cls.__name__.lower()] = cls


class CsvPlugin(Plugin): ...
class JsonPlugin(Plugin): ...


if __name__ == "__main__":
    p = Product("Pen", 1.5)
    try:
        p.price = "free"
    except TypeError as exc:
        print("Caught:", exc)
    print(Config() is Config())
    print(sorted(Plugin.registry))
