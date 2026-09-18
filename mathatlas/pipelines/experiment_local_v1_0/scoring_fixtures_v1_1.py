"""Fabricated format-contract examples; not the private mathematical benchmark."""
CASES = [
    ("numeric ok", "ANSWER: 7", {"answer_format": "numeric", "value": 7}, True),
    ("numeric fraction", "ANSWER: 3/11", {"answer_format": "numeric", "value": "3/11"}, True),
    ("numeric wrong", "ANSWER: 8", {"answer_format": "numeric", "value": 7}, False),
    ("expression equivalent", "ANSWER: b+2*a", {"answer_format": "expression", "value": "2*a+b"}, True),
    ("expression wrong", "ANSWER: b+a", {"answer_format": "expression", "value": "2*a+b"}, False),
    ("inequality ok", "ANSWER: u <= 3 <= v", {"answer_format": "inequality", "value": "u<=3<=v"}, True),
    ("inequality wrong", "ANSWER: u < 3 < v", {"answer_format": "inequality", "value": "u<=3<=v"}, False),
    ("json ok", 'ANSWER: {"flag": false}', {"answer_format": "json", "value": {"flag": False}}, True),
    ("json wrong", 'ANSWER: {"flag": true}', {"answer_format": "json", "value": {"flag": False}}, False),
    ("matrix ok", "ANSWER: [[1,2],[3,4]]", {"answer_format": "matrix", "value": [[1,2],[3,4]]}, True),
    ("matrix wrong", "ANSWER: [[1,2],[3,5]]", {"answer_format": "matrix", "value": [[1,2],[3,4]]}, False),
    ("triples order", "ANSWER: [[4,6],[4,5],[5,6]]", {"answer_format": "triples", "value": [[4,5],[4,6],[5,6]]}, True),
    ("set ok", "ANSWER: {2, 5, 8}", {"answer_format": "set", "value": [2,5,8]}, True),
    ("set wrong", "ANSWER: {2, 6, 8}", {"answer_format": "set", "value": [2,5,8]}, False),
    ("unmarked last line", "A short derivation.\nThe answer is 7.", {"answer_format": "numeric", "value": 7}, True),
]
