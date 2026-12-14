import inspect
import json
from typing import Callable, Any

class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Callable] = {}
        self._schemas: list[dict] = []

    def register(self, func: Callable) -> Callable:
        name = func.__name__
        doc = (func.__doc__ or "Execute tool").strip()
        sig = inspect.signature(func)
        props = {}
        required = []
        for param_name, param in sig.parameters.items():
            props[param_name] = {"type": "string", "description": f"Parameter {param_name}"}
            if param.default is inspect.Parameter.empty:
                required.append(param_name)

        self._tools[name] = func
        self._schemas.append({
            "type": "function",
            "function": {
                "name": name,
                "description": doc,
                "parameters": {"type": "object", "properties": props, "required": required},
            },
        })
        return func

    @property
    def schemas(self) -> list[dict]:
        return self._schemas

    def execute(self, name: str, arguments: str | dict) -> str:
        if name not in self._tools:
            return f"Error: Unknown tool '{name}'"
        args = json.loads(arguments) if isinstance(arguments, str) else arguments
        try:
            result: Any = self._tools[name](**args)
            return str(result)
        except Exception as e:
            return f"Tool execution error: {e}"
