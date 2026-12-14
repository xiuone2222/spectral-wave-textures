import struct
import unittest
import generate as generator

class TestGenerator(unittest.TestCase):
    def test_waves(self):
        x=generator.sample()
        self.assertEqual(x.shape,(96,96))
        self.assertAlmostEqual(float(x.mean()),0)
        self.assertGreater(float(x.std()),0)
        self.assertTrue((x==generator.sample()).all())
        self.assertFalse((x==generator.sample(43)).all())
