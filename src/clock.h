// UTC clock helpers for the Ambient Display. The iNaturalist URL needs the current UTC time.
// SNTP (started in net.cpp) normally sets the clock; if NTP is blocked on the network, net.cpp
// falls back to the "Date" header of an https reply, parsed here.
// Pure C time code, no Arduino calls, so it can be tested on a laptop.
#pragma once
#include <time.h>

// Year from which the clock counts as set (before the first sync it reads 1970).
const int kClockValidYear = 2025;

// True if t is a real, synced time (year >= kClockValidYear).
bool clockIsValidTime(time_t t);

// Parse an HTTP Date header value in RFC 1123 form, e.g. "Sat, 28 Nov 2026 17:14:12 GMT", into
// seconds since 1970 UTC. Returns false (out unchanged) for anything malformed or empty.
// Computes UTC directly, so it does not depend on the TZ setting the way mktime() does.
bool clockParseHttpDate(const char* s, time_t& out);
