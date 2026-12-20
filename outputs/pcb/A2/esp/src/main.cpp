// A1 engineering diagnostic only. No motion commands, recording, credentials or cloud calls.
// VM physically disconnected. Unplug module for USB service. Reinsert only with all power off.
#include <Arduino.h>
#include <driver/i2s.h>
#include <WiFi.h>
#include <cmath>
#include "health.hpp"
static Health watchdog;
constexpr int pitch=8,yaw=21,tag=5;
static void outputsOff(){
 for(int p:{pitch,yaw,4,6,7,15,16}){
  int level=(p==pitch||p==yaw)?HIGH:LOW;
  digitalWrite(p,level);pinMode(p,OUTPUT);digitalWrite(p,level);
 }
}
void setup(){
 outputsOff(); watchdog.begin();watchdog.service(millis(),false); pinMode(tag,INPUT_PULLUP);Serial.begin(115200);
 WiFi.mode(WIFI_STA); WiFi.setAutoReconnect(true);
 // Existing lab provisioning only. No new network credentials are embedded.
 WiFi.begin();
 i2s_config_t cfg={};
 cfg.mode=(i2s_mode_t)(I2S_MODE_MASTER|I2S_MODE_RX|I2S_MODE_TX);
 cfg.sample_rate=24000; cfg.bits_per_sample=I2S_BITS_PER_SAMPLE_32BIT;
 cfg.channel_format=I2S_CHANNEL_FMT_RIGHT_LEFT;
 cfg.communication_format=I2S_COMM_FORMAT_STAND_I2S;
 cfg.dma_buf_count=6;cfg.dma_buf_len=96;cfg.tx_desc_auto_clear=true;
 i2s_pin_config_t pins={};pins.mck_io_num=-1;pins.bck_io_num=42;pins.ws_io_num=41;
 pins.data_in_num=40;pins.data_out_num=39;
 if(i2s_driver_install(I2S_NUM_0,&cfg,0,nullptr)!=ESP_OK||i2s_set_pin(I2S_NUM_0,&pins)!=ESP_OK){
  Serial.println("I2S setup failed");while(true)delay(1000);
 }
 i2s_zero_dma_buffer(I2S_NUM_0);
}
void loop(){
 // Hold tag 0.5s to request a single quiet 150ms tone, then local mic activity indication.
 static bool released=false,played=false;
 static uint32_t since=0,next=0,phase=0,remaining=0,monitor=0;
 int32_t buf[192]={};size_t count=0,bytes=0;
 if(i2s_read(I2S_NUM_0,buf,sizeof(buf),&count,pdMS_TO_TICKS(60))!=ESP_OK||count!=sizeof(buf)){
   Serial.println("RX failed");delay(100);return;
 }
 uint32_t now=millis();
 if(digitalRead(tag)==HIGH){released=true;played=false;since=now;}
 if(released&&!played&&now-since>=500){played=true;remaining=3600;monitor=now+3500;}
 int32_t peak=0;
 for(int j=0;j<192;j+=2){
  peak=max(peak,max(abs(buf[j]/256),abs(buf[j+1]/256)));
  int32_t v=0;
  if(remaining){v=int32_t(8000000*sin(6.283185307*phase/40));phase=(phase+1)%40;remaining--;}
  buf[j]=buf[j+1]=v;
 }
 if(i2s_write(I2S_NUM_0,buf,sizeof(buf),&bytes,pdMS_TO_TICKS(40))!=ESP_OK||bytes!=sizeof(buf))Serial.println("TX failed");
 if(int32_t(now-next)>=0){
  next=now+250;Serial.printf("network=%s peak=%ld\n",WiFi.isConnected()?"up":"down",(long)peak);
 }
 // After the test, convert mic activity to a bounded indicator, never raw audio.
 if(monitor&&int32_t(monitor-now)>0&&int32_t(monitor-now)<2900&&!remaining&&peak>10000){remaining=240;monitor=0;}
}
