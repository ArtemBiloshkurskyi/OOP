import pytest

from plugin import (ExclaimPlugin, Plugin, PluginManager, StripPlugin,
                    UpperPlugin)


def make_manager():
    manager = PluginManager()
    for plugin_class in (StripPlugin, UpperPlugin, ExclaimPlugin):
        manager.register(plugin_class)
    return manager


def test_run_all_applies_plugins_in_order():
    assert make_manager().run_all("  привіт ") == "ПРИВІТ!"


def test_order_of_registration_matters():
    manager = PluginManager()
    manager.register(ExclaimPlugin)
    manager.register(StripPlugin)
    assert manager.run_all("hi ") == "hi !"
    assert make_manager().run_all("hi ") == "HI!"


def test_names_follow_registration_order():
    assert make_manager().names() == ["strip", "upper", "exclaim"]


def test_manager_without_plugins_returns_data_unchanged():
    assert PluginManager().run_all("текст") == "текст"
    assert PluginManager().names() == []


@pytest.mark.parametrize("bad", [int, str, object, "StripPlugin", None,
                                 StripPlugin(), 5])
def test_register_rejects_non_plugin_classes(bad):
    with pytest.raises(TypeError):
        PluginManager().register(bad)


def test_register_rejects_abstract_plugin_itself():
    with pytest.raises(TypeError):
        PluginManager().register(Plugin)


def test_abstract_plugin_cannot_be_created():
    with pytest.raises(TypeError):
        Plugin()


def test_subclass_without_name_cannot_be_created():
    class Nameless(Plugin):
        def run(self, data):
            return data

    with pytest.raises(TypeError):
        Nameless()


@pytest.mark.parametrize("data", [None, 5, ["а"]])
def test_run_all_rejects_non_string(data):
    with pytest.raises(ValueError):
        make_manager().run_all(data)
