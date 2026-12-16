#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_BMP3XX.h>
#include <Adafruit_BMP280.h>
#include <Adafruit_ICM20948.h>
#include <TinyGPS++.h>
#include <math.h>

// USB-powered, read-only avionics diagnostic. No radio or actuator outputs.
constexpr int MAIN_SDA=4, MAIN_SCL=5, AUX_SDA=1, AUX_SCL=2, GNSS_RX=6, GNSS_TX=7;
constexpr uint32_t GNSS_BAUD=9600, REPORT_MS=1000, FIX_MAX_AGE_MS=3000;
Adafruit_BMP3XX primary;
Adafruit_BMP280 secondary(&Wire1);
Adafruit_ICM20948 imu;
TinyGPSPlus gps;
HardwareSerial gnss(1);
bool pReady=false,sReady=false,iReady=false;

void number(double value, unsigned digits=2) {
    if (isfinite(value)) Serial.print(value,digits); else Serial.print("null");
}
void vec3(double x,double y,double z) {
    Serial.print("["); number(x,4); Serial.print(","); number(y,4);
    Serial.print(","); number(z,4); Serial.print("]");
}
bool pressureOK(double p) { return isfinite(p) && p>=30000.0 && p<=110000.0; }

void setup() {
    Serial.begin(115200);
    Wire.begin(MAIN_SDA,MAIN_SCL,100000);
    Wire1.begin(AUX_SDA,AUX_SCL,100000);
    Wire.setTimeOut(50);
    Wire1.setTimeOut(50);
    pReady=primary.begin_I2C(0x77,&Wire) || primary.begin_I2C(0x76,&Wire);
    sReady=secondary.begin(0x76) || secondary.begin(0x77);
    iReady=imu.begin_I2C(0x69,&Wire) || imu.begin_I2C(0x68,&Wire);
    gnss.begin(GNSS_BAUD,SERIAL_8N1,GNSS_RX,GNSS_TX);
}
void loop() {
    while(gnss.available()) gps.encode(gnss.read());
    static uint32_t last=0,seq=0;
    const uint32_t now=millis();
    if(now-last<REPORT_MS){delay(2); return;}
    last=now;
    double p1=NAN,p2=NAN,t1=NAN,t2=NAN;
    if(pReady && primary.performReading() && pressureOK(primary.pressure)) {
        p1=primary.pressure;t1=primary.temperature;
    }
    if(sReady){
        double p=secondary.readPressure();
        if(pressureOK(p)){p2=p;t2=secondary.readTemperature();}
    }
    sensors_event_t a{},g{},t{},m{};
    bool imuOK=iReady && imu.getEvent(&a,&g,&t,&m);
    bool fix=gps.location.isValid() && gps.location.age()<=FIX_MAX_AGE_MS;
    bool alt=gps.altitude.isValid() && gps.altitude.age()<=FIX_MAX_AGE_MS && fix;
    Serial.printf("{\"schema\":1,\"mode\":\"AVIONICS_BENCH\",\"seq\":%lu,\"uptime_ms\":%lu",(unsigned long)seq++,(unsigned long)now);
    Serial.print(",\"p1_pa\":");number(p1);
    Serial.print(",\"p2_pa\":");number(p2);
    Serial.print(",\"t1_c\":");number(t1);
    Serial.print(",\"t2_c\":");number(t2);
    Serial.print(",\"pressure_delta_pa\":");number(p1-p2);
    Serial.print(",\"accel_mps2\":");if(imuOK)vec3(a.acceleration.x,a.acceleration.y,a.acceleration.z);else Serial.print("null");
    Serial.print(",\"gyro_radps\":");if(imuOK)vec3(g.gyro.x,g.gyro.y,g.gyro.z);else Serial.print("null");
    Serial.print(",\"mag_ut\":");if(imuOK)vec3(m.magnetic.x,m.magnetic.y,m.magnetic.z);else Serial.print("null");
    Serial.print(",\"gnss_fix\":");Serial.print(fix?"true":"false");
    Serial.print(",\"lat_deg\":");number(fix?gps.location.lat():NAN,7);
    Serial.print(",\"lon_deg\":");number(fix?gps.location.lng():NAN,7);
    Serial.print(",\"gnss_msl_m\":");number(alt?gps.altitude.meters():NAN);
    Serial.print(",\"fix_age_ms\":");if(fix)Serial.print(gps.location.age());else Serial.print("null");
    Serial.print(",\"satellites\":");if(gps.satellites.isValid() && gps.satellites.age()<=FIX_MAX_AGE_MS)Serial.print(gps.satellites.value());else Serial.print("null");
    Serial.print(",\"hdop\":");number(gps.hdop.isValid() && gps.hdop.age()<=FIX_MAX_AGE_MS?gps.hdop.hdop():NAN);
    Serial.println("}");
}
