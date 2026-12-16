"""Validate the simulation files with Python's standard library."""
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree as ET

PACKAGE = Path(__file__).resolve().parents[1] / "src" / "irrigation_bot"


class DescriptionTests(TestCase):
    def setUp(self):
        self.robot = ET.parse(PACKAGE / "urdf/irrigation_bot_clean.urdf").getroot()
        self.launch = (PACKAGE / "launch/sim_launch.py").read_text(encoding="utf-8")

    def test_launch_assets(self):
        self.assertEqual(self.robot.tag, "robot")
        self.assertIn("irrigation_bot_clean.urdf", self.launch)
        world = ET.parse(PACKAGE / "worlds/irrigation_world.sdf")
        self.assertIsNotNone(world.find("world"))

    def test_wheels(self):
        drive = self.robot.find(".//plugin[@name='differential_drive_controller']")
        names = {j.get("name") for j in self.robot.findall("joint")}
        self.assertEqual(drive.findtext("num_wheel_pairs"), "2")
        for side in ("left", "right"):
            joints = [j.text for j in drive.findall(side + "_joint")]
            self.assertEqual(len(set(joints)), 2)
            self.assertTrue(set(joints) <= names)

    def test_sensor_topics(self):
        remaps = [r.text.split(":=")[-1] for r in self.robot.findall(".//remapping")]
        for topic in ("/irrigation_bot/image", "/irrigation_bot/scan"):
            self.assertIn(topic, remaps)
            self.assertIn(topic, self.launch)
