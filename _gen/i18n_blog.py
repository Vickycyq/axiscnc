# -*- coding: utf-8 -*-
"""Blog resources hub — 6 categories + their subcategories.

Category names + descriptions: all 19 languages.
Subcategory names: translated for major languages, English fallback for the rest.
"""

CAT_KEYS = ["materials", "processes", "design", "applications", "finishing", "insights"]

INTRO = {
"en":"Everything we know about CNC machining, organised by topic. Start with the fundamentals or jump straight to the problem you need to solve today.",
"es":"Todo lo que sabemos sobre mecanizado CNC, organizado por temas. Empiece por lo básico o vaya directo al problema que necesita resolver hoy.",
"fr":"Tout ce que nous savons sur l'usinage CNC, classé par thème. Commencez par les bases ou passez directement au problème à résoudre.",
"pt":"Tudo o que sabemos sobre usinagem CNC, organizado por tema. Comece pelo básico ou vá direto ao problema que precisa resolver hoje.",
"de":"Alles, was wir über CNC-Bearbeitung wissen, nach Themen geordnet. Beginnen Sie mit den Grundlagen oder lösen Sie direkt Ihr aktuelles Problem.",
"it":"Tutto ciò che sappiamo sulla lavorazione CNC, organizzato per argomento. Inizi dalle basi o passa direttamente al problema da risolvere.",
"pl":"Wszystko, co wiemy o obróbce CNC, uporządkowane według tematów. Zacznij od podstaw lub przejdź do problemu, który chcesz rozwiązać.",
"ru":"Всё, что мы знаем о CNC-обработке, структурировано по темам. Начните с основ или переходите к задаче, которую нужно решить сейчас.",
"hu":"Mindent, amit a CNC megmunkálásról tudunk, témák szerint rendezve. Kezdje az alapokkal, vagy ugorjon a mai problémájához.",
"th":"ทุกสิ่งที่เรารู้เกี่ยวกับการขึ้นรูป CNC จัดหมวดหมู่ไว้ เริ่มจากพื้นฐานหรือไปที่ปัญหาที่ต้องแก้ไขได้เลย",
"vi":"Mọi điều chúng tôi biết về gia công CNC, được tổ chức theo chủ đề. Bắt đầu từ kiến thức cơ bản hoặc đi thẳng vào vấn đề cần giải quyết.",
"ms":"Semua yang kami tahu tentang pemesinan CNC, disusun mengikut topik. Mulakan dengan asas atau terus ke masalah yang perlu diselesaikan.",
"id":"Semua yang kami ketahui tentang pemesinan CNC, diatur berdasarkan topik. Mulai dari dasar atau langsung ke masalah yang perlu diselesaikan.",
"ja":"CNC加工に関するあらゆる知識をテーマ別に整理しました。基礎から始めるか、今日解決したい課題へ直接お進みください。",
"ko":"CNC 가공에 관한 모든 지식을 주제별로 정리했습니다. 기초부터 시작하거나 지금 해결할 문제로 바로 이동하세요.",
"sv":"Allt vi vet om CNC-bearbetning, organiserat efter ämne. Börja med grunderna eller gå direkt till problemet du vill lösa.",
"ar":"كل ما نعرفه عن تشغيل CNC، مُنظّم حسب الموضوع. ابدأ بالأساسيات أو انتقل مباشرة إلى المشكلة التي تريد حلها اليوم.",
"kk":"CNC өңдеу туралы білетініміздің бәрі тақырыптар бойынша реттелген. Негізден бастаңыз немесе бүгінгі мәселеге тікелей өтіңіз.",
"uz":"CNC ishlov berish haqidagi barcha bilimlarimiz mavzular bo'yicha tartiblangan. Asoslardan boshlang yoki bugungi muammoga o'ting.",
}

# (name, description) per category, per language
CATS = {
"en": [
 ("Materials & Machining Guides","Material properties, grade selection and how different alloys and plastics machine."),
 ("Machining Processes","How each process works, when to use it, and how to get the most out of it."),
 ("Design & DFM","Design rules that cut cost and lead time before a single chip is cut."),
 ("Industry Applications","How precision parts are specified and used in demanding sectors."),
 ("Surface Finishing","Finishes, coatings and post-processing for appearance and performance."),
 ("Industry Insights","Pricing, sourcing and market knowledge for buyers of machined parts."),
],
"es": [
 ("Guías de Materiales y Mecanizado","Propiedades de materiales, selección de grados y cómo se mecanizan aleaciones y plásticos."),
 ("Procesos de Mecanizado","Cómo funciona cada proceso, cuándo usarlo y cómo aprovecharlo al máximo."),
 ("Diseño y DFM","Reglas de diseño que reducen coste y plazo antes de cortar la primera viruta."),
 ("Aplicaciones Industriales","Cómo se especifican y usan las piezas de precisión en sectores exigentes."),
 ("Acabados Superficiales","Acabados, recubrimientos y post-procesado para apariencia y rendimiento."),
 ("Información del Sector","Precios, abastecimiento y conocimiento de mercado para compradores."),
],
"fr": [
 ("Guides des Matériaux et de l'Usinage","Propriétés des matériaux, choix des nuances et usinabilité des alliages et plastiques."),
 ("Procédés d'Usinage","Fonctionnement de chaque procédé, quand l'utiliser et comment l'optimiser."),
 ("Conception et DFM","Règles de conception qui réduisent coût et délai avant la première coupe."),
 ("Applications Industrielles","Comment les pièces de précision sont spécifiées et utilisées dans les secteurs exigeants."),
 ("Traitements de Surface","Finitions, revêtements et post-traitement pour l'apparence et la performance."),
 ("Actualités du Secteur","Prix, approvisionnement et connaissance du marché pour les acheteurs."),
],
"de": [
 ("Material- und Bearbeitungsleitfäden","Materialeigenschaften, Sortenwahl und Bearbeitbarkeit von Legierungen und Kunststoffen."),
 ("Bearbeitungsverfahren","Wie jedes Verfahren funktioniert, wann es sinnvoll ist und wie man es nutzt."),
 ("Konstruktion & DFM","Konstruktionsregeln, die Kosten und Vorlaufzeit vor dem ersten Schnitt senken."),
 ("Branchenanwendungen","Wie Präzisionsteile in anspruchsvollen Branchen spezifiziert und eingesetzt werden."),
 ("Oberflächenveredelung","Finishes, Beschichtungen und Nachbearbeitung für Aussehen und Leistung."),
 ("Brancheneinblicke","Preise, Beschaffung und Marktwissen für Käufer bearbeiteter Teile."),
],
"pt": [
 ("Guias de Materiais e Usinagem","Propriedades dos materiais, seleção de ligas e como diferentes materiais são usinados."),
 ("Processos de Usinagem","Como cada processo funciona, quando usá-lo e como aproveitá-lo melhor."),
 ("Design e DFM","Regras de projeto que reduzem custo e prazo antes do primeiro corte."),
 ("Aplicações Industriais","Como peças de precisão são especificadas e usadas em setores exigentes."),
 ("Acabamentos de Superfície","Acabamentos, revestimentos e pós-processamento para aparência e desempenho."),
 ("Insights do Setor","Preços, fornecimento e conhecimento de mercado para compradores."),
],
"it": [
 ("Guide ai Materiali e alla Lavorazione","Proprietà dei materiali, scelta delle leghe e lavorabilità di metalli e plastiche."),
 ("Processi di Lavorazione","Come funziona ogni processo, quando usarlo e come sfruttarlo al meglio."),
 ("Progettazione e DFM","Regole di progetto che riducono costo e tempi prima del primo taglio."),
 ("Applicazioni Industriali","Come i pezzi di precisione vengono specificati e usati nei settori esigenti."),
 ("Finiture Superficiali","Finiture, rivestimenti e post-lavorazione per aspetto e prestazioni."),
 ("Approfondimenti di Settore","Prezzi, approvvigionamento e conoscenza di mercato per gli acquirenti."),
],
"pl": [
 ("Przewodniki po Materiałach i Obróbce","Właściwości materiałów, dobór gatunków i skrawalność stopów oraz tworzyw."),
 ("Procesy Obróbki","Jak działa każdy proces, kiedy go stosować i jak go wykorzystać."),
 ("Projektowanie i DFM","Zasady projektowania obniżające koszt i czas przed pierwszym cięciem."),
 ("Zastosowania Przemysłowe","Jak części precyzyjne są określane i stosowane w wymagających branżach."),
 ("Obróbka Powierzchni","Wykończenia, powłoki i obróbka końcowa dla wyglądu i wydajności."),
 ("Analizy Branżowe","Ceny, zaopatrzenie i wiedza rynkowa dla kupujących."),
],
"ru": [
 ("Руководства по Материалам и Обработке","Свойства материалов, выбор марок и обрабатываемость сплавов и пластиков."),
 ("Процессы Обработки","Как работает каждый процесс, когда его применять и как использовать наилучшим образом."),
 ("Конструкция и DFM","Правила проектирования, снижающие стоимость и срок до первого реза."),
 ("Отраслевые Применения","Как точные детали задаются и применяются в требовательных отраслях."),
 ("Обработка Поверхности","Отделка, покрытия и постобработка для внешнего вида и характеристик."),
 ("Обзоры Отрасли","Цены, закупки и знание рынка для покупателей."),
],
"hu": [
 ("Anyag- és Megmunkálási Útmutatók","Anyagtulajdonságok, ötvözet- és műanyagválasztás és megmunkálhatóság."),
 ("Megmunkálási Folyamatok","Hogyan működik minden folyamat, mikor használjuk és hogyan hozzuk ki belőle a legtöbbet."),
 ("Tervezés és DFM","Tervezési szabályok, amelyek csökkentik a költséget és az átfutást az első vágás előtt."),
 ("Iparági Alkalmazások","Hogyan határozzák meg és használják a precíziós alkatrészeket igényes ágazatokban."),
 ("Felületkezelés","Felületi bevonatok és utókezelés megjelenésre és teljesítményre."),
 ("Iparági Betekintések","Árak, beszerzés és piaci ismeretek alkatrész-vásárlóknak."),
],
"th": [
 ("คู่มือวัสดุและการขึ้นรูป","คุณสมบัติวัสดุ การเลือกเกรด และความสามารถในการขึ้นรูปโลหะผสมและพลาสติก"),
 ("กระบวนการขึ้นรูป","แต่ละกระบวนการทำงานอย่างไร เมื่อใดควรใช้ และวิธีใช้ให้เกิดประโยชน์สูงสุด"),
 ("การออกแบบและ DFM","กฎการออกแบบที่ลดต้นทุนและระยะเวลาก่อนการตัดชิ้นแรก"),
 ("การใช้งานในอุตสาหกรรม","วิธีกำหนดและใช้งานชิ้นส่วนความแม่นยำในอุตสาหกรรมที่ท้าทาย"),
 ("การตกแต่งผิว","การตกแต่งผิว การเคลือบ และการบำบัดหลังการผลิตเพื่อรูปลักษณ์และประสิทธิภาพ"),
 ("ข้อมูลเชิงลึกอุตสาหกรรม","ราคา การจัดหา และความรู้ตลาดสำหรับผู้ซื้อ"),
],
"vi": [
 ("Hướng dẫn Vật liệu & Gia công","Tính chất vật liệu, lựa chọn mác và khả năng gia công của hợp kim và nhựa."),
 ("Quy trình Gia công","Mỗi quy trình hoạt động thế nào, khi nào dùng và cách tối ưu."),
 ("Thiết kế & DFM","Quy tắc thiết kế giảm chi phí và thời gian trước khi cắt đầu tiên."),
 ("Ứng dụng Công nghiệp","Cách chi tiết chính xác được quy định và sử dụng trong ngành khắt khe."),
 ("Hoàn thiện Bề mặt","Hoàn thiện, phủ và xử lý sau để tăng thẩm mỹ và hiệu năng."),
 ("Thông tin Ngành","Giá cả, tìm nguồn cung và kiến thức thị trường cho người mua."),
],
"ms": [
 ("Panduan Bahan & Pemesinan","Sifat bahan, pemilihan gred dan kebolehmesinan aloi serta plastik."),
 ("Proses Pemesinan","Bagaimana setiap proses berfungsi, bila menggunakannya dan cara mengoptimumkannya."),
 ("Reka Bentuk & DFM","Peraturan reka bentuk yang mengurangkan kos dan masa sebelum potongan pertama."),
 ("Aplikasi Industri","Bagaimana bahagian ketepatan ditentukan dan digunakan dalam sektor mencabar."),
 ("Kemasan Permukaan","Kemasan, salutan dan pasca-proses untuk penampilan dan prestasi."),
 ("Wawasan Industri","Harga, sumber dan pengetahuan pasaran untuk pembeli."),
],
"id": [
 ("Panduan Material & Pemesinan","Sifat material, pemilihan grade dan kemampuan mesin logam serta plastik."),
 ("Proses Pemesinan","Bagaimana tiap proses bekerja, kapan menggunakannya dan cara mengoptimalkannya."),
 ("Desain & DFM","Aturan desain yang menekan biaya dan waktu sebelum potongan pertama."),
 ("Aplikasi Industri","Bagaimana komponen presisi ditentukan dan dipakai di sektor menuntut."),
 ("Finishing Permukaan","Finishing, pelapis dan pasca-proses untuk tampilan dan kinerja."),
 ("Wawasan Industri","Harga, sumber pasokan dan pengetahuan pasar untuk pembeli."),
],
"ja": [
 ("材料・加工ガイド","材料特性、グレード選定、合金やプラスチックの被削性について。"),
 ("加工プロセス","各プロセスの仕組み、使いどころ、最大限に活かす方法。"),
 ("設計とDFM","最初の切削前にコストとリードタイムを削る設計ルール。"),
 ("業界アプリケーション","要求の厳しい分野で精密部品がどう仕様決定・使用されるか。"),
 ("表面仕上げ","外観と性能のための仕上げ、コーティング、後処理。"),
 ("業界インサイト","加工部品の購入者向けの価格、調達、市場知識。"),
],
"ko": [
 ("재료 및 가공 가이드","재료 특성, 재종 선택, 합금과 플라스틱의 가공성에 대해."),
 ("가공 공정","각 공정의 원리, 사용 시점, 최적 활용 방법."),
 ("설계 및 DFM","첫 절삭 전에 비용과 리드타임을 줄이는 설계 규칙."),
 ("산업 적용","까다로운 산업에서 정밀 부품이 어떻게 규정되고 사용되는가."),
 ("표면 마감","외관과 성능을 위한 마감, 코팅, 후처리."),
 ("산업 인사이트","가공 부품 구매자를 위한 가격, 조달, 시장 지식."),
],
"sv": [
 ("Material- och Bearbetningsguider","Materialegenskaper, sortval och bearbetbarhet hos legeringar och plaster."),
 ("Bearbetningsprocesser","Hur varje process fungerar, när den används och hur den optimeras."),
 ("Konstruktion & DFM","Konstruktionsregler som sänker kostnad och ledtid före första skär."),
 ("Branschtillämpningar","Hur precisionsdelar specificeras och används i krävande branscher."),
 ("Ytbehandling","Finisher, beläggningar och efterbehandling för utseende och prestanda."),
 ("Branschinsikter","Priser, upphandling och marknadskunskap för köpare."),
],
"ar": [
 ("أدلة المواد والتشغيل","خصائص المواد واختيار الدرجات وقابلية تشغيل السبائك والبلاستيك."),
 ("عمليات التشغيل","كيف تعمل كل عملية ومتى تستخدم وكيف تحقق أقصى استفادة."),
 ("التصميم وDFM","قواعد تصميم تخفض التكلفة والمدة قبل أول قطع."),
 ("تطبيقات الصناعة","كيف تُحدد القطع الدقيقة وتُستخدم في القطاعات المتطلبة."),
 ("التشطيب السطحي","التشطيبات والطلاءات والمعالجة اللاحقة للمظهر والأداء."),
 ("رؤى الصناعة","الأسعار والتوريد ومعرفة السوق لمشترَي القطع."),
],
"kk": [
 ("Материалдар мен өңдеу нұсқаулықтары","Материал қасиеттері, марка таңдау және қорытпалар мен пластмассаларды өңдеу."),
 ("Өңдеу процестері","Әр процесс қалай жұмыс істейді, қашан қолданылады және қалай оңтайландырылады."),
 ("Жобалау және DFM","Бірінші кесу алдында шығын мен мерзімді азайтатын жобалау ережелері."),
 ("Салалық қолданыс","Дәлдік бөлшектер талапшыл салаларда қалай анықталады және қолданылады."),
 ("Бетті өңдеу","Сырт келбет пен өнімділік үшін өңдеу, жабын және кейінгі өңдеу."),
 ("Салалық шолулар","Баға, жеткізу және нарық білімі сатып алушылар үшін."),
],
"uz": [
 ("Materiallar va ishlov berish qo'llanmalari","Material xususiyatlari, marka tanlash va qotishma hamda plastiklarning ishlanuvchanligi."),
 ("Ishlov berish jarayonlari","Har bir jarayon qanday ishlaydi, qachon qo'llaniladi va qanday optimallashtiriladi."),
 ("Dizayn va DFM","Birinchi kesishdan oldin xarajat va muddatni kamaytiradigan dizayn qoidalari."),
 ("Soha qo'llanmalari","Aniq qismlar talabchan sohalarda qanday belgilanadi va qo'llaniladi."),
 ("Yuzaga ishlov berish","Ko'rinish va samaradorlik uchun pardozlash, qoplash va keyingi ishlov."),
 ("Soha tahlillari","Narxlar, yetkazib berish va bozor bilimi xaridorlar uchun."),
],
}

# Subcategory slugs + English names (canonical). Order matters.
SUBS = {
 "materials": [
  ("aluminum-alloys","Aluminum Alloys"),
  ("stainless-tool-steel","Stainless Steel & Tool Steel"),
  ("titanium-high-temp","Titanium & High-temperature Alloys"),
  ("copper-brass-bronze","Copper, Brass & Bronze"),
  ("engineering-plastics","Engineering Plastics"),
  ("material-comparison","Material Comparison"),
 ],
 "processes": [
  ("milling-hsm","Milling & High-Speed Machining"),
  ("turning-mill-turn","Turning & Mill-Turn"),
  ("five-axis","5-Axis Machining"),
  ("edm-wire-cutting","EDM & Wire Cutting"),
  ("drilling-reaming-tapping","Drilling, Reaming, Tapping"),
  ("grinding-finishing","Grinding & Precision Finishing Processes"),
 ],
 "design": [
  ("tolerances-fits","Tolerances & Fits"),
  ("dfm-tips","DFM Design Tips"),
  ("thin-wall","Thin-wall Design"),
  ("hole-thread","Hole & Thread Design"),
  ("fixture-tooling","Fixture & Tooling Design"),
 ],
 "applications": [
  ("aerospace-defense","Aerospace & Defense"),
  ("robotics-automation","Robotics & Automation"),
  ("medical-devices","Medical Devices"),
  ("semiconductor","Semiconductor Equipment"),
  ("automotive-ev","Automotive & EV"),
  ("instrument-test","Instrument & Test Equipment"),
 ],
 "finishing": [
  ("anodizing","Anodizing"),
  ("passivation-coating","Passivation & Coating"),
  ("shot-peening","Shot Peening"),
  ("deburring-polishing","Deburring & Polishing"),
  ("black-oxide-pvd","Black Oxide & PVD Coating"),
 ],
 "insights": [
  ("cost-pricing","Cost & Pricing Guides"),
  ("supplier-sourcing","Supplier Sourcing Tips"),
  ("market-trends","Market Trends"),
  ("manufacturing-comparisons","Manufacturing Comparisons"),
 ],
}

# Subcategory translations for major languages; others fall back to English.
SUBS_TRANS = {
"es": {
 "Aluminum Alloys":"Aleaciones de aluminio","Stainless Steel & Tool Steel":"Acero inoxidable y para herramientas",
 "Titanium & High-temperature Alloys":"Titanio y aleaciones de alta temperatura","Copper, Brass & Bronze":"Cobre, latón y bronce",
 "Engineering Plastics":"Plásticos de ingeniería","Material Comparison":"Comparación de materiales",
 "Milling & High-Speed Machining":"Fresado y mecanizado de alta velocidad","Turning & Mill-Turn":"Torneado y fresado-torneado",
 "5-Axis Machining":"Mecanizado de 5 ejes","EDM & Wire Cutting":"Electroerosión y corte por hilo",
 "Drilling, Reaming, Tapping":"Taladrado, escariado y roscado","Grinding & Precision Finishing Processes":"Rectificado y acabados de precisión",
 "Tolerances & Fits":"Tolerancias y ajustes","DFM Design Tips":"Consejos de diseño DFM","Thin-wall Design":"Diseño de paredes delgadas",
 "Hole & Thread Design":"Diseño de agujeros y roscas","Fixture & Tooling Design":"Diseño de utillajes",
 "Aerospace & Defense":"Aeroespacial y defensa","Robotics & Automation":"Robótica y automatización","Medical Devices":"Dispositivos médicos",
 "Semiconductor Equipment":"Equipos semiconductores","Automotive & EV":"Automoción y VE","Instrument & Test Equipment":"Instrumentación y equipos de prueba",
 "Anodizing":"Anodizado","Passivation & Coating":"Pasivación y recubrimiento","Shot Peening":"Granallado",
 "Deburring & Polishing":"Desbarbado y pulido","Black Oxide & PVD Coating":"Óxido negro y recubrimiento PVD",
 "Cost & Pricing Guides":"Guías de costes y precios","Supplier Sourcing Tips":"Consejos de búsqueda de proveedores",
 "Market Trends":"Tendencias del mercado","Manufacturing Comparisons":"Comparativas de fabricación",
},
"fr": {
 "Aluminum Alloys":"Alliages d'aluminium","Stainless Steel & Tool Steel":"Acier inoxydable et acier à outils",
 "Titanium & High-temperature Alloys":"Titane et alliages à haute température","Copper, Brass & Bronze":"Cuivre, laiton et bronze",
 "Engineering Plastics":"Plastiques techniques","Material Comparison":"Comparaison des matériaux",
 "Milling & High-Speed Machining":"Fraisage et usinage à grande vitesse","Turning & Mill-Turn":"Tournage et tournage-fraisage",
 "5-Axis Machining":"Usinage 5 axes","EDM & Wire Cutting":"Électroérosion et découpe au fil",
 "Drilling, Reaming, Tapping":"Perçage, alésage et taraudage","Grinding & Precision Finishing Processes":"Rectification et finitions de précision",
 "Tolerances & Fits":"Tolérances et ajustements","DFM Design Tips":"Conseils de conception DFM","Thin-wall Design":"Conception de parois minces",
 "Hole & Thread Design":"Conception de trous et filetages","Fixture & Tooling Design":"Conception de montages et outillages",
 "Aerospace & Defense":"Aéronautique et défense","Robotics & Automation":"Robotique et automatisation","Medical Devices":"Dispositifs médicaux",
 "Semiconductor Equipment":"Équipements semi-conducteurs","Automotive & EV":"Automobile et VE","Instrument & Test Equipment":"Instruments et équipements d'essai",
 "Anodizing":"Anodisation","Passivation & Coating":"Passivation et revêtement","Shot Peening":"Grenaillage",
 "Deburring & Polishing":"Ébavurage et polissage","Black Oxide & PVD Coating":"Oxydation noire et revêtement PVD",
 "Cost & Pricing Guides":"Guides des coûts et prix","Supplier Sourcing Tips":"Conseils de recherche de fournisseurs",
 "Market Trends":"Tendances du marché","Manufacturing Comparisons":"Comparaisons de procédés",
},
}

def cat_i18n(code):
    cats = CATS.get(code, CATS["en"])
    out = {"blog_intro": INTRO.get(code, INTRO["en"])}
    for i, k in enumerate(CAT_KEYS):
        out["blog_cat_"+k] = cats[i][0]
        out["blog_cat_"+k+"_desc"] = cats[i][1]
    return out

def sub_name(code, english):
    return SUBS_TRANS.get(code, {}).get(english, english)

def sub_i18n(code):
    out = {}
    for cat, items in SUBS.items():
        for slug, en_name in items:
            out["blog_sub_" + cat + "_" + slug] = sub_name(code, en_name)
    return out
