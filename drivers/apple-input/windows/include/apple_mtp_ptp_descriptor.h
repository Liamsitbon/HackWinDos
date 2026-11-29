#pragma once
/*
 * J613 Precision Touchpad report descriptor, version 2 (AppleMtpInput).
 *
 * = the J313 descriptor (apple_precision_touchpad_descriptor.h: Windows
 *   Precision Touchpad TLC with input report 1, Device Capabilities feature
 *   report 2, Device Certification Status feature report 3, Configuration TLC
 *   with Input Mode report 4 and Selective Reporting report 5)
 * + a Mouse TLC with input report 6.
 *
 * Microsoft "Required HID Top-Level Collections" (touchpad): the touchpad and
 * configuration collections are mandatory, "basic mouse mode support" is
 * optional but recommended. "Configuration Collection": input mode 0 reports
 * through the mouse collection, 3 through the Precision Touchpad collection;
 * before the host sets mode 3 a device reports as a mouse. "Mouse
 * Collection": Generic Desktop / Mouse with relative X, Y and left/right
 * buttons. The globals are reset first because they carry over from the
 * configuration collection (unit seconds, physical maximum 65535).
 *
 * Report layout version (README-J613.md, "Guest report formats"):
 *   1  input report 1 = 5 x {Confidence, Tip, 6 pad, Contact ID, X, Y},
 *      Scan Time, Contact Count, Button 1        (35 bytes, J313 layout)
 *   2  + Confidence from palm detection, + mouse input report 6 (6 bytes)
 */
#include "apple_precision_touchpad_descriptor.h"
#include "apple_mtp.h"

#define AI_MTP_PTP_DESCRIPTOR_VERSION 2u

static const uint8_t AiMtpMouseCollection[] = {
    0x05, 0x01,             /* Usage Page (Generic Desktop) */
    0x09, 0x02,             /* Usage (Mouse) */
    0xa1, 0x01,             /* Collection (Application) */
    0x85, AI_MTP_MOUSE_REPORT_ID,
    0x09, 0x01,             /*   Usage (Pointer) */
    0xa1, 0x00,             /*   Collection (Physical) */
    0x05, 0x09,             /*     Usage Page (Button) */
    0x19, 0x01,             /*     Usage Minimum (1) */
    0x29, 0x03,             /*     Usage Maximum (3) */
    0x15, 0x00,             /*     Logical Minimum (0) */
    0x25, 0x01,             /*     Logical Maximum (1) */
    0x55, 0x00,             /*     Unit Exponent (0) */
    0x65, 0x00,             /*     Unit (None) */
    0x35, 0x00,             /*     Physical Minimum (0) */
    0x45, 0x00,             /*     Physical Maximum (0) */
    0x75, 0x01,             /*     Report Size (1) */
    0x95, 0x03,             /*     Report Count (3) */
    0x81, 0x02,             /*     Input (Data, Var, Abs): buttons */
    0x95, 0x05,             /*     Report Count (5) */
    0x81, 0x03,             /*     Input (Const): padding */
    0x05, 0x01,             /*     Usage Page (Generic Desktop) */
    0x09, 0x30,             /*     Usage (X) */
    0x09, 0x31,             /*     Usage (Y) */
    0x09, 0x38,             /*     Usage (Wheel) */
    0x15, 0x81,             /*     Logical Minimum (-127) */
    0x25, 0x7f,             /*     Logical Maximum (127) */
    0x75, 0x08,             /*     Report Size (8) */
    0x95, 0x03,             /*     Report Count (3) */
    0x81, 0x06,             /*     Input (Data, Var, Rel) */
    0x05, 0x0c,             /*     Usage Page (Consumer) */
    0x0a, 0x38, 0x02,       /*     Usage (AC Pan) */
    0x95, 0x01,             /*     Report Count (1) */
    0x81, 0x06,             /*     Input (Data, Var, Rel) */
    0xc0,                   /*   End Collection */
    0xc0,                   /* End Collection */
};

#define AI_MTP_PTP_DESCRIPTOR_SIZE \
    (AI_PTP_DESCRIPTOR_SIZE + sizeof(AiMtpMouseCollection))

/* Build the full J613 descriptor for the trackpad's axes; false if they are unusable. */
static __inline bool AiMtpPtpDescriptorBuild(
    uint8_t *destination, size_t capacity,
    const struct ai_trackpad_axis_contract *axes)
{
    if (!destination || capacity < AI_MTP_PTP_DESCRIPTOR_SIZE ||
        !AiPrecisionTouchpadDescriptorPatch(destination, capacity, axes))
        return false;
    AI_MEMCPY(destination + AI_PTP_DESCRIPTOR_SIZE, AiMtpMouseCollection,
              sizeof(AiMtpMouseCollection));
    return true;
}
