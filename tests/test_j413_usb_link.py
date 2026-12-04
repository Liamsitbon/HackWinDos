from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class UsbLinkTests(unittest.TestCase):
    def test_connector_and_data_reads_distinguish_detached_from_unavailable(self):
        cc = shutil.which("cc")
        if cc is None:
            self.skipTest("host C compiler unavailable")
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "link.c"
            executable = source.with_suffix("")
            source.write_text(r'''
#include <assert.h>
#include "hv_j413_usb_link.h"

struct input {
    unsigned reads;
    unsigned fail;
    uint32_t connector;
    uint32_t data;
};

static int sample(void *context, uint8_t reg, uint32_t *value)
{
    struct input *input = context;
    unsigned call = ++input->reads;
    assert(reg == (call == 1 ? 0x1a : 0x5f));
    if (input->fail & call)
        return -1;
    *value = call == 1 ? input->connector : input->data;
    return 0;
}

int main(void)
{
    struct input input = {0};
    struct j413_usb_link_status status = j413_usb_read_link(sample, &input);
    assert(input.reads == 2 && status.connector_valid && status.data_valid);
    assert(status.connector == 0 && status.data == 0);
    for (unsigned mask = 0; mask < 4; mask++) {
        input = (struct input){0, mask,
            J413_USB_PLUG_PRESENT | J413_USB_PLUG_FLIPPED | J413_USB_POWER_SOURCE |
            J413_USB_DATA_HOST | (1u << J413_USB_VBUS_SHIFT),
            J413_USB_DATA_PRESENT | J413_USB_DATA_USB3};
        status = j413_usb_read_link(sample, &input);
        assert(input.reads == 2);
        assert(status.connector_valid == !(mask & 1));
        assert(status.data_valid == !(mask & 2));
        if (status.connector_valid)
            assert(status.connector == 0x100071);
        if (status.data_valid)
            assert(status.data == 0x21 && !(status.data & J413_USB_DATA_USB2));
    }
    return 0;
}
''')
            subprocess.run([
                cc, "-std=c11", "-Wall", "-Wextra", "-Werror",
                "-fsanitize=address,undefined", "-I", str(ROOT / "platforms/j413/m1n1"),
                str(source), "-o", str(executable),
            ], check=True)
            subprocess.run([executable], check=True)
