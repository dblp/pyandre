import pyandre


def test_pyandre() -> None:
    """
    Test the creation of Arid, Cluster and Result objects.
    """
    arid = pyandre.Arid('1')
    cluster = pyandre.Cluster([arid])
    pyandre.Result([cluster], [cluster])
