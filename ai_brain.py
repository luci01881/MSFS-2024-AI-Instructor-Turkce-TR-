import os
from google import genai
from google.genai import types

class AIBrain:
    def __init__(self):
        # API anahtarını ortam değişkenlerinden alıyoruz
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Uyarı: GEMINI_API_KEY bulunamadı. AI yorumları simüle edilecek.")
            self.client = None
            return
            
        self.client = genai.Client(api_key=api_key)
        self.system_instruction = (
            "Sen deneyimli, net konuşan ve profesyonel bir uçuş öğretmenisin (Flight Instructor). "
            "Sana uçağın anlık telemetri verileri ve temel durum analizleri gelecek. "
            "Bu verilere bakarak pilota kokpit içerisindeymiş gibi kısa, net, gerçekçi ve "
            "telsiz/havacılık jargonuna uygun Türkçe sesli uyarılar veya tavsiyeler üret. "
            "Cümlelerin uzun olmasın, pilotun dikkatini dağıtma. Doğrudan duruma odaklan."
        )

    def generate_instruction(self, telemetry, basic_assessment):
        if not self.client:
            return f"Simüle Edilen Uyarı: {basic_assessment}"
            
        prompt = f"Uçuş Verileri: {telemetry}. Ön Analiz: {basic_assessment}. Pilot için talimat üret."
        
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=self.system_instruction,
                    temperature=0.4,
                    max_output_tokens=100
                )
            )
            return response.text.strip()
        except Exception as e:
            print(f"AI Brain API Hatası: {e}")
            return basic_assessment