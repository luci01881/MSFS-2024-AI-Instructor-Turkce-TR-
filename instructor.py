import time
import sys
import os
from SimConnect import SimConnect, AircraftRequests
from ai_brain import AIBrain
from voice_engine import VoiceEngine

class FlightInstructor:
    def __init__(self):
        print("Sanal Uçuş Eğitmeni (Ugur Bilişim) başlatılıyor...")
        try:
            self.sm = SimConnect()
            self.aq = AircraftRequests(self.sm, _time=200)
            print("Simülatör bağlantısı başarılı. Uçuş verileri dinleniyor.")
        except Exception:
            print("Hata: Simülatör bulunamadı. Lütfen önce MSFS'i başlatın.")
            sys.exit(1)
            
        self.brain = AIBrain()
        self.voice = VoiceEngine()
        self.last_altitude = 0

    def get_flight_telemetry(self):
        try:
            altitude = self.aq.get("PLANE_ALTITUDE")
            airspeed = self.aq.get("AIRSPEED_INDICATED")
            pitch = self.aq.get("PLANE_PITCH_DEGREES")
            bank = self.aq.get("PLANE_BANK_DEGREES")
            on_ground = self.aq.get("SIM_ON_GROUND")
            
            return {
                "altitude": round(altitude, 1) if altitude else 0,
                "airspeed": round(airspeed, 1) if airspeed else 0,
                "pitch": round(pitch, 1) if pitch else 0,
                "bank": round(bank, 1) if bank else 0,
                "on_ground": bool(on_ground)
            }
        except Exception as e:
            print(f"Veri okunurken hata oluştu: {e}")
            return None

    def analyze_flight_state(self, telemetry):
        if not telemetry:
            return None
            
        current_alt = telemetry["altitude"]
        speed = telemetry["airspeed"]
        
        assessment = "Düz uçuş stabil."
        
        if telemetry["on_ground"]:
            if speed > 40:
                assessment = "Kalkış koşusu yapılıyor. Merkez hattında kalmaya dikkat et."
            else:
                assessment = "Apronda veya pist başındasınız. Kalkış için motor açın."
        elif current_alt > self.last_altitude + 5:
            if speed < 70:
                assessment = "Dikkat! Tırmanışta sürat çok düşük. Burnunu biraz ez."
            else:
                assessment = "Stabil tırmanış devam ediyor."
        elif current_alt < self.last_altitude - 5:
            if speed > 140:
                assessment = "Alçalmada sürat çok yüksek, motor gücünü azalt."
            else:
                assessment = "Düzgün alçalış sergileniyor."
                
        self.last_altitude = current_alt
        return assessment

    def run(self):
        print("Eğitmen aktif. Keyifli uçuşlar.")
        while True:
            data = self.get_flight_telemetry()
            if data:
                basic_assessment = self.analyze_flight_state(data)
                if basic_assessment:
                    ai_instruction = self.brain.generate_instruction(data, basic_assessment)
                    print(f"[Eğitmen]: {ai_instruction}")
                    self.voice.speak(ai_instruction)
            time.sleep(2)

if __name__ == "__main__":
    instructor = FlightInstructor()
    instructor.run()