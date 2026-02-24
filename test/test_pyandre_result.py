import math


import pytest


from pyandre.result import Arid, Cluster, Result


def get_example_1() -> Result:
    """
    Prepare a first example Result object used for testing different metrics.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('5')
    arid_6 = Arid('6')
    arid_7 = Arid('7')
    arid_8 = Arid('8')
    arid_9 = Arid('9')
    theoretical_clusters = [
        Cluster([arid_1, arid_2, arid_3, arid_4]),
        Cluster([arid_5, arid_6, arid_7]),
        Cluster([arid_8, arid_9]),
    ]
    empirical_clusters = [
        Cluster([arid_1, arid_2, arid_3]),
        Cluster([arid_5, arid_6, arid_7]),
        Cluster([arid_4, arid_8]),
        Cluster([arid_9]),
    ]
    result = Result(theoretical_clusters, empirical_clusters)
    return result


def get_example_2() -> Result:
    """
    Prepare a second example Result object used for testing different metrics.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('5')
    arid_6 = Arid('6')
    arid_7 = Arid('7')
    arid_8 = Arid('8')
    arid_9 = Arid('9')
    theoretical_clusters = [
        Cluster([arid_1, arid_2, arid_3]),
        Cluster([arid_4, arid_5]),
        Cluster([arid_6, arid_7, arid_8, arid_9]),
    ]
    empirical_clusters = [
        Cluster([arid_1, arid_2, arid_6]),
        Cluster([arid_7, arid_9]),
        Cluster([arid_4, arid_5]),
        Cluster([arid_8, arid_3]),
    ]
    result = Result(theoretical_clusters, empirical_clusters)
    return result


def test_constructor_1() -> None:
    """
    Test the creation of a Result object with valid cluster lists.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    Result(theoretical_clusters, empirical_clusters)


def test_constructor_2() -> None:
    """
    Test the creation of a Result object with valid cluster lists where
    distinct Arid objects are used in the theoretical and the empirical
    clusters for the same arid identifier.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('1')
    arid_6 = Arid('2')
    arid_7 = Arid('3')
    arid_8 = Arid('4')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_5]),
        Cluster([arid_6, arid_7]),
        Cluster([arid_8]),
    ]
    Result(theoretical_clusters, empirical_clusters)


def test_constructor_3() -> None:
    """
    Test the creation of a Result object with invalid cluster lists, where
    the theoretical one contains duplicate authorship records between its
    clusters.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('3')
    theoretical_clusters = [
        Cluster([arid_1, arid_2, arid_5]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    with pytest.raises(ValueError):
        Result(theoretical_clusters, empirical_clusters)


def test_constructor_4() -> None:
    """
    Test the creation of a Result object with invalid cluster lists, where
    the empirical one contains duplicate authorship records between its
    clusters.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('3')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_1, arid_5]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    with pytest.raises(ValueError):
        Result(theoretical_clusters, empirical_clusters)


def test_constructor_5() -> None:
    """
    Test the creation of a Result object with invalid cluster lists, where
    the theoretical one contains one authorship record not presend in the
    empirical one.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('5')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4, arid_5]),
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    with pytest.raises(ValueError):
        Result(theoretical_clusters, empirical_clusters)


def test_constructor_6() -> None:
    """
    Test the creation of a Result object with invalid cluster lists, where
    the empirical one contains one authorship record not presend in the
    theoretical one.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    arid_5 = Arid('5')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4, arid_5]),
    ]
    with pytest.raises(ValueError):
        Result(theoretical_clusters, empirical_clusters)


def test_constructor_7() -> None:
    """
    Test the creation of a Result object with invalid cluster lists, where
    the theoretical one contains an object that is not a pyandre.Cluster
    object.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
        '1',
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    with pytest.raises(TypeError):
        Result(theoretical_clusters, empirical_clusters)  # type: ignore


def test_constructor_8() -> None:
    """
    Test the creation of a Result object with invalid cluster lists, where
    the empirical one contains an object that is not a pyandre.Cluster object.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
        '1',
    ]
    with pytest.raises(TypeError):
        Result(theoretical_clusters, empirical_clusters)  # type: ignore


def test_constructor_9() -> None:
    """
    Test the creation of a Result object with an empty list of theoretical
    clusters.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    with pytest.raises(ValueError):
        Result([], empirical_clusters)


def test_constructor_10() -> None:
    """
    Test the creation of a Result object with an empty list of empirical
    clusters.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    with pytest.raises(ValueError):
        Result(theoretical_clusters, [])


def test_get_contained_arids() -> None:
    """
    Test the get_contained_arids function of the Result class.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    arid_4 = Arid('4')
    theoretical_clusters = [
        Cluster([arid_1, arid_2]),
        Cluster([arid_3, arid_4]),
    ]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2, arid_3]),
        Cluster([arid_4]),
    ]
    result = Result(theoretical_clusters, empirical_clusters)
    all_arids = [arid_1, arid_2, arid_3, arid_4]
    assert result.get_contained_arids() == all_arids


def test_compute_average_cluster_purity_1() -> None:
    """
    Test the compute_average_cluster_purity function from the Result
    class with example 1.
    """
    result = get_example_1()
    assert result.compute_average_cluster_purity() == pytest.approx(8 / 9)


def test_compute_average_cluster_purity_2() -> None:
    """
    Test the compute_average_cluster_purity function from the Result
    class with example 2.
    """
    result = get_example_2()
    assert result.compute_average_cluster_purity() == pytest.approx(40 / 54)


def test_compute_average_author_purity_1() -> None:
    """
    Test the compute_average_author_purity function from the Result class with
    example 1.
    """
    result = get_example_1()
    assert result.compute_average_author_purity() == pytest.approx(13 / 18)


def test_compute_average_author_purity_2() -> None:
    """
    Test the compute_average_author_purity function from the Result class with
    example 2.
    """
    result = get_example_2()
    assert result.compute_average_author_purity() == pytest.approx(62 / 108)


def test_compute_k_1() -> None:
    """
    Test the compute_k function from the Result class with example 1.
    """
    result = get_example_1()
    acp = result.compute_average_cluster_purity()
    aap = result.compute_average_author_purity()
    assert result.compute_k() == pytest.approx(math.sqrt(acp * aap))


def test_compute_k_2() -> None:
    """
    Test the compute_k function from the Result class with example 2.
    """
    result = get_example_2()
    acp = result.compute_average_cluster_purity()
    aap = result.compute_average_author_purity()
    assert result.compute_k() == pytest.approx(math.sqrt(acp * aap))


def test_compute_pairwise_precision_1() -> None:
    """
    Test the compute_pairwise_precision function from the Result class with
    example 1.
    """
    result = get_example_1()
    assert result.compute_pairwise_precision() == pytest.approx(6 / 7)


def test_compute_pairwise_precision_2() -> None:
    """
    Test the compute_pairwise_precision function from the Result class with
    example 2.
    """
    result = get_example_2()
    assert result.compute_pairwise_precision() == pytest.approx(3 / 6)


def test_compute_pairwise_precision_3() -> None:
    """
    Test the compute_pairwise_precision function from the Result class with
    an example, where the pairwise precision is undefined.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    theoretical_clusters = [Cluster([arid_1, arid_2, arid_3])]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2]),
        Cluster([arid_3]),
    ]
    result = Result(theoretical_clusters, empirical_clusters)
    assert result.compute_pairwise_precision() is None


def test_compute_pairwise_recall_1() -> None:
    """
    Test the compute_pairwise_recall function from the Result class with
    example 1.
    """
    result = get_example_1()
    assert result.compute_pairwise_recall() == pytest.approx(6 / 10)


def test_compute_pairwise_recall_2() -> None:
    """
    Test the compute_pairwise_recall function from the Result class with
    example 2.
    """
    result = get_example_2()
    assert result.compute_pairwise_recall() == pytest.approx(3 / 10)


def test_compute_pairwise_recall_3() -> None:
    """
    Test the compute_pairwise_recall function from the Result class with an
    example, where the pairwise recall is undefined.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    theoretical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2]),
        Cluster([arid_3]),
    ]
    empirical_clusters = [Cluster([arid_1, arid_2, arid_3])]
    result = Result(theoretical_clusters, empirical_clusters)
    assert result.compute_pairwise_recall() is None


def test_compute_pairwise_f1_1() -> None:
    """
    Test the compute_pairwise_f1 function from the Result class with example 1.
    """
    result = get_example_1()
    pp = result.compute_pairwise_precision()
    pr = result.compute_pairwise_recall()
    assert pp is not None
    assert pr is not None
    assert result.compute_pairwise_f1() == pytest.approx(
        2 * (pp * pr) / (pp + pr)
    )


def test_compute_pairwise_f1_2() -> None:
    """
    Test the compute_pairwise_f1 function from the Result class with example 2.
    """
    result = get_example_2()
    pp = result.compute_pairwise_precision()
    pr = result.compute_pairwise_recall()
    assert pp is not None
    assert pr is not None
    assert result.compute_pairwise_f1() == pytest.approx(
        2 * (pp * pr) / (pp + pr)
    )


def test_compute_pairwise_f1_3() -> None:
    """
    Test the compute_pairwise_f1 function from the Result class when the
    pairwise precision is undefined.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    theoretical_clusters = [Cluster([arid_1, arid_2, arid_3])]
    empirical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2]),
        Cluster([arid_3]),
    ]
    result = Result(theoretical_clusters, empirical_clusters)
    assert result.compute_pairwise_f1() is None


def test_compute_pairwise_f1_4() -> None:
    """
    Test the compute_pairwise_f1 function from the Result class when the
    pairwise recall is undefined.
    """
    arid_1 = Arid('1')
    arid_2 = Arid('2')
    arid_3 = Arid('3')
    theoretical_clusters = [
        Cluster([arid_1]),
        Cluster([arid_2]),
        Cluster([arid_3]),
    ]
    empirical_clusters = [Cluster([arid_1, arid_2, arid_3])]
    result = Result(theoretical_clusters, empirical_clusters)
    assert result.compute_pairwise_f1() is None


def test_compute_cluster_precision_1() -> None:
    """
    Test the compute_cluster_precision function from the Result class with
    example 1.
    """
    result = get_example_1()
    assert result.compute_cluster_precision() == pytest.approx(1 / 4)


def test_compute_cluster_precision_2() -> None:
    """
    Test the compute_cluster_precision function from the Result class with
    example 2.
    """
    result = get_example_2()
    assert result.compute_cluster_precision() == pytest.approx(1 / 4)


def test_compute_cluster_recall_1() -> None:
    """
    Test the compute_cluster_recall function from the Result class with example
    1.
    """
    result = get_example_1()
    assert result.compute_cluster_recall() == pytest.approx(1 / 3)


def test_compute_cluster_recall_2() -> None:
    """
    Test the compute_cluster_recall function from the Result class with example
    2.
    """
    result = get_example_2()
    assert result.compute_cluster_recall() == pytest.approx(1 / 3)


def test_compute_cluster_f1_1() -> None:
    """
    Test the compute_cluster_f1 function from the Result class with example 1.
    """
    result = get_example_1()
    cp = result.compute_cluster_precision()
    cr = result.compute_cluster_recall()
    assert result.compute_cluster_f1() == pytest.approx(
        (2 * cp * cr) / (cp + cr)
    )


def test_compute_cluster_f1_2() -> None:
    """
    Test the compute_cluster_f1 function from the Result class with example 2.
    """
    result = get_example_2()
    cp = result.compute_cluster_precision()
    cr = result.compute_cluster_recall()
    assert result.compute_cluster_f1() == pytest.approx(
        (2 * cp * cr) / (cp + cr)
    )


def test_compute_ratio_of_cluster_size_1() -> None:
    """
    Test the compute_ratio_of_cluster_size function from the Result class with
    example 1.
    """
    result = get_example_1()
    assert result.compute_ratio_of_cluster_size() == pytest.approx(4 / 3)


def test_compute_ratio_of_cluster_size_2() -> None:
    """
    Test the compute_ratio_of_cluster_size function from the Result class with
    example 2.
    """
    result = get_example_2()
    assert result.compute_ratio_of_cluster_size() == pytest.approx(4 / 3)


def test_compute_bp_1() -> None:
    """
    Test the compute_bp function from the Result class with example 1.
    """
    result = get_example_1()
    assert result.compute_bp() == pytest.approx(8 / 9)


def test_compute_bp_2() -> None:
    """
    Test the compute_bp function from the Result class with example 2.
    """
    result = get_example_2()
    assert result.compute_bp() == pytest.approx(40 / 54)


def test_compute_br_1() -> None:
    """
    Test the compute_br function from the Result class with example 1.
    """
    result = get_example_1()
    assert result.compute_br() == pytest.approx(13 / 18)


def test_compute_br_2() -> None:
    """
    Test the compute_br function from the Result class with example 2.
    """
    result = get_example_2()
    assert result.compute_br() == pytest.approx((1 / 9) * (62 / 12))


def test_compute_bFa_1() -> None:
    """
    Test the compute_bFa function from the Result class with example 1.
    """
    result = get_example_1()
    alpha = 0.5
    bp = result.compute_bp()
    br = result.compute_br()
    bfa = 1 / ((alpha / bp) + ((1 - alpha) / br))
    assert result.compute_bfa() == pytest.approx(bfa)


def test_compute_bFa_2() -> None:
    """
    Test the compute_bFa function from the Result class with example 2.
    """
    result = get_example_2()
    alpha = 0.5
    bp = result.compute_bp()
    br = result.compute_br()
    bfa = 1 / ((alpha / bp) + ((1 - alpha) / br))
    assert result.compute_bfa() == pytest.approx(bfa)
