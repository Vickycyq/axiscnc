# -*- coding: utf-8 -*-
"""8 revised industry categories — name + short tag, in all 19 languages.
Key order: aerospace, robotics, medical, automotive, electronics, energy, marine, instrument
"""

NAMES = {
"en": ["Aerospace & Defense","Robotics & Automation","Medical & Healthcare","Automotive & EV","Electronics & Telecom","Energy","Marine","Instrument & Test Equipment"],
"es": ["Aeroespacial y Defensa","Robótica y Automatización","Médico y Salud","Automoción y VE","Electrónica y Telecomunicaciones","Energía","Marino","Instrumentación y Equipos de Prueba"],
"fr": ["Aéronautique et Défense","Robotique et Automatisation","Médical et Santé","Automobile et VE","Électronique et Télécoms","Énergie","Marine","Instruments et Équipements d'Essai"],
"pt": ["Aeroespacial e Defesa","Robótica e Automação","Médico e Saúde","Automotivo e VE","Eletrônica e Telecomunicações","Energia","Marítimo","Instrumentos e Equipamentos de Teste"],
"de": ["Luft- und Raumfahrt & Verteidigung","Robotik & Automatisierung","Medizin & Gesundheitswesen","Automotive & E-Mobilität","Elektronik & Telekommunikation","Energie","Marine","Instrumente & Prüfgeräte"],
"it": ["Aerospazio e Difesa","Robotica e Automazione","Medico e Sanità","Automotive e VE","Elettronica e Telecomunicazioni","Energia","Marino","Strumentazione e Attrezzature di Prova"],
"pl": ["Lotnictwo i Obrona","Robotyka i Automatyzacja","Medycyna i Opieka Zdrowia","Motoryzacja i EV","Elektronika i Telekomunikacja","Energetyka","Morskie","Przyrządy i Sprzęt Testowy"],
"ru": ["Аэрокосмос и Оборона","Робототехника и Автоматизация","Медицина и Здравоохранение","Автопром и Электромобили","Электроника и Телекоммуникации","Энергетика","Морская","Приборы и Испытательное Оборудование"],
"hu": ["Repülőgépipar és Védelem","Robotika és Automatizálás","Orvosi és Egészségügy","Autóipar és EV","Elektronika és Távközlés","Energia","Tengerészet","Műszerek és Vizsgálóberendezések"],
"th": ["อวกาศและกลาโหม","หุ่นยนต์และระบบอัตโนมัติ","การแพทย์และสุขภาพ","ยานยนต์และรถไฟฟ้า","อิเล็กทรอนิกส์และโทรคมนาคม","พลังงาน","ทางทะเล","เครื่องมือและอุปกรณ์ทดสอบ"],
"vi": ["Hàng không & Quốc phòng","Robot & Tự động hóa","Y tế & Chăm sóc sức khỏe","Ô tô & Xe điện","Điện tử & Viễn thông","Năng lượng","Hàng hải","Dụng cụ & Thiết bị Thí nghiệm"],
"ms": ["Aeroangkasa & Pertahanan","Robotik & Automasi","Perubatan & Kesihatan","Automotif & EV","Elektronik & Telekomunikasi","Tenaga","Marin","Instrumen & Peralatan Ujian"],
"id": ["Dirgantara & Pertahanan","Robotika & Otomatisasi","Medis & Kesehatan","Otomotif & EV","Elektronika & Telekomunikasi","Energi","Kelautan","Instrumen & Peralatan Uji"],
"ja": ["航空宇宙・防衛","ロボティクス・自動化","医療・ヘルスケア","自動車・EV","エレクトロニクス・通信","エネルギー","海洋","計測・試験機器"],
"ko": ["항공우주 및 국방","로보틱스 및 자동화","의료 및 헬스케어","자동차 및 EV","전자 및 통신","에너지","해양","계측 및 시험 장비"],
"sv": ["Flyg & Försvar","Robotik & Automation","Medicin & Hälsovård","Fordon & EV","Elektronik & Telekom","Energi","Marin","Instrument & Testutrustning"],
"ar": ["الفضاء والدفاع","الروبوتات والأتمتة","الطب والرعاية الصحية","السيارات والمركبات الكهربائية","الإلكترونيات والاتصالات","الطاقة","بحري","الأجهزة ومعدات الاختبار"],
"kk": ["Аэроғарыш және қорғаныс","Робототехника және автоматика","Медицина және денсаулық сақтау","Автомобиль және EV","Электроника және телекоммуникация","Энергетика","Теңіз","Аспаптар және сынау жабдықтары"],
"uz": ["Aviatsiya va mudofaa","Robotika va avtomatlashtirish","Tibbiyot va sog'liqni saqlash","Avtomobil va EV","Elektronika va telekommunikatsiya","Energiya","Dengiz","Asboblar va sinov uskunalari"],
}

TAGS = {
"en": ["AS9100-ready","End-effectors","Biocompatible","High-volume runs","Housings & heat sinks","High-pressure parts","Corrosion-resistant","Precision fixtures"],
"es": ["Listo para AS9100","Efectores finales","Biocompatible","Producción de alto volumen","Carcasas y disipadores","Piezas de alta presión","Resistente a la corrosión","Utensajes de precisión"],
"fr": ["Prêt AS9100","Effecteurs finaux","Biocompatible","Séries à haut volume","Boîtiers et dissipateurs","Pièces haute pression","Résistant à la corrosion","Montages de précision"],
"pt": ["Pronto para AS9100","Efetores finais","Biocompatível","Produção de alto volume","Gabinetes e dissipadores","Peças de alta pressão","Resistente à corrosão","Dispositivos de precisão"],
"de": ["AS9100-bereit","Endeffektoren","Biokompatibel","Großserien","Gehäuse & Kühlkörper","Hochdruckteile","Korrosionsbeständig","Präzisionsvorrichtungen"],
"it": ["Pronto AS9100","Effettori finali","Biocompatibile","Produzione ad alto volume","Alloggi e dissipatori","Pezzi ad alta pressione","Resistente alla corrosione","Attrezzi di precisione"],
"pl": ["Gotowe do AS9100","Chwytaki","Biokompatybilne","Produkcja wielkoseryjna","Obudowy i radiatory","Części wysokociśnieniowe","Odporne na korozję","Oprzyrządowanie precyzyjne"],
"ru": ["Готово к AS9100","Захватные устройства","Биосовместимые","Крупносерийное производство","Корпуса и радиаторы","Высоконапорные детали","Коррозионностойкие","Прецизионная оснастка"],
"hu": ["AS9100-kész","End-effectorok","Biokompatibilis","Nagytömegű gyártás","Házak és hűtőbordák","Nagynyomású alkatrészek","Korrózióálló","Precíziós szerelvények"],
"th": ["พร้อม AS9100","อุปกรณ์ปลายแขน","เข้ากันได้ทางชีวภาพ","การผลิตปริมาณสูง","ตัวเรือนและฮีตซิงก์","ชิ้นส่วนแรงดันสูง","ทนการกัดกร่อน","อุปกรณ์จับยึดความแม่นยำ"],
"vi": ["Sẵn sàng AS9100","Đầu công cụ","Tương thích sinh học","Sản xuất số lượng lớn","Vỏ và tản nhiệt","Chi tiết áp suất cao","Chống ăn mòn","Đồ gá chính xác"],
"ms": ["Sedia AS9100","End-effector","Biokompatibel","Pengeluaran volum tinggi","Casing & heatsink","Bahagian tekanan tinggi","Tahan kakisan","Lekap tepat"],
"id": ["Siap AS9100","End-effector","Biokompatibel","Produksi volume tinggi","Casing & heatsink","Komponen tekanan tinggi","Tahan korosi","Fixture presisi"],
"ja": ["AS9100対応","エンドエフェクタ","生体適合","大量生産","筐体・ヒートシンク","高圧部品","耐食性","精密治具"],
"ko": ["AS9100 대응","엔드 이펙터","생체 적합","대량 생산","하우징 및 히트싱크","고압 부품","내식성","정밀 지그"],
"sv": ["AS9100-redo","End-effektorer","Biokompatibel","Högvolym","Höljen & kylflänsar","Högtrycksdelar","Korrosionsbeständig","Precisionsfixturer"],
"ar": ["جاهز لـ AS9100","المشغلات الطرفية","متوافق حيويًا","إنتاج بكميات كبيرة","العلب والمبددات الحرارية","قطع عالية الضغط","مقاوم للتآكل","تركيبات دقيقة"],
"kk": ["AS9100 дайын","Соңғы эффекторлар","Биокомпонентті","Жоғары көлемді өндіріс","Қораптар және радиаторлар","Жоғары қысымды бөлшектер","Коррозияға төзімді","Дәлдік құрал-саймандар"],
"uz": ["AS9100 tayyor","Oxirgi effektorlar","Biologik mos","Yuqori hajmli ishlab chiqarish","Korpuslar va issiqlik qabul qilgichlar","Yuqori bosimli qismlar","Korroziyaga chidamli","Aniq moslamalar"],
}

IND_KEYS = ["aerospace","robotics","medical","automotive","electronics","energy","marine","instrument"]
IND_IMAGES = {
 "aerospace":"aerospace-defense.jpg","robotics":"robotics-automation.jpg","medical":"medical-healthcare.jpg",
 "automotive":"automotive-ev.jpg","electronics":"electronics-telecom.jpg","energy":"energy.jpg",
 "marine":"marine.jpg","instrument":"instrument-test.jpg",
}

def i18n_for(code):
    names = NAMES.get(code, NAMES["en"])
    tags = TAGS.get(code, TAGS["en"])
    out = {}
    for i, k in enumerate(IND_KEYS):
        out["ind8_"+k] = names[i]
        out["ind8_"+k+"_tag"] = tags[i]
    return out
