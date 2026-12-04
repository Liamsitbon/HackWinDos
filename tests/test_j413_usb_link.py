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

    def test_controller_command_does_not_overwrite_busy_or_wait_forever(self):
        cc = shutil.which("cc")
        if cc is None:
            self.skipTest("host C compiler unavailable")
        source_c = (ROOT / "m1n1_windows/src/tps6598x.c").read_text()
        command_start = source_c.index("int tps6598x_command(")
        next_function = source_c.index("int tps6598x_read_link_register(", command_start)
        command_end = source_c.rindex("#if defined(M1N1_J413)", command_start, next_function)
        command = source_c[command_start:command_end]
        powerup = source_c[source_c.index("int tps6598x_powerup("):]
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "command.c"
            executable = source.with_suffix("")
            source.write_text(r'''
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/types.h>
#define M1N1_J413
#define M1N1_NO_PROXY
#define USEC_PER_SEC 1000000
#define TPS_REG_CMD1 0x08
#define TPS_REG_DATA1 0x09
#define TPS_REG_POWER_STATE 0x20
#define TPS_CMD_INVALID 0x21434d44
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { void *i2c; u8 addr; } tps6598x_dev_t;
static unsigned reads, writes, delays, power_reads, mode;
static int i2c_smbus_write(void *bus, u8 addr, u8 reg, const u8 *data, size_t len)
{
    (void)bus;
    assert(addr == 1 && data && (reg == TPS_REG_CMD1 || reg == TPS_REG_DATA1));
    return writes++, (int)len;
}
static int i2c_smbus_read(void *bus, u8 addr, u8 reg, u8 *data, size_t len)
{
    (void)bus;
    assert(addr == 1 && reg == TPS_REG_DATA1 && len == 1);
    *data = 42;
    return 1;
}
static int i2c_smbus_read32(void *bus, u8 addr, u8 reg, u32 *value)
{
    (void)bus;
    assert(addr == 1 && reg == TPS_REG_CMD1 && reads < 10);
    reads++;
    if (mode == 2 && reads == 2) return -1;
    *value = mode == 1 ? 1 : mode == 3 && reads == 2 ? TPS_CMD_INVALID :
        reads == 1 ? 0 : mode == 4 || reads == 2 ? 1 : 0;
    return 0;
}
static int i2c_smbus_read8(void *bus, u8 addr, u8 reg, u8 *value)
{
    (void)bus;
    assert(addr == 1 && reg == TPS_REG_POWER_STATE);
    *value = power_reads++ == 0;
    return 0;
}
static u64 timeout_calculate(u32 usec) { assert(usec == USEC_PER_SEC); return 20; }
static bool timeout_expired(u64 deadline) { assert(deadline == 20); return delays >= 2; }
static void udelay(unsigned us) { assert(us == 100); delays++; }
''' + command + powerup + r'''
static void reset(unsigned setting)
{
    reads = writes = delays = power_reads = 0;
    mode = setting;
}
int main(void)
{
    tps6598x_dev_t dev = { .addr = 1 };
    u8 result;
    reset(0);
    assert(tps6598x_command(&dev, "TEST", NULL, 0, &result, 1) == 0);
    assert(reads == 3 && writes == 1 && delays == 1 && result == 42);
    reset(1);
    assert(tps6598x_command(&dev, "TEST", NULL, 0, NULL, 0) < 0 && writes == 0);
    reset(2);
    assert(tps6598x_command(&dev, "TEST", NULL, 0, NULL, 0) < 0 && reads == 2);
    reset(3);
    assert(tps6598x_command(&dev, "TEST", NULL, 0, NULL, 0) < 0 && delays == 0);
    reset(4);
    assert(tps6598x_command(&dev, "TEST", NULL, 0, NULL, 0) < 0 && delays == 2);
    reset(0);
    assert(tps6598x_powerup(&dev) == 0 && power_reads == 2);
    reset(1);
    assert(tps6598x_powerup(&dev) < 0 && power_reads == 1 && writes == 0);
    return 0;
}
''')
            subprocess.run([
                cc, "-std=c11", "-Wall", "-Wextra", "-Werror",
                "-fsanitize=address,undefined", str(source), "-o", str(executable),
            ], check=True)
            subprocess.run([executable], check=True, timeout=10)
