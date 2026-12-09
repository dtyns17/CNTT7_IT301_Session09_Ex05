import pytest

from chong_phieu import SlipStack


def test_chong_mot_phieu():
    stack = SlipStack()
    stack.push("PX01")

    assert stack.size() == 1
    assert stack.peek() == "PX01"
    assert stack.pop() == "PX01"
    assert stack.is_empty() is True
    assert stack.size() == 0


def test_pop_tren_chong_rong():
    stack = SlipStack()

    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()

    assert stack.is_empty() is True
    assert stack.size() == 0


def test_push_sau_khi_pop_het():
    stack = SlipStack()
    stack.push("PX01")
    assert stack.pop() == "PX01"

    stack.push("PX02")
    assert stack.peek() == "PX02"
    assert stack.pop() == "PX02"
    assert stack.is_empty() is True
    assert stack.size() == 0


def test_peek_hai_lan_khong_lay_phieu():
    stack = SlipStack()
    stack.push("PX01")
    stack.push("PX02")

    assert stack.peek() == "PX02"
    assert stack.peek() == "PX02"
    assert stack.size() == 2
    assert stack.pop() == "PX02"
    assert stack.pop() == "PX01"
