from meshweaver.cli import start_node


def test_start_node():
    assert start_node() is None