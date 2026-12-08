import pytest

from text_formatter import (CensorFormatter, Pipeline, ReverseFormatter,
                            TextFormatter, TrimFormatter, UpperFormatter)


def test_each_formatter_transforms_text():
    assert UpperFormatter().format("abc") == "ABC"
    assert ReverseFormatter().format("abc") == "cba"
    assert TrimFormatter().format("  hi  ") == "hi"
    assert CensorFormatter(["bad"]).format("Bad word BAD") == "*** word ***"


def test_pipeline_applies_formatters_in_order():
    pipeline = Pipeline([TrimFormatter(), ReverseFormatter(),
                         UpperFormatter()])
    assert pipeline.format("  abc ") == "CBA"


def test_order_in_pipeline_matters():
    censor = CensorFormatter(["ab"])
    assert Pipeline([ReverseFormatter(), censor]).format("ba") == "**"
    assert Pipeline([censor, ReverseFormatter()]).format("ba") == "ab"


def test_empty_pipeline_and_empty_text():
    assert Pipeline([]).format("text") == "text"
    assert UpperFormatter().format("") == ""
    assert CensorFormatter([]).format("text") == "text"


def test_pipeline_can_be_nested():
    inner = Pipeline([UpperFormatter()])
    assert Pipeline([inner, ReverseFormatter()]).format("ab") == "BA"


def test_all_formatters_share_one_interface():
    formatters = [UpperFormatter(), ReverseFormatter(), TrimFormatter(),
                  CensorFormatter(["x"]), Pipeline([])]
    for formatter in formatters:
        assert isinstance(formatter, TextFormatter)


@pytest.mark.parametrize("text", [None, 5, ["a"]])
def test_non_string_text_raises_error(text):
    for formatter in (UpperFormatter(), Pipeline([TrimFormatter()])):
        with pytest.raises(ValueError):
            formatter.format(text)


@pytest.mark.parametrize("words", [["", "a"], [5], "bad", None])
def test_invalid_censor_words_raise_error(words):
    with pytest.raises(ValueError):
        CensorFormatter(words)


def test_invalid_pipeline_and_base_class_raise_errors():
    with pytest.raises(ValueError):
        Pipeline([object()])
    with pytest.raises(NotImplementedError):
        TextFormatter().format("text")
