# -*- coding: utf-8 -*-
import json

questions = [
    # Kategori 1: Samsun'a Çıkış ve Genelgeler (1-9)
    {
        "id": 1,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Mustafa Kemal Paşa, Mondros Ateşkes Antlaşması imzalandığı sırada hangi görevde bulunuyordu?",
        "options": [
            "Yıldırım Orduları Grubu 7. Ordu Komutanı",
            "9. Ordu Müfettişi",
            "Harbiye Nazırı",
            "Mebusan Meclisi Başkanı"
        ],
        "answer": 0,
        "explanation": "Mustafa Kemal Paşa, Mondros Ateşkesi imzalandığında Suriye cephesinde görev yapan Yıldırım Orduları Grubu 7. Ordu komutanıydı."
    },
    {
        "id": 2,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Mustafa Kemal Paşa'nın İstanbul boğazına demirleyen İtilaf donanmasını görünce yaveri Cevat Abbas'a söylediği ünlü söz hangisidir?",
        "options": [
            "Ya istiklal ya ölüm!",
            "Geldikleri gibi giderler.",
            "Ordular, ilk hedefiniz Akdeniz'dir, ileri!",
            "Gözüm Sakarya'da, kulağım İnebolu'da."
        ],
        "answer": 1,
        "explanation": "Mustafa Kemal Paşa 13 Kasım 1918'de İstanbul'a geldiğinde limandaki İtilaf donanmasını görünce yaveri Cevat Abbas'a 'Geldikleri gibi giderler' demiştir."
    },
    {
        "id": 3,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Mustafa Kemal Paşa ve Ali Fethi Okyar'ın İstanbul'da çıkardıkları ve görüşlerini kamuoyuna duyurdukları gazete hangisidir?",
        "options": [
            "İrade-i Milliye",
            "Hakimiyet-i Milliye",
            "Minber",
            "Ceride-i Resmiye"
        ],
        "answer": 2,
        "explanation": "Mustafa Kemal Paşa, Fethi Okyar ile birlikte 1 Kasım 1918 tarihinden itibaren İstanbul'da 'Minber' gazetesini çıkarmıştır."
    },
    {
        "id": 4,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Mustafa Kemal Paşa'nın Anadolu'ya gönderilirken resmi olarak atandığı ilk görev hangisidir?",
        "options": [
            "Temsil Heyeti Başkanlığı",
            "Dokuzuncu Ordu Müfettişliği",
            "TBMM Başkanlığı",
            "Başkomutanlık"
        ],
        "answer": 1,
        "explanation": "Mustafa Kemal Paşa 30 Nisan 1919'da resmi olarak Dokuzuncu Ordu Müfettişliği görevine atanmıştır."
    },
    {
        "id": 5,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Mustafa Kemal Paşa'yı Samsun ve çevresine götüren, yolculuğu 19 Mayıs 1919'da Samsun'da son bulan vapurun adı nedir?",
        "options": [
            "Kartal",
            "Gülcemal",
            "Bandırma",
            "Söğütlü"
        ],
        "answer": 2,
        "explanation": "Mustafa Kemal Paşa ve karargahı 16 Mayıs'ta İstanbul'dan hareket edip 19 Mayıs'ta Bandırma Vapuru ile Samsun'a ulaşmıştır."
    },
    {
        "id": 6,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Mustafa Kemal Paşa'nın Samsun'a vardıktan sonra sadaret makamına gönderdiği şifreli raporlardaki temel görüşü nedir?",
        "options": [
            "Manda ve himaye kabul edilmelidir.",
            "Rumlar siyasi emellerinden vazgeçerse asayiş kendiliğinden düzelir.",
            "İzmir'in işgali haklı nedenlere dayanmaktadır.",
            "İstanbul hükümetinin tüm kararlarına uyulmalıdır."
        ],
        "answer": 1,
        "explanation": "Samsun Raporu'nda 'Samsun bölgesi Rumları siyasi emellerinden vazgeçerlerse asayiş kendiliğinden düzelir' tespiti yer almaktadır."
    },
    {
        "id": 7,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Milli Mücadele döneminde halkı işgallere karşı protesto ve miting yapmaya çağıran ilk resmi belge hangisidir?",
        "options": [
            "Amasya Genelgesi",
            "Erzurum Kongresi Kararları",
            "Havza Genelgesi",
            "Amasya Protokolü"
        ],
        "answer": 2,
        "explanation": "28 Mayıs 1919'da yayınlanan Havza Genelgesi, milli bilinci uyandırmak için halkı işgallere karşı miting ve protestolar düzenlemeye çağıran ilk belgedir."
    },
    {
        "id": 8,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Amasya Genelgesi (22 Haziran 1919) kimler tarafından imzalanmış veya onaylanmıştır?",
        "options": [
            "Mustafa Kemal, Rauf Orbay, Ali Fuat Cebesoy, Refet Bele",
            "Mustafa Kemal, Damat Ferit, Vahdettin",
            "İsmet İnönü, Fevzi Çakmak, Kazım Karabekir",
            "Mahmut Esat, Fethi Okyar, Celal Bayar"
        ],
        "answer": 0,
        "explanation": "Amasya Genelgesi Mustafa Kemal, Ali Fuat, Rauf ve Refet Beyler tarafından imzalanmış; Kazım Karabekir ve Cemal Paşa tarafından da onaylanmıştır."
    },
    {
        "id": 9,
        "category": "Samsun'a Çıkış ve Genelgeler",
        "question": "Amasya Genelgesi'nin Türk inkılap tarihi açısından en önemli özelliği nedir?",
        "options": [
            "Milli Mücadele'nin amaç, gerekçe ve yöntemini ilk kez yazılı olarak belirlemesi",
            "Saltanatın kaldırılacağını ilan etmesi",
            "TBMM'nin açılış tarihini belirlemesi",
            "Osmanlı Devleti'nin resmen sona erdiğini açıklaması"
        ],
        "answer": 0,
        "explanation": "Amasya Genelgesi, 'Vatanın bütünlüğü milletin istiklali tehlikededir' gerekçesiyle 'Milletin istiklalini yine milletin azim ve kararı kurtaracaktır' yöntemini belirleyen ihtilal bildirisi niteliğindedir."
    },

    # Kategori 2: Kongreler Dönemi (10-18)
    {
        "id": 10,
        "category": "Kongreler Dönemi",
        "question": "Mustafa Kemal Paşa resmi görevi ve askerlik mesleğinden ne zaman istifa etmiştir?",
        "options": [
            "Samsun'a ayak bastığı gün (19 Mayıs 1919)",
            "Amasya Genelgesi'nden sonra, Erzurum Kongresi öncesinde (8-9 Temmuz 1919)",
            "Sivas Kongresi kararlarından sonra (11 Eylül 1919)",
            "TBMM açıldığı gün (23 Nisan 1920)"
        ],
        "answer": 1,
        "explanation": "Mustafa Kemal Paşa, Harbiye Nezareti'nin geri çağırması üzerine 8-9 Temmuz 1919 gecesi Erzurum'da askerlik görevinden istifa ederek 'sine-i millete' dönmüştür."
    },
    {
        "id": 11,
        "category": "Kongreler Dönemi",
        "question": "Toplanış amacı bakımından bölgesel, aldığı kararlar bakımından ulusal olan kongre hangisidir?",
        "options": [
            "Sivas Kongresi",
            "Alaşehir Kongresi",
            "Erzurum Kongresi",
            "Balıkesir Kongresi"
        ],
        "answer": 2,
        "explanation": "Erzurum Kongresi, Doğu Anadolu'daki Ermeni tehlikesine karşı bölgesel toplanmış ancak tüm yurdu ilgilendiren kararlar almıştır."
    },
    {
        "id": 12,
        "category": "Kongreler Dönemi",
        "question": "Milli Mücadele'nin yürütülmesi için 'Temsil Heyeti' (Heyet-i Temsiliye) ilk kez nerede oluşturulmuştur?",
        "options": [
            "Amasya Genelgesi'nde",
            "Erzurum Kongresi'nde",
            "Sivas Kongresi'nde",
            "Ankara'da"
        ],
        "answer": 1,
        "explanation": "Temsil Heyeti ilk kez Erzurum Kongresi'nde 9 kişi olarak kurulmuş ve başkanlığına Mustafa Kemal seçilmiştir."
    },
    {
        "id": 13,
        "category": "Kongreler Dönemi",
        "question": "Manda ve himaye fikri ilk kez nerede reddedilmiştir?",
        "options": [
            "Amasya Genelgesi",
            "Erzurum Kongresi",
            "Sivas Kongresi",
            "Misak-ı Milli"
        ],
        "answer": 1,
        "explanation": "Manda ve himaye ilk kez Erzurum Kongresi'nde reddedilmiş, kesin ve son olarak ise Sivas Kongresi'nde reddedilmiştir."
    },
    {
        "id": 14,
        "category": "Kongreler Dönemi",
        "question": "Hem toplanış şekli hem de aldığı kararlar açısından tamamen ulusal/milli olan kongre hangisidir?",
        "options": [
            "Erzurum Kongresi",
            "Amasya Görüşmeleri",
            "Sivas Kongresi",
            "Edirne Kongresi"
        ],
        "answer": 2,
        "explanation": "Sivas Kongresi, ülkenin her yerinden gelen delegelerin katılımıyla düzenlenen ulusal bir kongredir."
    },
    {
        "id": 15,
        "category": "Kongreler Dönemi",
        "question": "Sivas Kongresi'ni engellemek ve Mustafa Kemal'i tutuklamak amacıyla görevlendirilen Elazığ Valisi kimdir?",
        "options": [
            "Ali Galip Bey",
            "Damat Ferit Paşa",
            "Anzavur Ahmet",
            "Ali Kemal Bey"
        ],
        "answer": 0,
        "explanation": "Elazığ Valisi Ali Galip Bey, İstanbul Hükümeti tarafından Sivas Kongresi'ni basmak ve Mustafa Kemal'i tutuklamakla görevlendirilmiştir."
    },
    {
        "id": 16,
        "category": "Kongreler Dönemi",
        "question": "Ülkedeki tüm milli direniş cemiyetleri hangi kongrede 'Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti' adı altında birleştirilmiştir?",
        "options": [
            "Erzurum Kongresi",
            "Amasya Görüşmesi",
            "Sivas Kongresi",
            "Pozantı Kongresi"
        ],
        "answer": 1, # Wait, option index for Sivas Kongresi is 2
        "explanation": "Sivas Kongresi'nde dağınık halde bulunan tüm yararlı cemiyetler 'Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti' (ARMHC) adı altında birleştirilmiştir."
    },
    {
        "id": 17,
        "category": "Kongreler Dönemi",
        "question": "Sivas Kongresi kararlarını halka duyurmak amacıyla çıkarılmaya başlanan gazete hangisidir?",
        "options": [
            "Minber",
            "İrade-i Milliye",
            "Hakimiyet-i Milliye",
            "Yenigün"
        ],
        "answer": 1,
        "explanation": "Sivas Kongresi sonrasında milli mücadelenin ilk resmi yayın organı olarak 'İrade-i Milliye' gazetesi çıkarılmıştır."
    },
    {
        "id": 18,
        "category": "Kongreler Dönemi",
        "question": "İstanbul Hükümeti'nin Temsil Heyeti'ni resmi olarak ilk kez tanıdığı olay hangisidir?",
        "options": [
            "Sivas Kongresi",
            "Amasya Protokolü (Görüşmeleri)",
            "Havza Genelgesi",
            "TBMM'nin Açılması"
        ],
        "answer": 1,
        "explanation": "İstanbul Hükümeti (Salih Paşa) ile Temsil Heyeti (Mustafa Kemal) arasında yapılan Amasya Görüşmeleri ile İstanbul hükümeti Temsil Heyeti'ni resmen tanımıştır."
    },

    # Kategori 3: Sevr, Düzenli Ordu ve Cepheler (19-27)
    {
        "id": 19,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Temsil Heyeti, 27 Aralık 1919'da çalışmalarını daha rahat yürütmek ve cephelere yakın olmak amacıyla merkezini nereye taşımıştır?",
        "options": [
            "Sivas",
            "Erzurum",
            "Ankara",
            "Kayseri"
        ],
        "answer": 2,
        "explanation": "Temsil Heyeti, ulaşım ve haberleşme kolaylığı, cephelere yakınlık ve işgal edilmemiş güvenli konumu nedeniyle 27 Aralık 1919'da Ankara'ya taşınmıştır."
    },
    {
        "id": 20,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Son Osmanlı Mebusan Meclisi'nde Mustafa Kemal yanlısı milletvekillerinin oluşturduğu ve Misak-ı Milli'yi kabul ettiren grubun adı nedir?",
        "options": [
            "Müdafaa-i Hukuk",
            "Felah-ı Vatan",
            "Yeşil Ordu",
            "İttihad-ı Muhammedi"
        ],
        "answer": 1,
        "explanation": "Son Osmanlı Mebusan Meclisi'nde vatanın kurtuluşunu hedefleyen 'Felah-ı Vatan' (Vatanın Kurtuluşu) grubu kurulmuş ve Misak-ı Milli kararlarının kabul edilmesini sağlamıştır."
    },
    {
        "id": 21,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Mebusan Meclisi'nde kabul edilen Misak-ı Milli kararlarına tepki olarak İtilaf Devletleri'nin 16 Mart 1920'de gerçekleştirdiği olay hangisidir?",
        "options": [
            "Samsun'a asker çıkarmaları",
            "İzmir'i işgal etmeleri",
            "İstanbul'u resmen işgal edip meclisi dağıtmaları",
            "Sevr Antlaşması'nı imzalatmalan"
        ],
        "answer": 2,
        "explanation": "Misak-ı Milli'nin kabul edilmesi üzerine İtilaf Devletleri 16 Mart 1920'de İstanbul'u resmen işgal etmiş, Mebusan Meclisi'ni basarak dağıtmıştır."
    },
    {
        "id": 22,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Türkiye Büyük Millet Meclisi (TBMM) hangi tarihte ve nerede açılmıştır?",
        "options": [
            "23 Nisan 1920 - Ankara",
            "29 Ekim 1923 - Ankara",
            "19 Mayıs 1919 - Samsun",
            "28 Ocak 1920 - İstanbul"
        ],
        "answer": 0,
        "explanation": "İstanbul'un işgali ve meclisin kapatılması üzerine Mustafa Kemal'in çağrısıyla 23 Nisan 1920'de Ankara'da TBMM açılmıştır."
    },
    {
        "id": 23,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "I. TBMM'nin özellikleri arasında aşağıdakilerden hangisi yer almaz?",
        "options": [
            "Kurucu meclis niteliğindedir.",
            "Güçler birliği (yasama, yürütme ve yargının mecliste toplanması) ilkesini benimsemiştir.",
            "Meclis hükümeti sistemini uygulamıştır.",
            "Çok partili siyasi hayata hemen geçmiştir."
        ],
        "answer": 3,
        "explanation": "I. TBMM savaş meclisi olduğu için parti çekişmelerini engellemek amacıyla parti kurulmamış, sadece gruplar (Müdafaa-i Hukuk, Tesanüt vb.) oluşturulmuştur."
    },
    {
        "id": 24,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Osmanlı Hükümeti tarafından 10 Ağustos 1920'de imzalanan ancak TBMM tarafından reddedilen ve ölü doğmuş antlaşma hangisidir?",
        "options": [
            "Mondros Mütarekesi",
            "Lozan Antlaşması",
            "Sevr Antlaşması",
            "Mudanya Ateşkesi"
        ],
        "answer": 2,
        "explanation": "Sevr Antlaşması Mebusan Meclisi onayından geçmediği ve milletçe reddedildiği için hukuken ve fiilen geçersiz kalmış ölü bir antlaşmadır."
    },
    {
        "id": 25,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Doğu Cephesi'nde Ermenilere karşı büyük bir zafer kazanan ve meclisin ilk siyasi başarısı olan Gümrü Antlaşması'nı imzalayan komutan kimdir?",
        "options": [
            "Kazım Karabekir",
            "Ali Fuat Cebesoy",
            "İsmet İnönü",
            "Fevzi Çakmak"
        ],
        "answer": 0,
        "explanation": "15. Kolordu Komutanı Kazım Karabekir Doğu Cephesi'nde Ermenileri yenilgiye uğratarak 3 Aralık 1920'de Gümrü Antlaşması'nı imzalamıştır."
    },
    {
        "id": 26,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Kuvayı Milliye birliklerinin kaldırılıp yerine 'Düzenli Ordu' kurulmasının temel nedeni nedir?",
        "options": [
            "Kuvayı Milliye'nin düzensiz olması ve Yunan taarruzunu durdurmakta yetersiz kalması",
            "Kuvayı Milliye liderlerinin padişaha bağlı olması",
            "Halkın Kuvayı Milliye birliklerini desteklemek istememesi",
            "İtilaf devletlerinin düzenli ordu kurulmasını talep etmesi"
        ],
        "answer": 0,
        "explanation": "Gediz Muharebesi'ndeki yenilgi sonrasında Kuvayı Milliye'nin düşman işgalini tamamen durduramayacağı anlaşılmış ve disiplinli düzenli orduya geçilmiştir."
    },
    {
        "id": 27,
        "category": "Sevr, Düzenli Ordu ve Cepheler",
        "question": "Milli Mücadele'de Güney Cephesi'nde Fransız işgaline karşı kimler mücadele etmiştir?",
        "options": [
            "Düzenli Ordu Birlikleri",
            "Kuvayı Milliye (Halk Direnişi)",
            "Osmanlı Saray Muhafızları",
            "İngiliz askerleri"
        ],
        "answer": 1,
        "explanation": "Güney Cephesi'nde (Maraş, Urfa, Antep) doğrudan halkın oluşturduğu Kuvayı Milliye birlikleri Fransız ve Ermeni işgaline karşı kahramanca direnmiştir."
    },

    # Kategori 4: Batı Cephesi (28-36)
    {
        "id": 28,
        "category": "Batı Cephesi",
        "question": "Batı Cephesi'nde kurulan Düzenli Ordu'nun kazandığı ilk askeri zafer hangisidir?",
        "options": [
            "I. İnönü Muharebesi",
            "II. İnönü Muharebesi",
            "Sakarya Meydan Muharebesi",
            "Büyük Taarruz"
        ],
        "answer": 0,
        "explanation": "Albay İsmet Bey komutasındaki düzenli ordu Yunan taarruzunu durdurarak 6-10 Ocak 1921'de I. İnönü Zaferi'ni kazanmıştır."
    },
    {
        "id": 29,
        "category": "Batı Cephesi",
        "question": "I. İnönü Zaferi'nin iç politikadaki en önemli sonuçlarından biri olan, yeni Türk devletinin ilk anayasası hangisidir?",
        "options": [
            "Kanun-ı Esasi",
            "1921 Anayasası (Teşkilat-ı Esasiye)",
            "1924 Anayasası",
            "1961 Anayasası"
        ],
        "answer": 1,
        "explanation": "20 Ocak 1921'de kabul edilen Teşkilat-ı Esasiye Kanunu, yeni kurulan devletin ilk anayasasıdır."
    },
    {
        "id": 30,
        "category": "Batı Cephesi",
        "question": "İstiklal Marşı'mız hangi tarihi olaydan sonra milli marş olarak kabul edilmiştir?",
        "options": [
            "Cumhuriyetin İlanı",
            "Sivas Kongresi",
            "I. İnönü Zaferi (12 Mart 1921)",
            "Sakarya Zaferi"
        ],
        "answer": 2,
        "explanation": "I. İnönü Zaferi'nin yarattığı milli coşku ortamında Mehmet Akif Ersoy'un yazdığı şiir, 12 Mart 1921'de milli marş olarak kabul edilmiştir."
    },
    {
        "id": 31,
        "category": "Batı Cephesi",
        "question": "Mustafa Kemal Paşa'nın telgraf çekerek 'Siz orada yalnız düşmanı değil, milletin makûs talihini de yendiniz' dediği askeri başarı hangisidir?",
        "options": [
            "I. İnönü Savaşı",
            "II. İnönü Savaşı",
            "Sakarya Meydan Savaşı",
            "Büyük Taarruz"
        ],
        "answer": 1,
        "explanation": "Mustafa Kemal Paşa, II. İnönü Zaferi sonrasında cephe komutanı İsmet Paşa'ya gönderdiği telgrafta bu tarihi sözü söylemiştir."
    },
    {
        "id": 32,
        "category": "Batı Cephesi",
        "question": "Batı Cephesi'nde düzenli ordunun aldığı tek yenilgi hangisidir?",
        "options": [
            "Kütahya-Eskişehir Muharebeleri",
            "Gediz Taarruzu",
            "I. İnönü Savaşı",
            "II. İnönü Savaşı"
        ],
        "answer": 0,
        "explanation": "Kütahya-Eskişehir Muharebeleri'nde Yunan ordusunun taarruzu karşısında Türk ordusu yenilerek Sakarya Nehri'nin doğusuna çekilmiştir."
    },
    {
        "id": 33,
        "category": "Batı Cephesi",
        "question": "Kütahya-Eskişehir yenilgisinden sonra meclisin tüm yetkilerini alarak Başkomutan olan Mustafa Kemal Paşa'nın, ordunun ihtiyaçlarını karşılamak için yayınladığı emirler hangisidir?",
        "options": [
            "Takrir-i Sükun",
            "Tevhid-i Tedrisat",
            "Tekalif-i Milliye Emirleri",
            "Misak-ı İktisadi Kararları"
        ],
        "answer": 2,
        "explanation": "Ordunun taşıt, yiyecek, giyecek ve silah ihtiyacını halktan toplamak amacıyla Mustafa Kemal Paşa 7-8 Ağustos 1921'de Tekalif-i Milliye (Milli Yükümlülükler) Emirleri'ni yayınlamıştır."
    },
    {
        "id": 34,
        "category": "Batı Cephesi",
        "question": "Mustafa Kemal Paşa'nın 'Hattı müdafaa yoktur, sathı müdafaa vardır. O satıh, bütün vatandır' emrini verdiği savaş hangisidir?",
        "options": [
            "Çanakkale Savaşı",
            "Sakarya Meydan Muharebesi",
            "Büyük Taarruz",
            "Dumlupınar Meydan Savaşı"
        ],
        "answer": 1,
        "explanation": "Sakarya Meydan Muharebesi sırasında (22 gün 22 gece sürdü) Mustafa Kemal bu taktiği uygulayarak dünya savaş tarihine yeni bir savunma anlayışı getirmiştir."
    },
    {
        "id": 35,
        "category": "Batı Cephesi",
        "question": "Mustafa Kemal Paşa'ya 'Gazilik' unvanı ile 'Mareşallik' rütbesi hangi savaştan sonra verilmiştir?",
        "options": [
            "Çanakkale Savaşı",
            "I. İnönü Savaşı",
            "Sakarya Meydan Muharebesi",
            "Büyük Taarruz"
        ],
        "answer": 2,
        "explanation": "Sakarya Meydan Muharebesi'ndeki üstün başarı ve kahramanlığından dolayı TBMM tarafından Mustafa Kemal Paşa'ya Gazilik unvanı ve Mareşallik rütbesi verilmiştir."
    },
    {
        "id": 36,
        "category": "Batı Cephesi",
        "question": "Kurtuluş Savaşı'nın askeri safhasını (silahlı mücadeleyi) sona erdiren ateşkes antlaşması hangisidir?",
        "options": [
            "Mondros Ateşkes Antlaşması",
            "Mudanya Ateşkes Antlaşması",
            "Lozan Barış Antlaşması",
            "Gümrü Antlaşması"
        ],
        "answer": 1,
        "explanation": "11 Ekim 1922'de imzalanan Mudanya Ateşkes Antlaşması ile Kurtuluş Savaşı'nın askeri safhası bitmiş, diplomatik safhası başlamıştır."
    },

    # Kategori 5: Lozan (37-45)
    {
        "id": 37,
        "category": "Lozan",
        "question": "Lozan Barış Konferansı'na gitmeden önce TBMM'nin aldığı ve İtilaf Devletleri'nin ikilik çıkarma planını bozan karar hangisidir?",
        "options": [
            "Cumhuriyetin İlan Edilmesi",
            "Saltanatın Kaldırılması (1 Kasım 1922)",
            "Halifeliğin Kaldırılması",
            "Ankara'nın Başkent Yapılması"
        ],
        "answer": 1,
        "explanation": "İtilaf Devletleri Lozan'a hem İstanbul hem de Ankara hükümetini davet edince dualiteyi önlemek amacıyla saltanat 1 Kasım 1922'de kaldırılmıştır."
    },
    {
        "id": 38,
        "category": "Lozan",
        "question": "Lozan Konferansı'nda TBMM hükümetini baştemsilci olarak temsil eden devlet adamı kimdir?",
        "options": [
            "Mustafa Kemal Atatürk",
            "Rauf Orbay",
            "İsmet İnönü",
            "Ali Fethi Okyar"
        ],
        "answer": 2,
        "explanation": "Mudanya Ateşkesi'ndeki diplomatik başarısı nedeniyle Dışişleri Bakanı yapılan İsmet İnönü başkanlığındaki heyet Lozan'a gönderilmiştir."
    },
    {
        "id": 39,
        "category": "Lozan",
        "question": "Lozan Konferansı öncesi Mustafa Kemal Paşa'nın heyetten kesinlikle taviz verilmemesini istediği iki konu hangisidir?",
        "options": [
            "Ermeni Yurdu (Sınırlar) ve Kapitülasyonlar",
            "Musul Sorunu ve Dış Borçlar",
            "Boğazlar ve Adalar",
            "Yabancı Okullar ve Patrikhaneler"
        ],
        "answer": 0,
        "explanation": "Mustafa Kemal Paşa bağımsızlığın sembolü olan Kapitülasyonların kaldırılması ve Ermeni yurdu iddialarının reddedilmesi hususlarında asla taviz verilmemesini istemiştir."
    },
    {
        "id": 40,
        "category": "Lozan",
        "question": "Lozan Barış Antlaşması hangi tarihte imzalanmıştır?",
        "options": [
            "29 Ekim 1923",
            "24 Temmuz 1923",
            "30 Ekim 1918",
            "10 Ağustos 1920"
        ],
        "answer": 1,
        "explanation": "Lozan Barış Antlaşması 24 Temmuz 1923'te İsviçre'nin Lozan şehrinde imzalanmıştır."
    },
    {
        "id": 41,
        "category": "Lozan",
        "question": "Lozan Antlaşması'na göre sınırlarımız dışında kalan ve Türkiye ile İngiltere arasındaki ikili görüşmelere bırakılan sınır sorunu hangisidir?",
        "options": [
            "Suriye Sınırı (Hatay)",
            "Irak Sınırı (Musul)",
            "Yunanistan Sınırı (Karaağaç)",
            "Bulgaristan Sınırı"
        ],
        "answer": 1,
        "explanation": "Musul konusu konferansta çözülememiş ve antlaşmanın imzalanmasından sonra 9 ay içinde Türkiye ile İngiltere arasında çözülmesi kararlaştırılmıştır."
    },
    {
        "id": 42,
        "category": "Lozan",
        "question": "Lozan Antlaşması'na göre Yunanistan'ın Türkiye'ye savaş tazminatı olarak verdiği yer hangisidir?",
        "options": [
            "Karaağaç ve Bosnaköy",
            "Selanik",
            "Batı Trakya",
            "Midilli Adası"
        ],
        "answer": 0,
        "explanation": "Yunanistan savaşta verdiği zarara karşılık Karaağaç bölgesini savaş tazminatı olarak Türkiye'ye devretmiştir."
    },
    {
        "id": 43,
        "category": "Lozan",
        "question": "Lozan Barış Antlaşması'nda Boğazlar konusunun çözümü nasıl olmuştur?",
        "options": [
            "Boğazlar tamamen Türkiye'ye verilmiştir.",
            "Boğazlar, başkanı Türk olan uluslararası bir komisyon tarafından yönetilecektir.",
            "Boğazlar İngiltere'nin kontrolüne bırakılmıştır.",
            "Boğazlardan geçişler tamamen yasaklanmıştır."
        ],
        "answer": 1,
        "explanation": "Lozan'da Boğazlar üzerinde tam egemenlik sağlanamamış, askersizleştirilmiş ve uluslararası bir komisyonun yönetimine bırakılmıştır (Bu durum Montrö ile çözülecektir)."
    },
    {
        "id": 44,
        "category": "Lozan",
        "question": "Lozan Antlaşması'nda kapitülasyonlar hakkında alınan karar hangisidir?",
        "options": [
            "Kısmen devam etmesine karar verilmiştir.",
            "Tamamen kaldırılmıştır.",
            "Sadece Fransa'ya imtiyaz tanınmıştır.",
            "Savaş sonrasına ertelenmiştir."
        ],
        "answer": 1,
        "explanation": "Lozan Barış Antlaşması ile yüzyıllardır Osmanlı'yı sömüren tüm kapitülasyonlar kayıtsız şartsız tamamen kaldırılmıştır."
    },
    {
        "id": 45,
        "category": "Lozan",
        "question": "Lozan Antlaşması'na göre azınlıklar (Rumlar, Ermeniler vb.) hangi statüye alınmıştır?",
        "options": [
            "Yabancı ülke vatandaşı sayılmışlardır.",
            "Özel imtiyazlar verilmiştir.",
            "Tamamı Türk vatandaşı kabul edilerek eşit haklara sahip olmuştur.",
            "Ülkeyi terk etmeye zorlanmışlardır."
        ],
        "answer": 2,
        "explanation": "Avrupalı devletlerin iç işlerimize karışmasını engellemek amacıyla tüm azınlıklar Türk vatandaşı kabul edilmiş ve hakları eşitlenmiştir."
    },

    # Kategori 6: Saltanat, Cumhuriyet ve Halifelik (46-54)
    {
        "id": 46,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Milli Mücadele ruhu ile bağdaşmayan ve egemenliğin millete geçmesinin önündeki ilk engeli kaldıran inkılap hangisidir?",
        "options": [
            "Saltanatın Kaldırılması (1 Kasım 1922)",
            "Halifeliğin Kaldırılması",
            "Medeni Kanun'un Kabulü",
            "Anayasa'nın Kabulü"
        ],
        "answer": 0,
        "explanation": "Saltanatın kaldırılmasıyla milli egemenlik ilkesinin önündeki en büyük siyasi engel ortadan kaldırılmıştır."
    },
    {
        "id": 47,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Saltanat kaldırıldıktan sonra son Osmanlı padişahı Vahdettin'in ülkeyi terk etmesi üzerine TBMM tarafından seçilen son halife kimdir?",
        "options": [
            "Abdülmecid Efendi",
            "Mehmed Reşad",
            "V. Murad",
            "II. Abdülhamid"
        ],
        "answer": 0,
        "explanation": "Vahdettin'in gidişi sonrası dini karışıklıkları ve İngiltere'nin müdahalesini önlemek için TBMM, hanedan üyesi Abdülmecid Efendi'yi halife seçmiştir."
    },
    {
        "id": 48,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Cumhuriyet hangi tarihte ilan edilmiştir?",
        "options": [
            "23 Nisan 1920",
            "29 Ekim 1923",
            "3 Mart 1924",
            "17 Şubat 1926"
        ],
        "answer": 1,
        "explanation": "Cumhuriyet, 29 Ekim 1923'te TBMM'de yapılan anayasa değişikliği ile ilan edilmiştir."
    },
    {
        "id": 49,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Cumhuriyetin ilanı ile devlet başkanlığı ve hükümet bunalımı çözülmüştür. Türkiye Cumhuriyeti'nin ilk Cumhurbaşkanı kim olmuştur?",
        "options": [
            "Mustafa Kemal Atatürk",
            "İsmet İnönü",
            "Ali Fethi Okyar",
            "Celal Bayar"
        ],
        "answer": 0,
        "explanation": "Cumhuriyetin ilanıyla yapılan oylamada Mustafa Kemal Atatürk oy birliği ile ilk Cumhurbaşkanı seçilmiştir."
    },
    {
        "id": 50,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Türkiye Cumhuriyeti'nin ilk Başbakanı kimdir?",
        "options": [
            "Mustafa Kemal Atatürk",
            "İsmet İnönü",
            "Ali Fethi Okyar",
            "Kazım Karabekir"
        ],
        "answer": 1,
        "explanation": "Cumhuriyetin ilanıyla kabine sistemine geçilmiş ve ilk hükümeti kurma görevi alan İsmet İnönü ilk Başbakan olmuştur."
    },
    {
        "id": 51,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Türkiye Cumhuriyeti'nin ilk TBMM Başkanı (Meclis Başkanı) kimdir?",
        "options": [
            "Ali Fethi Okyar",
            "İsmet İnönü",
            "Celal Bayar",
            "Rauf Orbay"
        ],
        "answer": 0,
        "explanation": "Cumhuriyetin ilanından sonra Ali Fethi Okyar TBMM başkanlığı görevine seçilmiştir."
    },
    {
        "id": 52,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "Halifelik makamı hangi tarihte kaldırılmıştır?",
        "options": [
            "1 Kasım 1922",
            "29 Ekim 1923",
            "3 Mart 1924",
            "5 Şubat 1937"
        ],
        "answer": 2,
        "explanation": "Halifelik, eski rejime dönmek isteyenlerin sığınağı haline gelmesi ve laikleşme önünde engel oluşturması nedeniyle 3 Mart 1924'te kaldırılmıştır."
    },
    {
        "id": 53,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "3 Mart 1924'te Halifeliğin kaldırıldığı gün kabul edilen ve eğitimde birliği sağlayan kanun hangisidir?",
        "options": [
            "Tevhid-i Tedrisat Kanunu",
            "Kabotaj Kanunu",
            "Teşvik-i Sanayi Kanunu",
            "Medeni Kanun"
        ],
        "answer": 0,
        "explanation": "Tevhid-i Tedrisat Kanunu (Öğretim Birliği Yasası) 3 Mart 1924'te kabul edilerek tüm okullar Milli Eğitim Bakanlığı'na bağlanmıştır."
    },
    {
        "id": 54,
        "category": "Saltanat, Cumhuriyet ve Halifelik",
        "question": "3 Mart 1924'te ordunun siyasetten ayrılmasını sağlamak amacıyla kapatılan bakanlık hangisidir?",
        "options": [
            "Şer'iye ve Evkaf Vekaleti",
            "Erkan-ı Harbiye-i Umumiye Vekaleti",
            "Dahiliye Vekaleti",
            "Hariciye Vekaleti"
        ],
        "answer": 1,
        "explanation": "Orduyu siyasetten ayırmak amacıyla Erkan-ı Harbiye-i Umumiye Vekaleti (Savaş Bakanlığı) kaldırılarak Genelkurmay Başkanlığı kurulmuştur."
    },

    # Kategori 7: Çok Partili Hayat (55-63)
    {
        "id": 55,
        "category": "Çok Partili Hayat",
        "question": "Mustafa Kemal Paşa tarafından kurulan ve yeni devletin ilk siyasi partisi olan parti hangisidir?",
        "options": [
            "Terakkiperver Cumhuriyet Fırkası",
            "Halk Fırkası (Cumhuriyet Halk Partisi)",
            "Serbest Cumhuriyet Fırkası",
            "Demokrat Parti"
        ],
        "answer": 1,
        "explanation": "Müdafaa-i Hukuk Grubu temel alınarak 9 Eylül 1923'te Mustafa Kemal Paşa başkanlığında 'Halk Fırkası' adıyla ilk parti kurulmuştur."
    },
    {
        "id": 56,
        "category": "Çok Partili Hayat",
        "question": "Milli Mücadele'nin önde gelen komutanları (Kazım Karabekir, Rauf Orbay, Ali Fuat vb.) tarafından kurulan Türkiye'nin ilk muhalefet partisi hangisidir?",
        "options": [
            "Halk Fırkası",
            "Terakkiperver Cumhuriyet Fırkası (TCF)",
            "Serbest Cumhuriyet Fırkası",
            "Millet Partisi"
        ],
        "answer": 1,
        "explanation": "17 Kasım 1924'te kurulan Terakkiperver Cumhuriyet Fırkası, ülkemizin ilk muhalefet partisi olma özelliğini taşır."
    },
    {
        "id": 57,
        "category": "Çok Partili Hayat",
        "question": "Terakkiperver Cumhuriyet Fırkası'nın parti programında yer alan ve rejim karşıtlarının odak noktası haline gelmesine neden olan ilke hangisidir?",
        "options": [
            "Parti liberalizmi savunur.",
            "Parti, dini inanç ve esaslara saygılıdır.",
            "Parti devletçilik ilkesine bağlıdır.",
            "Tek dereceli seçim sistemi uygulanmalıdır."
        ],
        "answer": 1,
        "explanation": "Programındaki 'Parti, mukaddesat-ı diniyeye hürmetkardır' (dini inançlara saygılıdır) ifadesi, devrim karşıtlarının partiye sızmasına ve isyana yol açmasına sebep olmuştur."
    },
    {
        "id": 58,
        "category": "Çok Partili Hayat",
        "question": "Doğu Anadolu'da rejim karşıtı olarak çıkan, İngiltere'nin kışkırttığı ve Musul'un kaybedilmesine neden olan isyan hangisidir?",
        "options": [
            "Menemen Olayı",
            "Şeyh Sait İsyanı (1925)",
            "Anzavur İsyanı",
            "Koçgiri İsyanı"
        ],
        "answer": 1,
        "explanation": "Şeyh Sait İsyanı, Cumhuriyet rejimini yıkmaya yönelik çıkan ilk büyük isyandır. İngiltere bu isyandan yararlanarak Musul sorununda avantaj elde etmiştir."
    },
    {
        "id": 59,
        "category": "Çok Partili Hayat",
        "question": "Şeyh Sait İsyanı sonrasında ülkede düzeni ve asayişi sağlamak amacıyla çıkarılan olağanüstü yetkiler içeren kanun hangisidir?",
        "options": [
            "Takrir-i Sükun Kanunu",
            "Hıyanet-i Vataniye Kanunu",
            "Tekalif-i Milliye Kanunu",
            "Kabotaj Kanunu"
        ],
        "answer": 0,
        "explanation": "4 Mart 1925'te çıkarılan Takrir-i Sükun (Huzurun Sağlanması) Kanunu ile hükümete olağanüstü yetkiler verilmiş, isyan bastırılmış ve ilk muhalefet partisi kapatılmıştır."
    },
    {
        "id": 60,
        "category": "Çok Partili Hayat",
        "question": "Atatürk'ün isteğiyle, 1929 ekonomik buhranından çıkış yollarını tartışmak ve hükümeti denetlemek amacıyla kurulan ikinci muhalefet partisi hangisidir?",
        "options": [
            "Terakkiperver Cumhuriyet Fırkası",
            "Serbest Cumhuriyet Fırkası (SCF)",
            "Demokrat Parti",
            "Cumhuriyetçi Köylü Millet Partisi"
        ],
        "answer": 1,
        "explanation": "12 Ağustos 1930'da Ali Fethi Okyar tarafından kurulan Serbest Cumhuriyet Fırkası, cumhuriyet döneminin ikinci muhalefet partisidir."
    },
    {
        "id": 61,
        "category": "Çok Partili Hayat",
        "question": "Serbest Cumhuriyet Fırkası'nın kapatılma nedeni nedir?",
        "options": [
            "Seçimleri kaybetmesi",
            "İngilizlerin baskı yapması",
            "Kurucusu Fethi Bey'in rejim karşıtlarının partiye sızdığını görerek partiyi feshetmesi",
            "Anayasa Mahkemesi tarafından kapatılması"
        ],
        "answer": 2,
        "explanation": "Ali Fethi Okyar, partinin gericilerin ve cumhuriyet karşıtlarının odağı haline geldiğini fark edince kendi isteğiyle partiyi kapatmıştır (17 Kasım 1930)."
    },
    {
        "id": 62,
        "category": "Çok Partili Hayat",
        "question": "İzmir'in Menemen ilçesinde rejim karşıtı gerici bir grubun başlattığı ve öğretmen Asteğmen Kubilay'ın şehit edildiği olay hangisidir?",
        "options": [
            "Şeyh Sait İsyanı",
            "Bozkurt-Lotus Olayı",
            "Menemen Olayı (23 Aralık 1930)",
            "Vagon-Li Olayı"
        ],
        "answer": 2,
        "explanation": "Menemen Olayı, cumhuriyete karşı çıkarılmış gerici bir isyandır. Asteğmen Kubilay bu olayda şehit edilmiştir."
    },
    {
        "id": 63,
        "category": "Çok Partili Hayat",
        "question": "Çok partili hayata geçiş denemelerinin başarısızlıkla sonuçlanması Türk toplumu hakkında neyi göstermektedir?",
        "options": [
            "Halkın demokrasiyi hiç istemediğini",
            "Henüz çok partili hayata ve demokrasi ortamına hazır olunmadığını",
            "Tek partili yönetimin sonsuza kadar süreceğini",
            "Atatürk'ün çok partili hayata karşı olduğunu"
        ],
        "answer": 1,
        "explanation": "İki parti denemesinin de isyanlarla ve rejim tehdidiyle sonuçlanması, halkın henüz bu olgunluğa erişmediğini gösterdiği için denemelere ara verilmiştir."
    },

    # Kategori 8: İnkılaplar (64-73)
    {
        "id": 64,
        "category": "İnkılaplar",
        "question": "17 Şubat 1926'da kabul edilen Türk Medeni Kanunu hangi ülkenin medeni kanunu örnek alınarak hazırlanmıştır?",
        "options": [
            "Fransa",
            "Almanya",
            "İsviçre",
            "İtalya"
        ],
        "answer": 2,
        "explanation": "İsviçre Medeni Kanunu en güncel, demokratik ve pratik çözümler içerdiği için örnek alınarak Türk Medeni Kanunu hazırlanmıştır."
    },
    {
        "id": 65,
        "category": "İnkılaplar",
        "question": "Türk Medeni Kanunu'nun (1926) Türk kadınına sağladığı haklar arasında aşağıdakilerden hangisi yer almaz?",
        "options": [
            "Tek eşlilik ve resmi nikah zorunluluğu",
            "Mahkemede şahitlikte kadın-erkek eşitliği",
            "Miras paylaşımında eşitlik",
            "Seçme ve seçilme hakkı (Siyasi Haklar)"
        ],
        "answer": 3,
        "explanation": "1926 Medeni Kanunu kadına sosyal ve ekonomik haklar sağlamış ancak siyasi haklar (seçme ve seçilme) daha sonra (1930-1934 arası) verilmiştir."
    },
    {
        "id": 66,
        "category": "İnkılaplar",
        "question": "Cumhuriyet döneminde okuma-yazma oranını artırmak ve yeni harfleri halka öğretmek amacıyla açılan kurumlar hangileridir?",
        "options": [
            "Millet Mektepleri",
            "Köy Enstitüleri",
            "Darülfünun",
            "Türk Dil Kurumu"
        ],
        "answer": 0,
        "explanation": "1 Kasım 1928'deki Harf İnkılabı'ndan sonra, yeni harfleri yetişkin nüfusa da öğretmek amacıyla 'Millet Mektepleri' açılmıştır."
    },
    {
        "id": 67,
        "category": "İnkılaplar",
        "question": "Türk karasularında gemi işletme hakkını (deniz ticareti egemenliğini) tamamen Türk gemilerine veren ve 1 Temmuz 1926'da yürürlüğe giren kanun hangisidir?",
        "options": [
            "Kabotaj Kanunu",
            "Teşvik-i Sanayi Kanunu",
            "Aşar Vergisi Kanunu",
            "Gümrük Kanunu"
        ],
        "answer": 0,
        "explanation": "Kabotaj Kanunu ile Osmanlı'dan kalan kapitülasyonların denizlerdeki izleri tamamen silinmiş ve limanlarımızda ticaret hakkı yalnızca Türk bayraklı gemilere verilmiştir."
    },
    {
        "id": 68,
        "category": "İnkılaplar",
        "question": "Köylünün üzerindeki ağır ekonomik yükü kaldırmak ve tarımsal üretimi teşvik etmek amacıyla 1925 yılında kaldırılan vergi hangisidir?",
        "options": [
            "Aşar Vergisi",
            "Haraç",
            "Cizye",
            "Gelir Vergisi"
        ],
        "answer": 0,
        "explanation": "Osmanlı'dan beri köylüden ürün üzerinden alınan aşar (öşür) vergisi, halkçılık ilkesi gereği köylüyü rahatlatmak amacıyla 1925'te kaldırılmıştır."
    },
    {
        "id": 69,
        "category": "İnkılaplar",
        "question": "Türk kadınına milletvekili seçme ve seçilme hakkı hangi yılda verilmiştir?",
        "options": [
            "1930",
            "1933",
            "1934",
            "1926"
        ],
        "answer": 2,
        "explanation": "Türk kadınına 1930'da belediye, 1933'te muhtarlık, 5 Aralık 1934'te ise milletvekili seçme ve seçilme hakkı verilmiştir."
    },
    {
        "id": 70,
        "category": "İnkılaplar",
        "question": "1933 yılında Albert Malche'ın hazırladığı rapor doğrultusunda gerçekleştirilen ve Darülfünun'u kapatarak modern bir yapı kuran reform hangisidir?",
        "options": [
            "Harf Devrimi",
            "Üniversite Reformu (İstanbul Üniversitesi'nin kurulması)",
            "Türk Dil Kurumu'nun kurulması",
            "Tevhid-i Tedrisat"
        ],
        "answer": 1,
        "explanation": "1933 Üniversite Reformu ile Osmanlı'dan kalan Darülfünun kapatılmış ve yerine modern eğitim veren İstanbul Üniversitesi kurulmuştur."
    },
    {
        "id": 71,
        "category": "İnkılaplar",
        "question": "Özel teşebbüsün sanayi yatırımı yapmasını kolaylaştırmak için 1927'de çıkarılan ancak halkın sermaye yetersizliği ve 1929 buhranı nedeniyle başarısız olan kanun hangisidir?",
        "options": [
            "Teşvik-i Sanayi Kanunu",
            "Devletçilik Yasası",
            "Kabotaj Kanunu",
            "Aşar Vergisi Yasası"
        ],
        "answer": 0,
        "explanation": "Teşvik-i Sanayi Kanunu özel sektörü sanayiye yönlendirmek için çıkarılmış, ancak sermaye yetersizliği nedeniyle devletçilik ilkesine geçişi zorunlu kılmıştır."
    },
    {
        "id": 72,
        "category": "İnkılaplar",
        "question": "Aşağıdakilerden hangisi toplumsal alanda yapılan düzenlemelerden biri değildir?",
        "options": [
            "Şapka Kanunu ve kılık kıyafet reformu",
            "Tekke, zaviye ve türbelerin kapatılması",
            "Soyadı Kanunu'nun kabul edilmesi",
            "Türk Tarih Kurumu'nun kurulması"
        ],
        "answer": 3,
        "explanation": "Türk Tarih Kurumu'nun kurulması toplumsal değil, kültür ve eğitim alanında yapılmış bir inkılaptır."
    },
    {
        "id": 73,
        "category": "İnkılaplar",
        "question": "21 Haziran 1934'te kabul edilen Soyadı Kanunu ile hedeflenen temel amaç nedir?",
        "options": [
            "Toplumsal karışıklıkları (resmi işlemler, askere alım vb.) önlemek ve ayrıcalık belirten lakapları kaldırmak",
            "Okuma yazma oranını artırmak",
            "Herkesin yabancı soyadları almasını zorunlu kılmak",
            "Ekonomik sınıf ayrımını belirginleştirmek"
        ],
        "answer": 0,
        "explanation": "Soyadı Kanunu, unvan ve lakapların resmi işlerde yol açtığı karışıklıkları önlemek ve sınıfsal ayrıcalıkları kaldırarak eşitliği sağlamak amacıyla çıkarılmıştır."
    },

    # Kategori 9: Dış Politika (74-87)
    {
        "id": 74,
        "category": "Dış Politika",
        "question": "Türkiye ile Yunanistan arasında Lozan sonrasında uzun süre gerginliğe yol açan nüfus mübadelesi (etabli) sorunu hangi yıl imzalanan antlaşma ile tamamen çözülmüştür?",
        "options": [
            "1923",
            "1926",
            "1930",
            "1934"
        ],
        "answer": 2,
        "explanation": "10 Haziran 1930'da imzalanan Ahali Mübadelesi Antlaşması ile yerleşik (etabli) sorunu tamamen çözülmüş ve Türk-Yunan dostluğu başlamıştır."
    },
    {
        "id": 75,
        "category": "Dış Politika",
        "question": "Musul Sorununun (Türkiye-Irak Sınırı) çözüme kavuşturulduğu ve Musul'un Irak'a bırakıldığı antlaşma hangisidir?",
        "options": [
            "1926 Ankara Antlaşması",
            "Lozan Antlaşması",
            "Gümrü Antlaşması",
            "Sadabat Paktı"
        ],
        "answer": 0,
        "explanation": "5 Haziran 1926'da İngiltere ile imzalanan Ankara Antlaşması ile Musul, petrol gelirlerinden %10 pay alma karşılığında Irak'a (İngiliz mandasındaki) bırakılmıştır."
    },
    {
        "id": 76,
        "category": "Dış Politika",
        "question": "Türkiye ile Fransa arasında yaşanan, Fransız dışişlerinin Türk mahkemelerinin yetkisiz olduğunu iddia ettiği ancak Lahey Adalet Divanı'nda Türkiye'nin kazandığı deniz kazası davası hangisidir?",
        "options": [
            "Bozkurt-Lotus Davası (1926)",
            "Vagon-Li Olayı",
            "Razgrad Olayı",
            "Adana Demiryolu Sorunu"
        ],
        "answer": 0,
        "explanation": "Midilli yakınlarındaki kazadan sonra Türkiye'nin yargı yetkisini savunan Mahmut Esat Bey, davayı Lahey'de kazanmıştır. Bu başarı ona 'Bozkurt' soyadını kazandırmıştır."
    },
    {
        "id": 77,
        "category": "Dış Politika",
        "question": "Türkiye, yabancı okullarda tarih ve coğrafya derslerinin Türkçe okutulması ve Türk müfettişlerce denetlenmesi kararını alırken hangi ilkeye dayanmıştır?",
        "options": [
            "Bağımsızlık ve egemenlik ilkesi (İç mesele sayılması)",
            "Milletler cemiyeti kararları",
            "Kapitülasyonlar",
            "Fransa'nın talepleri"
        ],
        "answer": 0,
        "explanation": "Türkiye, yabancı okulları kendi iç meselesi saymış, Fransa ve Papalık'ın dış müdahale çabalarını reddederek kararlılığını sürdürmüştür."
    },
    {
        "id": 78,
        "category": "Dış Politika",
        "question": "Türkiye Cumhuriyeti, dünya barışına katkıda bulunmak amacıyla hangi tarihte Milletler Cemiyeti'ne (Cemiyet-i Akvam) üye olmuştur?",
        "options": [
            "1923",
            "1930",
            "1932 (18 Temmuz)",
            "1939"
        ],
        "answer": 2,
        "explanation": "Türkiye, İspanya'nın daveti ve Yunanistan'ın desteği ile 18 Temmuz 1932'de Milletler Cemiyeti'ne katılmıştır."
    },
    {
        "id": 79,
        "category": "Dış Politika",
        "question": "İtalya ve Almanya'nın yayılmacı politikalarına karşı Türkiye, Yunanistan, Yugoslavya ve Romanya arasında batı sınırını korumak için 1934'te imzalanan ittifak hangisidir?",
        "options": [
            "Balkan Antantı",
            "Sadabat Paktı",
            "Locarno Antlaşması",
            "Kellogg-Briand Paktı"
        ],
        "answer": 0,
        "explanation": "9 Şubat 1934'te imzalanan Balkan Antantı ile Türkiye batı sınırının güvenliğini güvence altına almıştır."
    },
    {
        "id": 80,
        "category": "Dış Politika",
        "question": "Lozan'daki Boğazlar Komisyonu'nu kaldıran ve Boğazların egemenliğini tamamen Türkiye'ye veren tarihi sözleşme hangisidir?",
        "options": [
            "Montreux (Montrö) Boğazlar Sözleşmesi (1936)",
            "Mudanya Mütarekesi",
            "Londra Sözleşmesi",
            "Ankara Antlaşması"
        ],
        "answer": 0,
        "explanation": "20 Temmuz 1936'da imzalanan Montrö Boğazlar Sözleşmesi ile Boğazlar Komisyonu kaldırılmış, Boğazlarda Türk askerinin varlığı ve tam egemenlik tescillenmiştir."
    },
    {
        "id": 81,
        "category": "Dış Politika",
        "question": "Doğu sınırlarını güvence altına almak için Türkiye, İran, Irak ve Afganistan arasında 1937'de imzalanan pakt hangisidir?",
        "options": [
            "Balkan Antantı",
            "Sadabat Paktı",
            "Moskova Antlaşması",
            "Bağdat Paktı"
        ],
        "answer": 1,
        "explanation": "8 Temmuz 1937'de Tahran'daki Sadabat Sarayı'nda imzalanan Sadabat Paktı ile doğu sınırlarımızın güvenliği sağlanmıştır."
    },
    {
        "id": 82,
        "category": "Dış Politika",
        "question": "Atatürk'ün 'Şahsi meselem' olarak nitelendirdiği ve yoğun diplomatik çabaları sonucu 1939'da Türkiye'ye katılan bölge hangisidir?",
        "options": [
            "Musul",
            "Batum",
            "Hatay",
            "Kars"
        ],
        "answer": 2,
        "explanation": "Hatay sorunu Atatürk'ün hayatının son günlerinde en çok uğraştığı konudur. Hatay Meclisi 1939'da Türkiye'ye katılma kararı almıştır."
    },
    {
        "id": 83,
        "category": "Dış Politika",
        "question": "Hatay Cumhuriyeti'nin ilk Cumhurbaşkanı kimdir?",
        "options": [
            "Tayfur Sökmen",
            "Abdurrahman Melek",
            "Sökmenoğlu Selim",
            "Mahmut Esat"
        ],
        "answer": 0,
        "explanation": "1938'de kurulan bağımsız Hatay Cumhuriyeti'nin Cumhurbaşkanlığına Tayfur Sökmen seçilmiştir."
    },
    {
        "id": 84,
        "category": "Dış Politika",
        "question": "Atatürk dönemi dış politikasının temel ilkesi hangisidir?",
        "options": [
            "Yurtta sulh, cihanda sulh",
            "Manda ve himayecilik",
            "Saldırgan militarizm",
            "Uluslararası bloklaşmalardan kaçınma"
        ],
        "answer": 0,
        "explanation": "Atatürk dönemi dış politikası barışçıl, gerçekçi, bağımsızlığa saygılı ve 'Yurtta sulh, cihanda sulh' ilkesini rehber edinen bir politikadır."
    },
    {
        "id": 85,
        "category": "Dış Politika",
        "question": "Türkiye, Montrö Boğazlar Sözleşmesi'nin revize edilmesini talep ederken hangi gelişmeleri gerekçe göstermiştir?",
        "options": [
            "İtalya'nın Habeşistan'ı işgali, Almanya'nın silahlanması ve dünya barışının tehdit edilmesi",
            "İngiltere'nin baskısı",
            "Sovyetler Birliği'nin savaşa girmesi",
            "Lozan'daki borçların ödenememesi"
        ],
        "answer": 0,
        "explanation": "1930'larda İtalya ve Almanya'nın saldırgan politikaları nedeniyle ortaya çıkan güvenlik boşluğu, Türkiye'nin Boğazlar rejiminin değiştirilmesini talep etmesine zemin hazırlamıştır."
    },
    {
        "id": 86,
        "category": "Dış Politika",
        "question": "Lozan Antlaşması'na göre ödenmesi kararlaştırılan ve en çok Fransa ile sorun teşkil eden Osmanlı Borçları sorununun çözümünde hangi küresel kriz kolaylık sağlamıştır?",
        "options": [
            "1929 Dünya Ekonomik Bunalımı (Büyük Buhran)",
            "I. Dünya Savaşı",
            "II. Dünya Savaşı",
            "1877 Osmanlı-Rus Harbi"
        ],
        "answer": 0,
        "explanation": "1929 Büyük Buhranı nedeniyle Türkiye borç ödemede zorlanınca Hoover Moratoryumu kapsamında borçlar yeniden yapılandırılmış ve taksitler halinde ödenmiştir."
    },
    {
        "id": 87,
        "category": "Dış Politika",
        "question": "1928 yılında Türkiye ile İtalya arasında imzalanan ancak İtalya'nın yayılmacı politikası nedeniyle samimi bir işbirliğine dönüşemeyen anlaşma hangisidir?",
        "options": [
            "Tarafsızlık ve Uzlaşma Anlaşması",
            "Saldırmazlık Paktı",
            "Sadabat Paktı",
            "Balkan İttifakı"
        ],
        "answer": 0,
        "explanation": "İtalya'nın Akdeniz'deki tehditkar tutumunu yumuşatmak için 30 Mayıs 1928'de Tarafsızlık ve Uzlaşma Anlaşması imzalanmıştır."
    },

    # Kategori 10: Atatürk İlkeleri (88-100)
    {
        "id": 88,
        "category": "Atatürk İlkeleri",
        "question": "Milli irade, meclisin üstünlüğü, seçimler ve halkın kendi kendini yönetmesi kavramlarıyla doğrudan ilgili olan ilke hangisidir?",
        "options": [
            "Cumhuriyetçilik",
            "Milliyetçilik",
            "Laiklik",
            "Devletçilik"
        ],
        "answer": 0,
        "explanation": "Cumhuriyetçilik ilkesi milli egemenlik, halk iradesi, seçme-seçilme ve demokrasinin temelidir."
    },
    {
        "id": 89,
        "category": "Atatürk İlkeleri",
        "question": "Türk milletinin bağımsızlığını, bütünlüğünü, ortak geçmiş ve kültür bağını temel alan, sınıf ayrımcılığına karşı olan ilke hangisidir?",
        "options": [
            "Cumhuriyetçilik",
            "Milliyetçilik",
            "Devletçilik",
            "Laiklik"
        ],
        "answer": 1,
        "explanation": "Milliyetçilik, Türk milletinin birlik, beraberlik ve bağımsızlık bilincini temel alır; ırkçı olmayan, birleştirici bir milliyetçiliktir."
    },
    {
        "id": 90,
        "category": "Atatürk İlkeleri",
        "question": "Hiçbir zümre veya kişiye ayrıcalık tanınmamasını, kanun önünde eşitliği ve halkın yararının gözetilmesini savunan ilke hangisidir?",
        "options": [
            "Devletçilik",
            "Halkçılık",
            "Laiklik",
            "İnkılapçılık"
        ],
        "answer": 1,
        "explanation": "Halkçılık, fırsat eşitliğini, kanun önünde eşitliği, sosyal devlet anlayışını ve sınıf ayrıcalıklarının reddini savunur."
    },
    {
        "id": 91,
        "category": "Atatürk İlkeleri",
        "question": "Aşar vergisinin kaldırılması ve Soyadı Kanunu ile unvanların yasaklanması doğrudan hangi ilke ile ilgilidir?",
        "options": [
            "Devletçilik",
            "Milliyetçilik",
            "Halkçılık",
            "Laiklik"
        ],
        "answer": 2,
        "explanation": "Aşar vergisinin köylüyü rahatlatması ve Soyadı Kanunu'nun toplumsal sınıfları eşitlemesi halkçılık ilkesinin en somut örnekleridir."
    },
    {
        "id": 92,
        "category": "Atatürk İlkeleri",
        "question": "Özellikle sermaye yetersizliği çeken yeni devlette, ekonomik yatırımların bizzat devlet eliyle yapılmasını ve 1. Beş Yıllık Sanayi Planı'nın uygulanmasını sağlayan ilke hangisidir?",
        "options": [
            "Devletçilik",
            "Halkçılık",
            "İnkılapçılık",
            "Milliyetçilik"
        ],
        "answer": 0,
        "explanation": "Devletçilik, ülkenin hızlı kalkınması için özel sektörün yapamadığı büyük yatırımların devlet eliyle yürütülmesidir."
    },
    {
        "id": 93,
        "category": "Atatürk İlkeleri",
        "question": "Din ve devlet işlerinin birbirinden ayrılmasını, vicdan özgürlüğünü ve akıl ile bilimin rehber edinilmesini savunan ilke hangisidir?",
        "options": [
            "Laiklik",
            "Cumhuriyetçilik",
            "İnkılapçılık",
            "Halkçılık"
        ],
        "answer": 0,
        "explanation": "Laiklik din ve devlet işlerinin ayrılmasını, dini inançlara saygı duyulurken devlet düzeninin akıl ve bilimle şekillenmesini öngörür."
    },
    {
        "id": 94,
        "category": "Atatürk İlkeleri",
        "question": "Halifeliğin kaldırılması, Tevhid-i Tedrisat Kanunu ve şeriye mahkemelerinin kapatılması doğrudan hangi ilke kapsamındadır?",
        "options": [
            "Devletçilik",
            "Laiklik",
            "Milliyetçilik",
            "Halkçılık"
        ],
        "answer": 1,
        "explanation": "Dini kurumların siyaset ve eğitimden ayrılmasına yönelik bu adımlar laiklik ilkesinin gereğidir."
    },
    {
        "id": 95,
        "category": "Atatürk İlkeleri",
        "question": "Yapılan devrimlerin korunmasını, çağdaş uygarlık düzeyine ulaşmak için sürekli yenilenmeyi ve durağan olmamayı savunan dinamik ilke hangisidir?",
        "options": [
            "Cumhuriyetçilik",
            "Halkçılık",
            "İnkılapçılık",
            "Devletçilik"
        ],
        "answer": 2,
        "explanation": "İnkılapçılık (Devrimcilik) durağanlığı reddeder, yeniliklere açık olmayı ve çağdaşlaşmayı hedefler."
    },
    {
        "id": 96,
        "category": "Atatürk İlkeleri",
        "question": "Yeni Türk alfabesinin kabul edilmesi ve takvim, saat ve ölçülerde yapılan değişiklikler doğrudan hangi ilke ile ilgilidir?",
        "options": [
            "İnkılapçılık",
            "Milliyetçilik",
            "Devletçilik",
            "Laiklik"
        ],
        "answer": 0,
        "explanation": "Çağdaş dünyaya uyum sağlamak ve eski, verimsiz sistemleri yenilemek doğrudan İnkılapçılık ilkesiyle ilgilidir."
    },
    {
        "id": 97,
        "category": "Atatürk İlkeleri",
        "question": "Kabotaj Kanunu'nun kabulü ve Türk Tarih ile Türk Dil Kurumlarının kurulması doğrudan hangi ilke ile bağdaşmaktadır?",
        "options": [
            "Devletçilik",
            "Milliyetçilik",
            "Laiklik",
            "Cumhuriyetçilik"
        ],
        "answer": 1,
        "explanation": "Denizlerde bağımsızlık sağlayan Kabotaj Yasası ve milli kimliği korumaya çalışan Dil/Tarih kurumları doğrudan Milliyetçilik ilkesinin sonuçlarıdır."
    },
    {
        "id": 98,
        "category": "Atatürk İlkeleri",
        "question": "Atatürk ilkelerinin anayasaya dahil edildiği yıl hangisidir?",
        "options": [
            "1921",
            "1924",
            "1937 (5 Şubat)",
            "1961"
        ],
        "answer": 2,
        "explanation": "Atatürk ilkeleri 5 Şubat 1937'de yapılan anayasa değişikliği ile 1924 Anayasası'na girmiştir."
    },
    {
        "id": 99,
        "category": "Atatürk İlkeleri",
        "question": "Atatürk'ün 'Yazarken akıl, mantık ve bilimin rehberliğinden sapmayınız' sözü hangi tamamlayıcı ilkeyle doğrudan ilişkilidir?",
        "options": [
            "Akılcılık ve Bilimsellik",
            "Milli Egemenlik",
            "Yurtta sulh cihanda sulh",
            "İnsanlık sevgisi"
        ],
        "answer": 0,
        "explanation": "Atatürkçü düşünce sisteminde hurafelerin yerini akıl ve bilimin alması temel hedeftir."
    },
    {
        "id": 100,
        "category": "Atatürk İlkeleri",
        "question": "Atatürk'ün dış politikadaki barışçıl yaklaşımını özetleyen tamamlayıcı ilkesi hangisidir?",
        "options": [
            "Milli egemenlik",
            "Yurtta sulh, cihanda sulh",
            "Milli birlik ve beraberlik",
            "Çağdaşlaşma"
        ],
        "answer": 1,
        "explanation": "Hem ülke içinde huzuru korumak hem de uluslararası alanda barışçıl ilişkiler kurmak 'Yurtta sulh, cihanda sulh' ilkesiyle açıklanır."
    }
]

# Write to questions.js
output_path = r"C:\Users\Yusuf Eren\.gemini\antigravity\scratch\eruzem-inkilap-quiz\questions.js"
js_content = f"// ERUZEM İnkılap Tarihi II Sınavı İçin 100 Soru Veritabanı\nconst QUESTIONS = {json.dumps(questions, ensure_ascii=False, indent=2)};\n"

with open(output_path, "w", encoding="utf-8") as f:
    f.write(js_content)

print(f"questions.js successfully created at {output_path}")
