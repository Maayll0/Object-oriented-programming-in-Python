import re

def is_valid_quoted_text(text):
    pattern = r'^"([^"\\]|\\")*"$'
    return bool(re.fullmatch(pattern, text))

class FormatError(Exception):
    def __init__(self, message):
        super().__init__(message)

class UndoError(Exception):
    def __init__(self, message):
        super().__init__(message)

class RedoError(Exception):
    def __init__(self, message):
        super().__init__(message)

class MyList(list):
    def __init__(self, args):
        self._history = []
        self._future = []
        for arg in args:
            self.validate_string(arg)
        super().__init__(args)

    def save_state(self):
        self._history.append(self.copy())
        self._future.clear()
    
    def undo(self):
        if not self._history:
            raise UndoError("Нет действий для отмены")
        self._future.append(self.copy())
        prev = self._history.pop()
        super().clear()
        super().extend(prev)

    def redo(self):
        if not self._future:
            raise RedoError("Нет действий для повтора")
        self._history.append(self.copy())
        next_state = self._future.pop()
        super().clear()
        super().extend(next_state)

    def validate_string(self, arg):
        if not isinstance(arg, str):
            raise TypeError(f"Аргумент должен быть строкой: {arg}")
        if not is_valid_quoted_text(arg):
            raise FormatError(f"Некорректная строка: {arg}")

    def append(self, object):
        self.save_state()
        self.validate_string(object)
        super().append(object)
    
    def extend(self, iterable):
        self.save_state()
        for item in iterable:
            self.validate_string(item)
        super().extend(iterable)
    
    def pop(self, index=-1):
        self.save_state()
        return super().pop(index)
    
    def insert(self, index, object):
        self.save_state()
        self.validate_string(object)
        super().insert(index, object)
    
    def remove(self, value):
        self.save_state()
        super().remove(value)
    
    def sort(self, **kwargs):
        self.save_state()
        super().sort(**kwargs)
    
    def reverse(self):
        self.save_state()
        super().reverse()

    def clear(self):
        self.save_state()
        super().clear()
    
    def __setitem__(self, index, value):
        self.save_state()
        if isinstance(index, slice):
            for item in value:
                self.validate_string(item)
        else:
            self.validate_string(value)
        super().__setitem__(index, value)
    
    def __delitem__(self, index):
        self.save_state()
        super().__delitem__(index)

    def __iadd__(self, other):
        self.save_state()
        for item in other:
            self.validate_string(item)
        return super().__iadd__(other)

    def __add__(self, other):
        for item in other:
            self.validate_string(item)
        return MyList(list(self) + list(other))
    
    def __imul__(self, value):
        self.save_state()
        return super().__imul__(value)