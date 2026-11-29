"""Host tests for the J613 (MacBook Air M3) input path.

* apple_mtp_test: MTP 0x75 report <-> J313 SPI framing and 0xd9 dimensions.
* apple_mtp_touch_test: native MTP touch decode, contact tracking (ids,
  palms, suppression), Precision Touchpad and mouse report encoding.
* avhd_sim_test: the real AppleMtpInput device, transport, trackpad pipeline
  and VHF frontend against stand-in WDK headers and a model of the m1n1 AVHD
  page (VERSION 1 and 2), PnP/power callbacks included.
* strict warnings: the J613 driver sources compile cleanly with -Wpedantic
  -Wshadow -Wconversion (the CI WDK build treats warnings as errors).
"""
from pathlib import Path
import os
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "drivers" / "apple-input"
PROTOCOL = INPUT / "protocol"
WINDOWS = INPUT / "windows"
CC = os.environ.get("CC", "cc")
FLAGS = ["-std=c11", "-Wall", "-Wextra", "-Werror", "-Wno-unused-function"]
STRICT = FLAGS + ["-Wpedantic", "-Wshadow", "-Wconversion", "-Wsign-conversion"]

# AppleMtpInput.vcxproj sources that the host shims can build (driver.c and
# diagnostics.c need WDF/CNG declarations the shims do not have).
J613_DRIVER_SOURCES = (
    "device_avhd.c", "avhd_resources.c", "transport_avhd.c", "trackpad_pipeline.c",
    "vhf_frontend_avhd.c", "vhf_keyboard_avhd.c", "vhf_trackpad_avhd.c")
KERNEL_SHIM = ["-DAI_KERNEL_MODE", "-DAI_J613_AVHD",
               "-include", str(WINDOWS / "tests" / "host" / "ntddk.h"),
               "-I", str(WINDOWS / "tests" / "host"), "-I", str(WINDOWS / "include"),
               "-I", str(PROTOCOL / "include")]


def build_and_run(test, binary_name, sources, extra):
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / binary_name
        subprocess.run([CC, *FLAGS, *extra, str(test), *map(str, sources), "-o", str(binary)],
                       check=True, cwd=ROOT)
        return subprocess.run([str(binary)], check=True, cwd=ROOT,
                              capture_output=True, text=True).stdout


class AppleInputJ613Tests(unittest.TestCase):
    def test_mtp_adapter(self):
        out = build_and_run(
            PROTOCOL / "tests" / "apple_mtp_test.c", "apple_mtp_test",
            sorted((PROTOCOL / "src").glob("*.c")),
            ["-I", str(PROTOCOL / "include"), "-I", str(PROTOCOL / "tests")])
        self.assertIn("all tests passed", out)

    def test_mtp_touch(self):
        out = build_and_run(
            PROTOCOL / "tests" / "apple_mtp_touch_test.c", "apple_mtp_touch_test",
            sorted((PROTOCOL / "src").glob("*.c")),
            ["-I", str(PROTOCOL / "include")])
        self.assertIn("all tests passed", out)

    def test_avhd_transport_simulation(self):
        sources = [WINDOWS / "src" / name for name in J613_DRIVER_SOURCES]
        sources += sorted((PROTOCOL / "src").glob("*.c"))
        out = build_and_run(
            WINDOWS / "tests" / "avhd_sim_test.c", "avhd_sim_test", sources, KERNEL_SHIM)
        self.assertIn("all tests passed", out)

    def test_avhd_start_path(self):
        # device_avhd.c + avhd_resources.c against fake CM resource lists: the
        # shapes the first driver refused with 0xC0000182 before reading MAGIC,
        # the shapes that must still fail, and the registry start record.
        sources = [WINDOWS / "src" / name for name in ("device_avhd.c", "avhd_resources.c")]
        out = build_and_run(
            WINDOWS / "tests" / "avhd_start_test.c", "avhd_start_test", sources,
            KERNEL_SHIM)
        self.assertIn("all tests passed", out)

    def test_mtp_project_builds_the_start_path(self):
        project = (WINDOWS / "AppleMtpInput.vcxproj").read_text()
        self.assertIn('<ClCompile Include="src\\avhd_resources.c" />', project)
        self.assertIn('<ClInclude Include="include\\apple_input_avhd_start.h" />', project)

    def test_j613_sources_strict_warnings(self):
        for name in J613_DRIVER_SOURCES:
            subprocess.run([CC, *STRICT, *KERNEL_SHIM, "-c", str(WINDOWS / "src" / name),
                            "-o", os.devnull], check=True, cwd=ROOT)
        subprocess.run([CC, *STRICT, "-I", str(PROTOCOL / "include"), "-c",
                        str(PROTOCOL / "src" / "apple_mtp_touch.c"), "-o", os.devnull],
                       check=True, cwd=ROOT)
        subprocess.run([CC, *STRICT, "-DAI_KERNEL_MODE",
                        "-include", str(WINDOWS / "tests" / "host" / "ntddk.h"),
                        "-I", str(WINDOWS / "tests" / "host"), "-I", str(PROTOCOL / "include"),
                        "-c", str(PROTOCOL / "src" / "apple_mtp_touch.c"), "-o", os.devnull],
                       check=True, cwd=ROOT)

    def test_project_builds_the_j613_sources(self):
        project = (WINDOWS / "AppleMtpInput.vcxproj").read_text()
        compiled = re.findall(r'<ClCompile Include="([^"]+)"', project)
        names = {Path(p.replace("\\", "/")).name for p in compiled}
        self.assertIn("AI_J613_AVHD", project)
        for name in J613_DRIVER_SOURCES + ("driver.c", "diagnostics.c", "apple_mtp_touch.c"):
            self.assertIn(name, names)
        # the J313 frontend/VHF files must not be linked next to the J613 ones
        for name in ("vhf_frontend.c", "vhf_keyboard.c", "vhf_trackpad.c", "device.c",
                     "transport.c", "spi.c", "gpio.c"):
            self.assertNotIn(name, names)
        j313 = (WINDOWS / "AppleInput.vcxproj").read_text()
        self.assertNotIn("AI_J613_AVHD", j313)
        self.assertNotIn("_avhd.c", j313)

    def test_guest_format_versions_agree(self):
        """Driver headers, m1n1 and README describe the same guest format version."""
        avhd = (WINDOWS / "include" / "apple_input_avhd.h").read_text()
        descriptor = (WINDOWS / "include" / "apple_mtp_ptp_descriptor.h").read_text()
        readme = (WINDOWS / "README-J613.md").read_text()
        m1n1 = (ROOT / "m1n1_windows" / "src" / "hv_dchid.h").read_text()
        self.assertIn("#define AI_AVHD_KBD_LEDS  0x034u", avhd)
        self.assertIn("#define AI_AVHD_FEATURES  0x038u", avhd)
        self.assertIn("#define AI_AVHD_VERSION_KBD_LEDS 2u", avhd)
        self.assertIn("#define AI_MTP_PTP_DESCRIPTOR_VERSION 2u", descriptor)
        self.assertRegex(m1n1, r"#define HV_AVHD_VERSION\s+2\b")
        self.assertRegex(m1n1, r"#define HV_AVHD_KBD_LEDS\s+0x034\b")
        self.assertRegex(m1n1, r"#define HV_AVHD_FEATURES\s+0x038\b")
        self.assertIn("Guest report formats", readme)
        self.assertIn("AVHD VERSION 2", readme)


if __name__ == "__main__":
    unittest.main()
