// UTC clock helpers. See clock.h.
#include "clock.h"
#include <stdio.h>
#include <string.h>

namespace {

// Days from 1970-01-01 to a civil date (proleptic Gregorian), Howard Hinnant's days_from_civil.
long daysFromCivil(int y, int m, int d) {
  y -= m <= 2;
  const long era = (y >= 0 ? y : y - 399) / 400;
  const long yoe = y - era * 400;
  const long doy = (153L * (m + (m > 2 ? -3 : 9)) + 2) / 5 + d - 1;
  const long doe = yoe * 365 + yoe / 4 - yoe / 100 + doy;
  return era * 146097 + doe - 719468;
}

bool isLeap(int y) { return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0; }

}  // namespace

bool clockIsValidTime(time_t t) {
  struct tm utc;
  gmtime_r(&t, &utc);
  return utc.tm_year + 1900 >= kClockValidYear;
}

bool clockParseHttpDate(const char* s, time_t& out) {
  static const char* const kMonths = "JanFebMarAprMayJunJulAugSepOctNovDec";
  static const int kMonthDays[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
  if (s == nullptr) return false;
  char wday[4], mon[4], zone[4];
  int d, y, hh, mm, ss, used = 0;
  // "Sat, 28 Nov 2026 17:14:12 GMT": every field must be there, and nothing may follow.
  if (sscanf(s, "%3[A-Za-z], %d %3[A-Za-z] %d %d:%d:%d %3s%n", wday, &d, mon, &y, &hh, &mm, &ss,
             zone, &used) != 8 || s[used] != '\0') {
    return false;
  }
  if (strcmp(zone, "GMT") != 0 || strlen(mon) != 3) return false;
  const char* p = strstr(kMonths, mon);
  if (p == nullptr || (p - kMonths) % 3 != 0) return false;
  int m = (int)(p - kMonths) / 3 + 1;
  int maxDay = kMonthDays[m - 1] + (m == 2 && isLeap(y) ? 1 : 0);
  if (y < 1970 || y > 2100 || d < 1 || d > maxDay || hh > 23 || mm > 59 || ss > 60 ||
      hh < 0 || mm < 0 || ss < 0) {
    return false;
  }
  // time_t is 64-bit here; long is only 32-bit on the ESP32, so widen before multiplying.
  out = (time_t)daysFromCivil(y, m, d) * 86400 + (time_t)hh * 3600 + mm * 60 + ss;
  return true;
}
