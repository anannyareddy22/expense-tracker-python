import pytest
from expensetracker import ExpenseTracker

def test_add_expense():
    track1 = ExpenseTracker()
    track1.add_expense(8, "food", "drank coffee with friends")
    assert len(track1.get_expenses()) == 1


def test_negative_amount_fails():
    track2 = ExpenseTracker()
    with pytest.raises(ValueError):
        track2.add_expense(-50, "haha", "hehehuhu")
        track2.get_expenses()


def test_empty_category_fails():
    # create tracker, try adding expense with "" category, should raise ValueError
    track3 = ExpenseTracker()
    with pytest.raises(ValueError):
        track3.add_expense(100, "", "Bought the grad cap & gown")

def test_summary_groups_correctly():
    # create tracker, add 2 food expenses (50 + 100), add 1 transport (30)
    # check summary["food"] == 150 and summary["transport"] == 30
    track4 = ExpenseTracker()
    track4.add_expense(100, "food", "just like that")
    track4.add_expense(30, "transport", "lyft to paris")
    track4.add_expense(50, "food", "just with friends")

    summary = track4.get_summary()

    assert summary["food"] == 150
    assert summary["transport"] == 30

def test_save_and_load():
    # create tracker, add 2 expenses, save to "test_data.json"
    # create NEW tracker, load from "test_data.json"
    # check new tracker has 2 expenses
    track5 = ExpenseTracker()
    track5.add_expense(45, "cake", "caking")
    track5.add_expense(60, "balloons", "ballooning")
    track5.save_to_file("test_data.json")

    track6 = ExpenseTracker()
    track6.load_from_file("test_data.json")

    assert len(track6.get_expenses()) == 2
    