#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define NUM_MESSAGES 10

int main() {
  srand(time(NULL));

  for (int i = 0; i < NUM_MESSAGES; i++) {
    char icao[7];
    snprintf(icao, sizeof(icao), "A%05d", rand() % 100000);

    float lat = -90.0f + ((float)rand() / RAND_MAX) * 180.0f;
    float lon = -180.0f + ((float)rand() / RAND_MAX) * 360.0f;
    int alt = rand() % 45000;
    long ts = (long)time(NULL) + i;

    printf("ADSB,%s,%.4f,%.4f,%d,%ld\n", icao, lat, lon, alt, ts);
  }

  return 0;
}
