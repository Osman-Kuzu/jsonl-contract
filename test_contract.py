import unittest

from contract import validate


class ContractTest(unittest.TestCase):
    def test_missing_and_wrong_types(self):
        schema = {"id": "int", "name": "str"}
        rows = [{"id": 1, "name": "ok"}, {"id": "2", "name": "bad"}]
        self.assertEqual(validate(schema, rows), [(2, "id expected int")])


if __name__ == "__main__":
    unittest.main()
