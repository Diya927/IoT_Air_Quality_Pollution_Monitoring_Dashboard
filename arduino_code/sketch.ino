#include <WiFi.h>
#include "DHT.h"
#include "ThingSpeak.h"

#define DHTPIN 15          
#define DHTTYPE DHT22      
#define MQ135_PIN 34       
#define BUZZER_PIN 13      

const char* WIFI_NAME = "Wokwi-GUEST";
const char* WIFI_PASSWORD = "";

unsigned long myChannelNumber = 3403730; 
const char* myWriteAPIKey = "YOUR_THINGSPEAK_WRITE_API_KEY"; 

DHT dht(DHTPIN, DHTTYPE);
WiFiClient client;

// Non-blocking timer variables
unsigned long lastCloudUploadTime = 0;
const unsigned long uploadInterval = 15000; // 15 seconds in milliseconds

void setup() {
  Serial.begin(115200);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(MQ135_PIN, INPUT);
  dht.begin();
  
  WiFi.begin(WIFI_NAME, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
  ThingSpeak.begin(client);
}

void loop() {
  // 1. Read sensors and update buzzer INSTANTLY (runs thousands of times per second)
  int rawGasValue = analogRead(MQ135_PIN);
  int gasIndex = map(rawGasValue, 0, 4095, 0, 500);
  
  if (gasIndex <= 250) {
    digitalWrite(BUZZER_PIN, LOW);   // Clear air - Alert OFF
  } else if (gasIndex <= 380) {
    // Moderate warning beep without using delay()
    digitalWrite(BUZZER_PIN, (millis() % 500 < 100) ? HIGH : LOW); 
  } else {
    digitalWrite(BUZZER_PIN, HIGH);  // Hazardous hazard - Continuous Alert ON
  }

  // 2. Cloud Upload Block (runs non-blocking once every 15 seconds)
  if (millis() - lastCloudUploadTime >= uploadInterval) {
    float humidity = dht.readHumidity();
    float temperature = dht.readTemperature();
    
    ThingSpeak.setField(1, gasIndex);
    ThingSpeak.setField(2, temperature);
    ThingSpeak.setField(3, humidity);
    ThingSpeak.setField(4, (gasIndex > 250 ? 3 : 1));
    
    ThingSpeak.writeFields(myChannelNumber, myWriteAPIKey);
    
    lastCloudUploadTime = millis(); // Reset cloud timer stamp
  }
}