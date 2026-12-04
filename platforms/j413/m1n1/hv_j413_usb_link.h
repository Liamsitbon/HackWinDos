/* SPDX-License-Identifier: MIT */
#ifndef HV_J413_USB_LINK_H
#define HV_J413_USB_LINK_H

#include <stdbool.h>
#include <stdint.h>

struct j413_usb_link_status {
    uint32_t connector;
    uint32_t data;
    bool connector_valid;
    bool data_valid;
};

// CD321x uses the TPS status / data status registers. The Linux tipd driver
// treats these as distinct snapshots. Unknown reads must stay distinguishable
// from a valid detached or inactive value of zero.
typedef int (*j413_usb_status_read)(void *context, uint8_t reg, uint32_t *value);

static inline struct j413_usb_link_status j413_usb_read_link(j413_usb_status_read read,
                                                            void *context)
{
    struct j413_usb_link_status result = {0};
    result.connector_valid = read(context, 0x1a, &result.connector) == 0;
    result.data_valid = read(context, 0x5f, &result.data) == 0;
    return result;
}

#define J413_USB_PLUG_PRESENT (1u << 0)
#define J413_USB_PLUG_FLIPPED (1u << 4)
#define J413_USB_POWER_SOURCE (1u << 5)
#define J413_USB_DATA_HOST    (1u << 6)
#define J413_USB_VBUS_SHIFT   20
#define J413_USB_DATA_PRESENT (1u << 0)
#define J413_USB_DATA_USB2    (1u << 4)
#define J413_USB_DATA_USB3    (1u << 5)

#if defined(M1N1_J413) && defined(M1N1_NO_PROXY) && defined(J413_EARLY_LOG_GUID)
void j413_usb_link_report(void);
#endif

#endif
