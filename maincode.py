import time
import machine
import dht
import network
import urequests
import ubinascii
import json
from machine import Pin, ADC, PWM
dht_sensor = dht.DHT22(Pin(15)) 

soil_moisture = ADC(Pin(34))  


gas_sensor = ADC(Pin(32))  

trigger_pin = Pin(5, Pin.OUT)
echo_pin = Pin(18, Pin.IN)

def read_ultrasonic():
    trigger_pin.low()
    time.sleep_us(2)
    trigger_pin.high()
    time.sleep_us(10)
    trigger_pin.low()

    pulse_duration = machine.time_pulse_us(echo_pin, 1)
    distance = pulse_duration * 0.0344 / 2
    return distance
def connect_wifi():
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    wifi.connect('your_ssid', 'your_password')
    
    while not wifi.isconnected():
        time.sleep(1)
    
    print('Connected to Wi-Fi')
def send_email(subject, message, to_email):
    from_email = "your_email@gmail.com"
    password = "your_email_password"

    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = from_email
    msg['To'] = to_email

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(from_email, password)
        server.sendmail(from_email, to_email, msg.as_string())
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Error sending email: {e}")
def main():

    connect_wifi()

    while True:
   
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        humidity = dht_sensor.humidity()

        soil_moisture_value = soil_moisture.read()

        gas_level = gas_sensor.read()

        distance = read_ultrasonic()

        if distance < 10: 
            buzzer.on()
            led.on()
            send_email("Pest Detected!", "A pest is detected near your farm!", "receiver_email@gmail.com")
        else:
            buzzer.off()
            led.off()

        if soil_moisture_value < 500: 
            buzzer.on()
            led.on()
            send_email("Low Soil Moisture Alert!", "Soil moisture is low, potential pest activity.", "receiver_email@gmail.com")
        if gas_level > 500: 
            buzzer.on()
            led.on()
            send_email("High Gas Levels Detected!", "Gas levels are high, indicating potential pest activity.", "receiver_email@gmail.com")

        print(f"Temperature: {temp}°C, Humidity: {humidity}%")
        print(f"Soil Moisture: {soil_moisture_value}, Gas Level: {gas_level}")
        print(f"Distance: {distance} cm")

        time.sleep(10)
main()
