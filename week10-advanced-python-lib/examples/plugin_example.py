from advanced_python_lib.core.metaclasses import SingletonMeta


class Plugin(metaclass=SingletonMeta):
    """Example plugin using the Singleton metaclass."""

    def __init__(self, name: str = "Example Plugin") -> None:
        self.name = name


if __name__ == "__main__":
    plugin_a = Plugin()
    plugin_b = Plugin()

    print("Plugin A:", plugin_a.name)
    print("Plugin B:", plugin_b.name)
    print("Same instance:", plugin_a is plugin_b)