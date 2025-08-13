import pytest
from prg5mygN3148 import MyList, FormatError, UndoError, RedoError

@pytest.fixture
def my_list():
    return MyList(['"a"', '"b"'])

def test_initialization_valid():
    lst = MyList(['"a"', '"b\\"c"', '""'])
    assert lst == ['"a"', '"b\\"c"', '""']

def test_initialization_invalid():
    with pytest.raises(TypeError):
        MyList([1, '"a"'])
    with pytest.raises(FormatError):
        MyList(['"a', '"b"'])

def test_append_valid(my_list):
    my_list.append('"c"')
    assert my_list == ['"a"', '"b"', '"c"']

def test_append_invalid(my_list):
    with pytest.raises(TypeError):
        my_list.append(123)
    with pytest.raises(FormatError):
        my_list.append('invalid"')

def test_extend_valid(my_list):
    my_list.extend(['"c"', '"d"'])
    assert my_list == ['"a"', '"b"', '"c"', '"d"']

def test_extend_invalid(my_list):
    with pytest.raises(TypeError):
        my_list.extend([123, '"x"'])
    with pytest.raises(FormatError):
        my_list.extend(['"x"', 'invalid'])

def test_insert_valid(my_list):
    my_list.insert(1, '"c"')
    assert my_list == ['"a"', '"c"', '"b"']

def test_insert_invalid(my_list):
    with pytest.raises(TypeError):
        my_list.insert(0, 123)
    with pytest.raises(FormatError):
        my_list.insert(1, 'invalid"')

def test_pop(my_list):
    item = my_list.pop()
    assert item == '"b"'
    assert my_list == ['"a"']

def test_remove(my_list):
    my_list.remove('"a"')
    assert my_list == ['"b"']

def test_sort(my_list):
    my_list.append('"a"')
    my_list.sort()
    assert my_list == ['"a"', '"a"', '"b"']

def test_reverse(my_list):
    my_list.reverse()
    assert my_list == ['"b"', '"a"']

def test_clear(my_list):
    my_list.clear()
    assert my_list == []

def test_setitem_valid(my_list):
    my_list[0] = '"x"'
    assert my_list == ['"x"', '"b"']

def test_setitem_slice(my_list):
    my_list[0:2] = ['"x"', '"y"']
    assert my_list == ['"x"', '"y"']

def test_setitem_invalid(my_list):
    with pytest.raises(TypeError):
        my_list[0] = 123
    with pytest.raises(FormatError):
        my_list[1] = 'invalid"'

def test_delitem(my_list):
    del my_list[0]
    assert my_list == ['"b"']

def test_iadd_valid(my_list):
    my_list += ['"c"', '"d"']
    assert my_list == ['"a"', '"b"', '"c"', '"d"']

def test_iadd_invalid(my_list):
    with pytest.raises(TypeError):
        my_list += [123]
    with pytest.raises(FormatError):
        my_list += ['invalid"']

def test_imul(my_list):
    my_list *= 2
    assert my_list == ['"a"', '"b"', '"a"', '"b"']

def test_add():
    lst1 = MyList(['"a"'])
    lst2 = ['"b"']
    result = lst1 + lst2
    assert result == ['"a"', '"b"']
    assert isinstance(result, MyList)


def test_undo_redo_chain(my_list):
    init_state = my_list.copy()
    
    my_list.append('"c"') #a, b, c
    state1 = my_list.copy()
    
    my_list[0] = '"x"' #x, b, c
    
    my_list.undo() #a, b, c
    assert my_list == state1
    
    my_list.undo() #a, b
    assert my_list == init_state
    
    my_list.redo() #a, b, c
    assert my_list == state1
    
    my_list.redo() #x, b, c
    assert my_list == ['"x"', '"b"', '"c"']

def test_undo_empty():
    lst = MyList(['"a"'])
    with pytest.raises(UndoError):
        lst.undo()

def test_redo_empty(my_list):
    with pytest.raises(RedoError):
        my_list.redo()

def test_history_clearing(my_list):
    my_list.append('"c"')
    my_list.append('"d"')
    my_list.undo()
    my_list.append('"e"')
    with pytest.raises(RedoError):
        my_list.redo()

def test_add_validation():
    lst1 = MyList(['"a"'])
    with pytest.raises(FormatError):
        lst1 + ['invalid"']