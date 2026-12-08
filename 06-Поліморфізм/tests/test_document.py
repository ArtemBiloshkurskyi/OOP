import pytest

from document import (HEADING, LIST, PARAGRAPH, Document, Html, Markdown,
                      PlainText)

ELEMENTS = [(HEADING, "Новини"), (PARAGRAPH, "Тепло."),
            (LIST, ["дощ", "вітер"])]


def test_plain_text_format():
    assert PlainText().render(ELEMENTS) == (
        "НОВИНИ\nТепло.\n* дощ\n* вітер")


def test_markdown_format():
    assert Markdown().render(ELEMENTS) == (
        "# Новини\nТепло.\n- дощ\n- вітер")


def test_html_format():
    assert Html().render(ELEMENTS) == (
        "<h1>Новини</h1>\n<p>Тепло.</p>\n<ul><li>дощ</li><li>вітер</li></ul>")


def test_same_elements_give_different_outputs():
    results = {doc.render(ELEMENTS) for doc in (PlainText(), Markdown(),
                                                Html())}
    assert len(results) == 3


def test_empty_boundaries():
    for document in (PlainText(), Markdown(), Html()):
        assert document.render([]) == ""
    assert Html().render([(LIST, [])]) == "<ul></ul>"
    assert PlainText().render([(LIST, [])]) == ""


def test_html_escapes_special_characters():
    assert Html().render([(PARAGRAPH, "<b>&")]) == "<p>&lt;b&gt;&amp;</p>"


def test_all_formats_share_one_interface():
    for document in (PlainText(), Markdown(), Html()):
        assert isinstance(document, Document)


@pytest.mark.parametrize("elements", [[("unknown", "x")], None, "abc", 5,
                                      [(HEADING,)]])
def test_invalid_elements_raise_error(elements):
    with pytest.raises(ValueError):
        Markdown().render(elements)


def test_base_document_cannot_render():
    with pytest.raises(NotImplementedError):
        Document().render([(HEADING, "x")])
