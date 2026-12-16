#include <Arduino.h>
// Synthetic bench data only. No flight actuator, RF, or recovery output.
void setup(){Serial.begin(115200);}
void loop(){
  static uint32_t seq=0;
  Serial.printf("{\"mode\":\"BENCH_SYNTHETIC\",\"seq\":%lu,\"uptime_ms\":%lu}\n",(unsigned long)seq++,(unsigned long)millis());
  delay(1000);
}
