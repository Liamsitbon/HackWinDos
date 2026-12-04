/* SPDX-License-Identifier: MIT */
#ifndef HV_J413_EARLY_LOG_H
#define HV_J413_EARLY_LOG_H

enum j413_log_checkpoint {
    J413_LOG_INITIALIZED = 1,
    J413_LOG_HANDOFF,
    J413_LOG_STOP,
};

#if defined(J413_EARLY_LOG_GUID) && defined(M1N1_NO_PROXY) && defined(M1N1_J413)
void j413_early_log(enum j413_log_checkpoint point);
#else
static inline void j413_early_log(enum j413_log_checkpoint point)
{
    (void)point;
}
#endif

#endif
