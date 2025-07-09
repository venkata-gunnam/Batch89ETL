import unittest

from src.services.s3_to_s3 import S3ToDB



class TestS3ToDBRead(unittest.TestCase):

    def test_read_with_numbers(self):
        etl = S3ToDB(5, 7)
        result = etl.read()
        self.assertEqual(result, 12)

    def test_invali_number(self):
        try:
            etl = S3ToDB('5', 7)
            result = etl.read()
            self.assertEqual(1, 2)
        except Exception as e:
            self.assertIn("can only concatenate str ", e.args[0])



if __name__ == '__main__':
    unittest.main()
