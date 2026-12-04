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

    def test_late_sample_reuses_validated_paths_and_releases_handles(self):
        cc = shutil.which("cc")
        if cc is None:
            self.skipTest("host C compiler unavailable")
        patch = (ROOT / "platforms/j413/patches/m1n1-j413-usb-host-role.patch").read_text()
        body = "\n".join(line[1:] for line in patch.splitlines() if line.startswith("+"))
        first = body.index("static struct j413_usb_link_status usb1_sample_again")
        body = body[first:body.index("static void usb1_print_sample", first)]
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "late.c"
            executable = source.with_suffix("")
            source.write_text(r'''
#include <assert.h>
#include <stddef.h>
#include <string.h>
#include "hv_j413_usb_link.h"
typedef int i2c_dev_t;
typedef int tps6598x_dev_t;
static char usb1_i2c_path[] = "/arm-io/i2c-test";
static char usb1_hpm_path[] = "/arm-io/i2c-test/hpmBusManager/hpm1";
static int bus, device, failure, reads, bus_closes, device_closes;
static i2c_dev_t *i2c_init(const char *path)
{
    assert(!strcmp(path, usb1_i2c_path));
    return failure == 1 ? NULL : &bus;
}
static tps6598x_dev_t *tps6598x_init(const char *path, i2c_dev_t *i2c)
{
    assert(i2c == &bus && !strcmp(path, usb1_hpm_path));
    return failure == 2 ? NULL : &device;
}
static int tps6598x_read_link_register(void *dev, uint8_t reg, uint32_t *value)
{
    assert(dev == &device && (reg == 0x1a || reg == 0x5f));
    reads++;
    *value = 1;
    return 0;
}
static void tps6598x_shutdown(tps6598x_dev_t *dev) { assert(dev == &device); device_closes++; }
static void i2c_shutdown(i2c_dev_t *i2c) { assert(i2c == &bus); bus_closes++; }
''' + body + r'''
int main(void)
{
    struct j413_usb_link_status s = usb1_sample_again();
    assert(s.connector_valid && s.data_valid && reads == 2 && bus_closes == 1 && device_closes == 1);
    failure = 1;
    s = usb1_sample_again();
    assert(!s.connector_valid && !s.data_valid && bus_closes == 1 && device_closes == 1);
    failure = 2;
    s = usb1_sample_again();
    assert(!s.connector_valid && !s.data_valid && reads == 2 && bus_closes == 2 && device_closes == 1);
    return 0;
}
''')
            subprocess.run([
                cc, "-std=c11", "-Wall", "-Wextra", "-Werror",
                "-fsanitize=address,undefined", "-I", str(ROOT / "platforms/j413/m1n1"),
                str(source), "-o", str(executable),
            ], check=True)
            subprocess.run([executable], check=True)
