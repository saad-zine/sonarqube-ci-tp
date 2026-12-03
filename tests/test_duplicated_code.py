from src.duplicated_code import summarize_sales, summarize_purchases


def test_summarize_sales():
    result = summarize_sales([10, 20, 30])
    assert result["count"] == 3
    assert result["total"] == 60
    assert result["average"] == 20
    assert result["minimum"] == 10
    assert result["maximum"] == 30


def test_summarize_purchases():
    result = summarize_purchases([5, 15])
    assert result["count"] == 2
    assert result["total"] == 20
    assert result["average"] == 10
    assert result["minimum"] == 5
    assert result["maximum"] == 15
