# pyandre
A python library for author name disambiguation result evaluation

# About
This library provides an implementation of some evaluation metrics used to compare the result of an author name disambiguation approach against a correct disambiguation.
The implementation of these metrics is based on the explenations provided in chapter 2.3 of the book "Automatic Disambiguation of Author Names in Bibliographic Repositories" by A. Ferreira et al., which can be found [here](https://link.springer.com/book/10.1007/978-3-031-02322-4).

# Installation
The library needs python version `>=3.13`.
You can install this library from this github repository using your python package manager.
Below you find examples on how to install the latest version for some of them:
```bash
# Using pip
pip install git+https://github.com/dblp/pyandre.git

# Using uv
uv add git+https://github.com/dblp/pyandre.git
```

# Library concept
The library consits of three classes, namely `Arid`, `Cluster` and `Result`.
`Arid` stands for authorship record identifier.
The library assumes that each authorship record can be identified by a unique string which is stored in an `Arid` object.
The `Cluster` class represents a cluster, eighter from the theoretical (correct) or empirical (computed) clusters.
A `Cluster` object basically contains the list of `Arid` objects that form the correspondning cluster.
The `Result` class contains the representation of all theoretical (correct) and empirical (computed) clusters.
These are passed in as two list consiting of `Cluster` objects, representing the individual clusters.
After the creation of a `Result` object, the evaluation metrics can be computed based on that object.

# Minimal example
```python
import pyandre


arid_1 = pyandre.Arid("arid_1")
arid_2 = pyandre.Arid("arid_2")
arid_3 = pyandre.Arid("arid_3")
arid_4 = pyandre.Arid("arid_4")
arid_5 = pyandre.Arid("arid_5")
arid_6 = pyandre.Arid("arid_6")
theoretical_clusters = [
    pyandre.Cluster([arid_1, arid_2, arid_3]),
    pyandre.Cluster([arid_4, arid_5]),
    pyandre.Cluster([arid_6])
]
empirical_clusters = [
    pyandre.Cluster([arid_1, arid_2, arid_4]),
    pyandre.Cluster([arid_3, arid_5]),
    pyandre.Cluster([arid_6])
]
result = pyandre.Result(theoretical_clusters, empirical_clusters)
print("ACP", result.compute_average_cluster_purity())
print("AAP", result.compute_average_author_purity())
print("K", result.compute_k())
print("pP", result.compute_pairwise_precision())
print("pR", result.compute_pairwise_recall())
print("pF1", result.compute_pairwise_f1())
print("cP", result.compute_cluster_precision())
print("cR", result.compute_cluster_recall())
print("cF1", result.compute_cluster_f1())
print("RCS", result.compute_ratio_of_cluster_size())
print("bP", result.compute_bp())
print("bR", result.compute_br())
print("bFa", result.compute_bfa())
```
