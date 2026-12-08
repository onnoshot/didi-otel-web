"""DİDİ Otel — Yılbaşı 2027 blog kümesi (10 yazı). generate-blog.py tarafından POSTS'a eklenir.
Kampanya ve menü bilgileri yayımlanan görsellerden alınmıştır (outputs/didi-yilbasi-2027, outputs/mare-yilbasi-2027).
Rakip otel bilgileri 8 Aralık 2026'da aşağıdaki kaynaklardan okunmuştur; uydurma veri yoktur.
"""
import html

D = "2026-12-08"
WA = ("https://wa.me/905331350888?text=Merhaba%2C%20y%C4%B1lba%C5%9F%C4%B1%20(31%20Aral%C4%B1k%202026)"
      "%20i%C3%A7in%20m%C3%BCsaitlik%20ve%20ko%C5%9Fullar%C4%B1%20sormak%20istiyorum.")
MARE_TEL = '<a href="tel:+905323540888">0532 354 08 88</a>'
MARE = '<a href="https://maregastro.com" target="_blank" rel="noopener">Mare Gastro</a>'

S_NG = ("NG Sapanca — Grup Karnaval ile Yılbaşı Paketi (resmi site)", "https://www.nghotels.com.tr/tr/otellerimiz/ng-sapanca/firsatlar-ve-paketler/yilbasi-paketi/")
S_AA = ("NG Hotels üç otelinde yılbaşını konserlerle kutlayacak (Canlı Gaste / AA, 1 Aralık 2026)", "https://www.canligaste.com/ng-hotels-uc-otelinde-2027-yi-konserlerle-karsilayacak/961142/")
S_HAB = ("Sakarya 2027 yılbaşı sanatçıları ve otel fiyatları (Haberlisin)", "https://www.haberlisin.com/sakaryada-dudak-ucuklatan-yilbasi-tarifesi-sahne-alacak-sarkicilar-belli-oldu")
S_YP = ("Sapanca Yılbaşı Mekanları 2027 (yilbasiprogramlari.com)", "https://www.yilbasiprogramlari.com/sapanca/mekanlar/")
S_TEL = ("Sapanca Teleferik — fiyat tarifesi ve çalışma saatleri (resmi site)", "https://sapancateleferik.com.tr/fiyat-tarifesi")
S_ETS = ("Kartepe Kayak Merkezi tatil rehberi (Etstur LetsGo)", "https://www.etstur.com/letsgo/kartepe-kayak-merkezi-tatil-rehberi/")
S_MGM = ("Adapazarı iklim verileri 1991–2020, MGM kaynaklı (Wikipedia)", "https://en.wikipedia.org/wiki/Adapazar%C4%B1")
S_SUN = ("Gün doğumu ve batımı: NOAA güneş konumu hesabı (Sapanca koordinatları)", "https://gml.noaa.gov/grad/solcalc/")
S_MARE = ("Mare Gastro — resmi site", "https://maregastro.com")


def posters(items, cap=""):
    """Dikey (4:5) kampanya/menü görselleri için ızgara. items: [(dosya_tabanı, alt), ...]"""
    figs = "".join(
        f'<a href="/assets/web/yilbasi/{n}-1080.webp" target="_blank" rel="noopener" style="display:block">'
        f'<img src="/assets/web/yilbasi/{n}-540.webp" srcset="/assets/web/yilbasi/{n}-540.webp 540w,/assets/web/yilbasi/{n}-1080.webp 1080w" '
        f'sizes="(max-width:700px) 92vw,360px" loading="lazy" decoding="async" width="1080" height="1350" alt="{html.escape(a)}" '
        f'style="width:100%;height:auto;border-radius:12px;display:block"></a>' for n, a in items)
    cols = "repeat(auto-fit,minmax(230px,1fr))" if len(items) > 1 else "minmax(0,440px)"
    cap_html = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure><div style="display:grid;grid-template-columns:{cols};gap:14px;justify-content:center">{figs}</div>{cap_html}</figure>')


KAMPANYA_TABLO = """<table><thead><tr><th>Oda</th><th>3 gece (2 misafir)</th><th>Öne çıkan</th></tr></thead><tbody>
<tr><td><a href="/odalar/superior/">Superior Oda</a></td><td>20.000 TL</td><td>Konforlu ve pratik</td></tr>
<tr><td><a href="/odalar/junior-suit/">Junior Suit</a></td><td>25.000 TL</td><td>Şömineli</td></tr>
<tr><td><a href="/odalar/king-suit/">King Suit</a></td><td>35.000 TL</td><td>Şömineli, oda içi jakuzi</td></tr>
</tbody></table>
<p class="note">Fiyatlar DİDİ Otel'in yayımladığı yılbaşı kampanya görsellerinden alınmıştır: 31 Aralık, 1 ve 2 Ocak geceleri, kahvaltı dahil. Müsaitlik ve güncel koşullar için rezervasyon hattından teyit alın.</p>"""

MENU_TABLO = """<table><thead><tr><th>Aşama</th><th>Tabaklar</th></tr></thead><tbody>
<tr><td>Başlangıç</td><td>Havuç tarator, humus, pancar borani, Girit ezme (pancar, portakal), köz kırmızı biber (ceviz), roka salata</td></tr>
<tr><td>Ara sıcak</td><td>Patates terin (mantar, krema, isli et), yaprak ciğer, dana kuyruk mantı</td></tr>
<tr><td>Ana yemek</td><td>Yavaş pişmiş kuzu tandır, Mare usulü keşkek</td></tr>
<tr><td>Tatlı</td><td>Kabak tatlısı (tahin, ceviz, kaymak)</td></tr>
<tr><td>İçecek</td><td>Sınırsız: Tekirdağ Altın Serisi rakı, kırmızı şarap, beyaz şarap. Yemek servisinden sonra meyve tabağı ve çerez</td></tr>
<tr><td>Fiyat</td><td><strong>Kişi başı 7.500 TL</strong></td></tr>
</tbody></table>
<p class="note">Menü, Mare Gastro'nun yayımladığı 31 Aralık yılbaşı menüsü görselinden alınmıştır. Menü fiyatı kişi başı 7.500 TL'dir; diğer alkollü içecekler ücrete tabidir. Masa durumu için: 0532 354 08 88.</p>"""


def posts(fig):
    A = [
    # ───────────────────────── 1
    {
     "slug":"sapanca-yilbasi-otelleri-2027-karsilastirma","cat":"Karşılaştırma","img":"dis-cephe","date":D,
     "title":"Sapanca Yılbaşı Otelleri 2027: Fiyat ve Program Karşılaştırması",
     "seo_title":"Sapanca Yılbaşı Otelleri 2027: Fiyat ve Program Karşılaştırması",
     "desc":"Sapanca yılbaşı otelleri 2027: sanatçılı gala paketleri, bungalovlar ve butik oteller tek tabloda. 3 gecelik fiyatlar, neler dahil ve kime uygun.",
     "related":["didi-otel-yilbasi-kampanyasi-2027","sapanca-yilbasi-tatili","sakin-yilbasi-sapanca-butik-otel"],
     "lead":"Sapanca'da 2027 yılbaşı için üç tür konaklama öne çıkıyor: <strong>sanatçılı gala paketi sunan büyük oteller</strong>, <strong>yılbaşı yemeği dahil bungalov tesisleri</strong> ve <strong>oda-kahvaltı çalışan butik oteller</strong>. Yayımlanan paketlere göre 3 gecelik konaklama, iki kişi için 20.000 TL ile 276.000 TL arasında değişiyor; aradaki farkı sanatçı, gala yemeği, limitsiz içecek ve oda tipi belirliyor. Aşağıda 8 Aralık 2026 itibarıyla açıklanan programları, kaynaklarıyla birlikte tek tabloda topladık.",
     "body":"""
<div class="tldr"><b>Özet</b><ul>
<li><strong>Sanatçılı gala:</strong> NG Sapanca (Grup Karnaval), NG Enjoy (Muazzez Ersoy), Elite World Grand Sapanca (Derya Bedavacı).</li>
<li><strong>Bungalov:</strong> Tree Home Sapanca 3 gece 60.000–80.000 TL, yılbaşı yemeği dahil.</li>
<li><strong>Butik otel:</strong> DİDİ Otel Sapanca 3 gece 20.000–35.000 TL (2 misafir, kahvaltı dahil); yılbaşı sofrası aynı bahçedeki Mare Gastro'da.</li>
<li><strong>Karşılaştırırken:</strong> gece sayısı, kişi başı mı oda başı mı, gala dahil mi; üçünü eşitlemeden fiyatlara bakmayın.</li>
</ul></div>
<h2>Sapanca'da 2027 yılbaşı için hangi oteller program açıkladı?</h2>
<p>Aşağıdaki tablo, otellerin resmi sayfalarında ve basında yer alan bilgilere dayanır. Fiyatlar farklı birimlerle açıklandığı için her satırda fiyatın neyi kapsadığını ayrıca belirttik.</p>
<table><thead><tr><th>Tesis</th><th>Tür</th><th>Yılbaşı gecesi</th><th>Açıklanan fiyat</th><th>Neler dahil</th></tr></thead><tbody>
<tr><td>NG Sapanca</td><td>Büyük otel</td><td>Grup Karnaval ile gala</td><td>3 gece, Superior odada kişi başı 50.000 TL'den</td><td>Yarım pansiyon, gala menüsü, gala boyunca limitsiz yerli içecek</td></tr>
<tr><td>NG Enjoy</td><td>Büyük otel</td><td>Muazzez Ersoy ile gala</td><td>3 gecelik paketler oda tipine göre 100.000–276.000 TL</td><td>Konaklama, gala yemeği, konser</td></tr>
<tr><td>Elite World Grand Sapanca</td><td>Büyük otel</td><td>Derya Bedavacı ile gala</td><td>Konaklamalı paketler ortalama 200.000 TL bandında</td><td>Gala yemeği, limitsiz yerli içecek, konser, konaklama</td></tr>
<tr><td>Tree Home Sapanca</td><td>Bungalov</td><td>Muhammet Karaaslan ve DJ</td><td>3 gece: 1+1 60.000, 2+1 70.000, 3+1 80.000 TL (bungalov başı)</td><td>Kahvaltı, yılbaşı akşam yemeği, havai fişek</td></tr>
<tr><td>MC Sapanca Doğal Yaşam Oteli</td><td>Bungalov</td><td>Canlı müzik, havai fişek</td><td>Fiyat resepsiyondan</td><td>Gala yemeği, 1 Ocak brunch</td></tr>
<tr><td>Dedeman Village Sapanca</td><td>Bungalov köyü</td><td>Hilal Sarıbaş ve Orkestrası</td><td>Açıklanmamış</td><td>Belirtilmemiş</td></tr>
<tr><td><a href="/blog/didi-otel-yilbasi-kampanyasi-2027/">DİDİ Otel Sapanca</a></td><td>Butik otel</td><td>Aynı bahçedeki Mare Gastro'da yılbaşı menüsü (ayrı rezervasyon, kişi başı 7.500 TL)</td><td>3 gece, 2 misafir: 20.000 / 25.000 / 35.000 TL (oda başı)</td><td>Kahvaltı; Junior ve King Suit'te şömine, King Suit'te jakuzi</td></tr>
</tbody></table>
<p class="note">Veriler 8 Aralık 2026'da okunmuştur. Sanatçı ve fiyat bilgileri değişebilir; bazı seyahat sitelerinde aynı oteller için farklı sanatçı adları ve 2 gecelik paketler de listeleniyor. Rezervasyondan önce tesisin kendi kanalından teyit alın.</p>
<h2>Fiyatları doğru karşılaştırmak için nelere bakılmalı?</h2>
<p>Yılbaşı paketlerinde en sık yapılan hata, birimi farklı iki fiyatı yan yana koymaktır. Dört soruyu netleştirin:</p>
<ul>
<li><strong>Kişi başı mı, oda başı mı?</strong> NG Sapanca'nın 50.000 TL'si kişi başıdır; iki kişi için 100.000 TL eder. DİDİ Otel'in kampanya fiyatları ise iki misafirlik odanın toplamıdır.</li>
<li><strong>Kaç gece?</strong> Resmi paketlerin çoğu 31 Aralık girişli 3 gecedir. Acente sitelerinde 2 gecelik sürümler de bulunur.</li>
<li><strong>Gala dahil mi?</strong> Büyük otellerde gala yemeği ve konser pakete dahildir, pakete girmeden yalnızca konaklama almak genellikle mümkün değildir. Butik otelde konaklama ve akşam yemeği ayrı planlanır; bu, bütçeyi kendiniz ayarlamanızı sağlar.</li>
<li><strong>Çocuk kuralı:</strong> NG Sapanca galası 12 yaş ve üzerine açıktır, küçükler için ayrı menü sunulur. DİDİ Otel'in bahçesindeki Mare Gastro'ya 15:00'ten sonra çocuk kabul edilmez.</li>
</ul>
<h2>Hangi yılbaşı oteli kime uygun?</h2>
<table><thead><tr><th>Beklenti</th><th>Uygun seçenek</th><th>Neden</th></tr></thead><tbody>
<tr><td>Ünlü sanatçı, büyük salon, spa</td><td>Sanatçılı gala oteli</td><td>Konser, gala ve spa tek pakette; bütçe yüksek</td></tr>
<tr><td>Kalabalık arkadaş grubu, ateş başı</td><td>Bungalov tesisi</td><td>4–6 kişilik birimler, yemek dahil paketler</td></tr>
<tr><td>Çift, sakin gece, iyi sofra</td><td>Butik otel + şef restoranı</td><td>Şömineli oda, kalabalık salon yok, masada servis</td></tr>
<tr><td>Bütçeyi kontrol etmek</td><td>Oda-kahvaltı butik otel</td><td>Gala ücreti zorunlu değil; yemeği ayrıca seçersiniz</td></tr>
</tbody></table>
<h2>DİDİ Otel Sapanca bu tabloda nerede duruyor?</h2>
<p>DİDİ Otel, Kırkpınar'da otoyol gişelerine yaklaşık 500 metre uzaklıkta butik bir oteldir ve yılbaşında bilinçli olarak farklı bir şey sunar: binlerce kişilik gala yerine şömineli oda, sessiz bir bahçe ve aynı bahçede şef restoranı <a href="/#mare">Mare Gastro</a>. Yılbaşı kampanyasında 31 Aralık, 1 ve 2 Ocak geceleri iki gece fiyatına üç gece olarak satılıyor.</p>
""" + KAMPANYA_TABLO + """
<p>Yılbaşı gecesi için Mare Gastro, başlangıçtan tatlıya uzanan bir menü ve sınırsız rakı ile şarap servisi hazırladı; fiyatı kişi başı 7.500 TL. Buna göre iki kişi için üç gece konaklama ve yılbaşı yemeği toplamı 35.000 TL'den başlar. Ayrıntılar <a href="/blog/mare-gastro-yilbasi-menusu-2027/">Mare Gastro yılbaşı menüsü</a> yazısında. Konaklama ve yemek ayrı ayrı rezerve edilir; ikisini birlikte planlamak isterseniz <a href=\"""" + WA + """\">WhatsApp hattımıza</a> yazmanız yeterli.</p>
<h2>Yılbaşı oteli seçerken kontrol listesi</h2>
<div class="spot-progress rev"><span>İlerleme</span><div class="track"><i></i></div><b>0/6</b></div>
<div class="spot-check" data-key="yb-karsilastirma">
<label><input type="checkbox"><span><b>Fiyat birimini sorun</b><span>Kişi başı mı, oda başı mı, KDV ve konaklama vergisi dahil mi.</span></span></label>
<label><input type="checkbox"><span><b>Minimum geceyi öğrenin</b><span>Paketlerin çoğu 3 gece; tek gece her yerde mümkün değil.</span></span></label>
<label><input type="checkbox"><span><b>Gala saatlerini ve içecek kapsamını okuyun</b><span>Limitsiz içecek genellikle yalnızca gala süresince geçerli.</span></span></label>
<label><input type="checkbox"><span><b>Çocuk politikasını teyit edin</b><span>Gala salonları ve bazı restoranlar yaş sınırı uygular.</span></span></label>
<label><input type="checkbox"><span><b>Otelin konumuna bakın</b><span>Gece yol yapmamak için yemek ve oda aynı yerde olsun.</span></span></label>
<label><input type="checkbox"><span><b>İptal koşullarını yazılı alın</b><span>Yılbaşı döneminde ön ödeme ve iptal kuralları değişir.</span></span></label>
</div>
""",
     "sources":[S_NG,S_AA,S_HAB,S_YP],
     "faq":[("Sapanca'da yılbaşı otel fiyatları 2027'de ne kadar?","Yayımlanan paketlere göre 3 gecelik konaklama iki kişi için 20.000 TL (butik otel, oda-kahvaltı) ile 276.000 TL (sanatçılı gala, üst oda tipi) arasında değişiyor. NG Sapanca'da kişi başı 50.000 TL'den, Tree Home Sapanca'da bungalov başı 60.000–80.000 TL, DİDİ Otel Sapanca'da oda başı 20.000–35.000 TL açıklandı."),
            ("Sapanca'da yılbaşında hangi sanatçılar sahne alıyor?","Otellerin ve Anadolu Ajansı'nın duyurularına göre NG Sapanca'da Grup Karnaval, NG Enjoy'da Muazzez Ersoy, Elite World Grand Sapanca'da Derya Bedavacı, Tree Home Sapanca'da Muhammet Karaaslan, Dedeman Village Sapanca'da Hilal Sarıbaş ve Orkestrası sahne alacak. Program değişebileceği için tesisten teyit alın."),
            ("Sapanca'da galasız, sakin bir yılbaşı oteli var mı?","Evet. DİDİ Otel Sapanca oda-kahvaltı çalışan butik bir oteldir; gala zorunluluğu yoktur. İsteyen misafirler yılbaşı yemeğini otel bahçesindeki Mare Gastro'da ayrıca rezervasyon yaparak yiyebilir."),
            ("Yılbaşı paketlerinde minimum kaç gece kalmak gerekiyor?","Sapanca'daki resmi yılbaşı paketlerinin çoğu 31 Aralık 2026 girişli, 3 Ocak 2027 çıkışlı 3 gece üzerinden satılıyor. DİDİ Otel'in kampanyası da 3 gecedir: 2 gece fiyatına 3 gece."),
            ("Sapanca'da en uygun fiyatlı yılbaşı konaklaması hangisi?","Açıklanan fiyatlar arasında 3 gece için en düşük rakam, DİDİ Otel Sapanca'nın Superior oda kampanyasıdır: 2 misafir, kahvaltı dahil 20.000 TL. Bu fiyata yılbaşı gecesi yemeği dahil değildir; otel bahçesindeki Mare Gastro'nun yılbaşı menüsü kişi başı 7.500 TL'dir.")],
    },
    # ───────────────────────── 2
    {
     "slug":"didi-otel-yilbasi-kampanyasi-2027","cat":"Kampanya","img":"yilbasi-mavi-saat","date":D,
     "title":"DİDİ Otel Yılbaşı Kampanyası 2027: 2 Gece Fiyatına 3 Gece",
     "seo_title":"DİDİ Otel Sapanca Yılbaşı Kampanyası 2027: 2 Gece Fiyatına 3 Gece",
     "img_alt":"DİDİ Otel Sapanca yılbaşı kampanya görseli: ışıklandırılmış otel binası, havuz ve karlı bahçe (temsili kış sahnesi)",
     "desc":"DİDİ Otel Sapanca yılbaşı kampanyası: 31 Aralık–2 Ocak geceleri 2 gece fiyatına 3 gece. Superior 20.000, Junior Suit 25.000, King Suit 35.000 TL, kahvaltı dahil.",
     "related":["sapanca-yilbasi-otelleri-2027-karsilastirma","mare-gastro-yilbasi-menusu-2027","sapanca-somineli-jakuzili-oda-yilbasi"],
     "lead":"DİDİ Otel Sapanca'nın 2027 yılbaşı kampanyası <strong>2 gece fiyatına 3 gece</strong> konaklamadır. Kampanya <strong>31 Aralık, 1 Ocak ve 2 Ocak geceleri</strong>ni kapsar; giriş 31 Aralık 2026 perşembe, çıkış 3 Ocak 2027 pazar günüdür. İki misafir için üç gecelik toplam fiyat <strong>Superior Oda'da 20.000 TL, şömineli Junior Suit'te 25.000 TL, şömineli ve jakuzili King Suit'te 35.000 TL</strong>'dir; kahvaltı fiyata dahildir. Rezervasyon için 0533 135 08 88 numaralı WhatsApp hattı kullanılır.",
     "body":"""
<div class="tldr"><b>Özet</b><ul>
<li><strong>Kampanya:</strong> 2 gece fiyatına 3 gece.</li>
<li><strong>Geceler:</strong> 31 Aralık, 1 ve 2 Ocak (perşembe giriş, pazar çıkış).</li>
<li><strong>Fiyat (3 gece, 2 misafir):</strong> Superior 20.000 TL, Junior Suit 25.000 TL, King Suit 35.000 TL.</li>
<li><strong>Dahil:</strong> Kahvaltı. Yılbaşı gecesi yemeği için Mare Gastro'da ayrıca masa ayırtılır (menü kişi başı 7.500 TL).</li>
<li><strong>Rezervasyon:</strong> WhatsApp 0533 135 08 88, telefon 0264 592 12 12.</li>
</ul></div>
""" + posters([("didi-yilbasi-kampanya","DİDİ Otel Sapanca yılbaşı konaklama kampanyası afişi: Yeni Yıla Sapanca'da Girin, 31 Aralık – 2 Ocak, 2 gece fiyatına 3 gece, 3 gece 20.000 TL'den başlayan fiyatlarla, kahvaltı dahil"),
               ("didi-yilbasi-fiyat-listesi","DİDİ Otel Sapanca yılbaşı fiyat listesi: Superior Oda 20.000 TL, şömineli Junior Suit 25.000 TL, şömineli ve jakuzili King Suit 35.000 TL; 3 gece konaklama, kahvaltı dahil")],
              "DİDİ Otel Sapanca'nın yılbaşı kampanya görselleri. Kış sahnesi temsilidir; Sapanca'da yılbaşında kar garantisi yoktur.") + """
<h2>Kampanya hangi tarihleri kapsıyor?</h2>
<p>Kampanya üç geceyi birlikte kapsar: <strong>31 Aralık 2026 perşembe</strong>, <strong>1 Ocak 2027 cuma</strong> ve <strong>2 Ocak 2027 cumartesi</strong> geceleri. 1 Ocak resmi tatil olduğu için bu takvim, yıllık izin kullanmadan ya da en fazla yarım gün izinle dört günlük bir kış tatiline denk gelir. Otele giriş saati 14:00'tür.</p>
<h2>Oda fiyatları ve farkları</h2>
""" + KAMPANYA_TABLO + """
<p>Üç oda tipi de iki misafir içindir. Aralarındaki fark, oda içindeki deneyimdir:</p>
<ul>
<li><strong><a href="/odalar/superior/">Superior Oda</a>:</strong> Yılbaşını Sapanca'da geçirmenin en ekonomik yolu. Gündüzü dışarıda, Kartepe'de ya da göl kıyısında geçirecekler için yeterli ve konforlu.</li>
<li><strong><a href="/odalar/junior-suit/">Junior Suit</a>:</strong> Şömineli. Kış gecesini odada, ateşin karşısında geçirmek isteyen çiftler için.</li>
<li><strong><a href="/odalar/king-suit/">King Suit</a>:</strong> King yatak, şömine ve oda içi jakuzi bir arada. Yılbaşını özel bir kutlamaya, örneğin yıl dönümü ya da evlilik teklifine bağlayacaklar için.</li>
</ul>
""" + posters([("didi-yilbasi-superior","DİDİ Otel Sapanca Superior Oda yılbaşı kampanya görseli, 3 gece 20.000 TL, kahvaltı dahil"),
               ("didi-yilbasi-junior-suit","DİDİ Otel Sapanca şömineli Junior Suit yılbaşı kampanya görseli, 3 gece 25.000 TL, kahvaltı dahil"),
               ("didi-yilbasi-king-suit","DİDİ Otel Sapanca King Suit yılbaşı kampanya görseli: king yatak, şömine, oda içi jakuzi, 3 gece 35.000 TL, kahvaltı dahil")],
              "Oda bazında kampanya görselleri. Görsellere dokunarak büyütebilirsiniz.") + """
<h2>Fiyata neler dahil?</h2>
<p>Kampanya fiyatına üç gece konaklama ve kahvaltı dahildir. Kahvaltı, otel bahçesindeki Mare Gastro'da tabak kahvaltı olarak servis edilir; serpme kahvaltı fiyat farkıyla sunulur. Otelin otoparkı konaklayan misafirlere açıktır.</p>
<p>Yılbaşı gecesi akşam yemeği kampanyaya dahil değildir. Bu geceyi otelden çıkmadan geçirmek isteyenler için Mare Gastro, 31 Aralık'a özel bir menü hazırladı: mezeler, üç ara sıcak, yavaş pişmiş kuzu tandır, kabak tatlısı ve sınırsız rakı ile şarap. Menü kişi başı 7.500 TL'dir ve masa sayısı sınırlıdır; ayrıntılar <a href="/blog/mare-gastro-yilbasi-menusu-2027/">Mare Gastro yılbaşı menüsü</a> yazısında.</p>
<h2>Kampanya kimler için uygun?</h2>
<table><thead><tr><th>Kim</th><th>Önerilen oda</th><th>Neden</th></tr></thead><tbody>
<tr><td>Bütçesini koruyan çift</td><td>Superior</td><td>Üç gece 20.000 TL; kişi başı gecelik yaklaşık 3.330 TL'ye denk gelir</td></tr>
<tr><td>Romantik bir kış gecesi isteyenler</td><td>Junior Suit</td><td>Şömine</td></tr>
<tr><td>Özel gün kutlayanlar</td><td>King Suit</td><td>Şömine ve jakuzi aynı odada</td></tr>
</tbody></table>
<p>Kampanya iki kişilik odalarla sınırlıdır. Üç ve dört kişilik <a href="/odalar/triple/">Triple</a> ve <a href="/odalar/aile/">Aile</a> odaları için yılbaşı dönemi fiyatını rezervasyon hattından ayrıca sorabilirsiniz.</p>
<h2>Sapanca'daki diğer yılbaşı paketleriyle karşılaştırma</h2>
<p>Sapanca'nın büyük otelleri yılbaşında sanatçılı gala paketleri satıyor; örneğin NG Sapanca'nın resmi sitesindeki üç gecelik paket, Superior odada kişi başı 50.000 TL'den başlıyor ve gala yemeğiyle konseri içeriyor. DİDİ Otel'in kampanyası farklı bir ihtiyaca yanıt verir: gala zorunluluğu olmadan, oda-kahvaltı esasıyla ve iki kişi toplam 20.000 TL'den başlayan fiyatla. Tüm seçenekleri <a href="/blog/sapanca-yilbasi-otelleri-2027-karsilastirma/">Sapanca yılbaşı otelleri karşılaştırmasında</a> yan yana görebilirsiniz.</p>
<h2>Rezervasyon nasıl yapılır?</h2>
<ol>
<li><a href=\"""" + WA + """\">WhatsApp hattına</a> (0533 135 08 88) oda tipini ve misafir sayısını yazın.</li>
<li>Müsaitlik, ön ödeme ve iptal koşulları size yazılı olarak iletilir.</li>
<li>Yılbaşı gecesi için Mare Gastro'da masa istiyorsanız aynı mesajda belirtin ya da doğrudan 0532 354 08 88'i arayın.</li>
</ol>
<p>Üç oda tipinde de oda sayısı sınırlıdır; yılbaşı haftası Sapanca'nın en yoğun dönemidir. Üç günü nasıl dolduracağınız konusunda <a href="/blog/sapanca-yilbasi-3-gunluk-program/">31 Aralık – 3 Ocak programı</a> yazısı saat saat bir plan sunuyor.</p>
""",
     "sources":[S_NG],
     "faq":[("DİDİ Otel Sapanca yılbaşı kampanyası nedir?","31 Aralık 2026, 1 Ocak ve 2 Ocak 2027 gecelerini kapsayan, 2 gece fiyatına 3 gece konaklama kampanyasıdır. Kahvaltı dahildir."),
            ("DİDİ Otel yılbaşı fiyatları ne kadar?","İki misafir için üç gecelik toplam fiyat Superior Oda'da 20.000 TL, şömineli Junior Suit'te 25.000 TL, şömineli ve jakuzili King Suit'te 35.000 TL'dir."),
            ("Yılbaşı gecesi yemeği kampanyaya dahil mi?","Hayır. Kampanyaya kahvaltı dahildir. Yılbaşı gecesi için otel bahçesindeki Mare Gastro'nun özel menüsüne ayrıca rezervasyon yapılır; menü kişi başı 7.500 TL'dir. Rezervasyon: 0532 354 08 88."),
            ("Tek gece yılbaşı konaklaması yapılabiliyor mu?","Yayımlanan kampanya üç gece içindir. Tek ya da iki gecelik konaklama imkânını ve fiyatını rezervasyon hattından (WhatsApp 0533 135 08 88) sormanız gerekir."),
            ("DİDİ Otel'de şömineli ve jakuzili oda hangisi?","Junior Suit ve King Suit şöminelidir. Oda içi jakuzi King Suit'te bulunur."),
            ("Kampanya çocuklu aileler için geçerli mi?","Kampanya iki misafirlik Superior, Junior Suit ve King Suit odalarını kapsar. Aile ve Triple odaların yılbaşı fiyatı ayrıca sorulmalıdır. Mare Gastro'ya 15:00'ten sonra çocuk kabul edilmediğini de hesaba katın.")],
    },
    # ───────────────────────── 3
    {
     "slug":"sapanca-yilbasi-mekanlari-2027","cat":"Lezzet","img":"mare-ic","date":D,
     "title":"Sapanca Yılbaşı Mekanları 2027: Yılbaşı Gecesi Nerede Yemek Yenir?",
     "seo_title":"Sapanca Yılbaşı Mekanları 2027: Yılbaşı Gecesi Nerede Yenir?",
     "desc":"Sapanca yılbaşı mekanları 2027: otel galaları, bungalov programları ve şef restoranı Mare Gastro'nun sınırsız içecekli yılbaşı menüsü. Mekan seçme rehberi.",
     "related":["mare-gastro-yilbasi-menusu-2027","sapanca-yilbasi-otelleri-2027-karsilastirma","sapancada-ne-yenir"],
     "lead":"Sapanca'da yılbaşı gecesi için mekan arayanların önünde üç seçenek var: <strong>otel gala salonları</strong>, <strong>bungalov tesislerinin ateş başı programları</strong> ve <strong>şef restoranları</strong>. Gala ve bungalov programlarının neredeyse tamamı konaklama paketiyle birlikte satılıyor; yalnızca masa ayırtıp gidebileceğiniz seçenek sayısı azdır. Bunların başında Kırkpınar'daki <strong>Mare Gastro</strong> gelir: 31 Aralık'ta dört aşamalı bir menü ile sınırsız Tekirdağ Altın Serisi rakı ve şarap servisi sunuyor; menü <strong>kişi başı 7.500 TL</strong>, masa sayısı sınırlı.",
     "body":"""
<div class="tldr"><b>Özet</b><ul>
<li><strong>Konaklamasız masa:</strong> Şef restoranları; Mare Gastro'nun 31 Aralık menüsü kişi başı 7.500 TL, rakı ve şarap sınırsız.</li>
<li><strong>Sanatçılı gala:</strong> NG Sapanca, NG Enjoy, Elite World Grand Sapanca; konaklama paketiyle.</li>
<li><strong>Ateş başı, bungalov:</strong> Tree Home Sapanca, MC Sapanca; konaklama paketiyle.</li>
<li><strong>İpucu:</strong> Alkol alacaksanız yemek yediğiniz yerde ya da yürüme mesafesinde kalın.</li>
</ul></div>
<h2>Sapanca'da yılbaşı gecesi için mekan türleri</h2>
<table><thead><tr><th>Mekan türü</th><th>Atmosfer</th><th>Nasıl satılıyor</th><th>Kime uygun</th></tr></thead><tbody>
<tr><td>Otel gala salonu</td><td>Büyük salon, sahne, sanatçı, yüzlerce kişi</td><td>Konaklama paketine dahil</td><td>Konser ve kalabalık eğlence sevenler</td></tr>
<tr><td>Bungalov tesisi</td><td>Ateş başı, DJ ya da canlı müzik, havai fişek</td><td>3 gecelik bungalov paketi</td><td>Arkadaş grupları</td></tr>
<tr><td>Şef restoranı</td><td>Masada servis, sınırlı masa, sohbet edilebilir ortam</td><td>Masa rezervasyonu</td><td>Çiftler, küçük gruplar, lezzeti öne koyanlar</td></tr>
</tbody></table>
<h2>Mare Gastro: masada servis yılbaşı sofrası</h2>
<p>""" + MARE + """, DİDİ Otel Sapanca'nın bahçesinde, Sapanca Gölü'nün hemen yanında yer alan şef restoranıdır. Yılbaşı gecesi için "Sınırlı Masa, Sınırsız Yılbaşı Eğlencesi" başlığıyla bir menü duyurdu. Açık büfe değil; tabaklar masaya sırayla gelir.</p>
""" + MENU_TABLO + posters([("mare-yilbasi-sofra","Mare Gastro yılbaşı gecesi afişi: Sınırlı Masa, Sınırsız Yılbaşı Eğlencesi; kadeh tokuşturan iki el ve mezelerle dolu yılbaşı sofrası")],
              "Mare Gastro'nun 31 Aralık yılbaşı gecesi duyuru görseli.") + """
<p>Mare Gastro'yu yılbaşı için öne çıkaran dört nokta:</p>
<ul>
<li><strong>Menü baştan belli:</strong> Ne yiyeceğinizi rezervasyondan önce biliyorsunuz; mezelerden kuzu tandıra dört aşama.</li>
<li><strong>Fiyat ve içecek kapsamı net:</strong> Kişi başı 7.500 TL; rakı ve şarap sınırsız, diğer alkollü içecekler ücretli.</li>
<li><strong>Yol derdi yok:</strong> Restoran DİDİ Otel'in bahçesinde. Otelde kalıyorsanız gece yarısından sonra odanız birkaç adım ötede. Ücretsiz otopark ve vale hizmeti var.</li>
<li><strong>Yetişkin ortamı:</strong> Mare Gastro'ya 15:00'ten sonra çocuk kabul edilmez; yılbaşı gecesi yetişkinlere yöneliktir.</li>
</ul>
<p>Masa durumu için """ + MARE_TEL + """ numarasını arayabilirsiniz. Program saatleri ve gecenin akışı rezervasyon sırasında paylaşılır.</p>
<h2>Sanatçılı otel galaları</h2>
<p>Büyük sahne isteyenler için Sapanca'nın üç büyük oteli program açıkladı. NG Sapanca'da Grup Karnaval, NG Enjoy'da Muazzez Ersoy, Elite World Grand Sapanca'da Derya Bedavacı sahne alacak. Bu galalara tek başına bilet satılmıyor; NG Sapanca'nın resmi sayfasına göre gala, 31 Aralık girişli üç gecelik konaklama paketinin parçası ve 20:00–00:00 arasında, gala boyunca limitsiz yerli içecek servisiyle gerçekleşiyor. Fiyatlar için <a href="/blog/sapanca-yilbasi-otelleri-2027-karsilastirma/">yılbaşı otelleri karşılaştırmasına</a> bakın.</p>
<h2>Bungalov tesislerinde yılbaşı</h2>
<p>Kalabalık bir arkadaş grubuyla gelenler için bungalov tesisleri kendi programlarını yapıyor. Tree Home Sapanca, üç gecelik paketine yılbaşı akşam yemeğini, dere kenarında ateş başı ikramlarını ve havai fişeği dahil ediyor; MC Sapanca Doğal Yaşam Oteli gala yemeği, canlı müzik ve 1 Ocak brunch'ı duyurdu. İkisi de konaklamayla birlikte satılıyor.</p>
<h2>Yılbaşı mekanı seçerken sorulacak 6 soru</h2>
<ol>
<li>Menü sabit mi, açık büfe mi? Tabaklar önceden açıklanmış mı?</li>
<li>İçecekler dahil mi, hangi içecekler ve hangi saatler arasında?</li>
<li>Masa size mi ayrılıyor, yoksa ortak masa mı?</li>
<li>Çocuk kabul ediliyor mu?</li>
<li>Gece yarısından sonra nasıl döneceksiniz? Taksi bulmak yılbaşı gecesi zordur.</li>
<li>Ön ödeme ve iptal koşulu nedir?</li>
</ol>
<h2>Yemek ve konaklamayı aynı yerde çözmek</h2>
<p>Yılbaşı gecesinin en pratik planı, yemek yediğiniz yerle uyuduğunuz yerin aynı bahçede olmasıdır. DİDİ Otel'in <a href="/blog/didi-otel-yilbasi-kampanyasi-2027/">2 gece fiyatına 3 gece yılbaşı kampanyası</a> ile Mare Gastro'nun yılbaşı menüsü bu şekilde birleşiyor: akşam restoranda, gece şömineli odada, sabah yine Mare Gastro'da kahvaltı. İkisini birlikte planlamak için <a href=\"""" + WA + """\">WhatsApp'tan</a> yazabilirsiniz.</p>
""",
     "sources":[S_MARE,S_NG,S_AA,S_YP],
     "faq":[("Sapanca'da yılbaşı gecesi nerede yemek yenir?","Konaklama paketi almadan masa ayırtabileceğiniz seçeneklerin başında Kırkpınar'daki Mare Gastro gelir; 31 Aralık'a özel dört aşamalı menü ve sınırsız rakı ile şarap sunuyor. Sanatçılı galalar ve bungalov programları ise konaklama paketiyle birlikte satılıyor."),
            ("Mare Gastro yılbaşı menüsünde neler var?","Havuç tarator, humus, pancar borani, Girit ezme, köz kırmızı biber ve roka salata ile başlar; patates terin, yaprak ciğer ve dana kuyruk mantı ile devam eder. Ana yemek yavaş pişmiş kuzu tandır ve Mare usulü keşkek, tatlı kabak tatlısıdır."),
            ("Mare Gastro'da yılbaşında içecekler dahil mi?","Tekirdağ Altın Serisi rakı ile kırmızı ve beyaz şarap sınırsızdır. Yemekten sonra meyve tabağı ve çerez servis edilir. Diğer alkollü içecekler ücrete tabidir."),
            ("Sapanca'da yılbaşı galasına konaklamasız katılmak mümkün mü?","Büyük otellerin sanatçılı galaları genellikle konaklama paketinin parçası olarak satılır. Konaklamasız katılım imkânı olup olmadığını ilgili otele sormanız gerekir."),
            ("Mare Gastro yılbaşı rezervasyonu nasıl yapılır?","0532 354 08 88 numarasını arayarak ya da maregastro.com üzerinden. Menü kişi başı 7.500 TL'dir ve masa sayısı sınırlıdır; program saatleri rezervasyon sırasında paylaşılır."),
            ("Sapanca'da yılbaşı yemeği kişi başı ne kadar?","Mare Gastro'nun 31 Aralık yılbaşı menüsü kişi başı 7.500 TL'dir; Tekirdağ Altın Serisi rakı ile kırmızı ve beyaz şarap sınırsız olarak fiyata dahildir. Otellerin sanatçılı galaları ise genellikle konaklama paketiyle birlikte fiyatlandırılır."),
            ("Yılbaşı gecesi Mare Gastro'ya çocukla gidilir mi?","Hayır. Mare Gastro'ya 15:00'ten sonra çocuk kabul edilmez.")],
    },
    # ───────────────────────── 4
    {
     "slug":"mare-gastro-yilbasi-menusu-2027","cat":"Lezzet","img":"havuz-restoran","date":D,
     "title":"Mare Gastro Yılbaşı Menüsü 2027: Sınırlı Masa, Sınırsız İçecek",
     "seo_title":"Mare Gastro Yılbaşı Menüsü 2027: Sapanca'da Yılbaşı Sofrası",
     "desc":"Mare Gastro yılbaşı menüsü 2027: kişi başı 7.500 TL. 6 meze, 3 ara sıcak, yavaş pişmiş kuzu tandır, kabak tatlısı ve sınırsız rakı ile şarap.",
     "related":["sapanca-yilbasi-mekanlari-2027","didi-otel-yilbasi-kampanyasi-2027","sapancada-ne-yenir"],
     "lead":"Mare Gastro'nun 31 Aralık 2026 yılbaşı menüsü dört aşamadan oluşur: <strong>altı başlangıç</strong>, <strong>üç ara sıcak</strong>, ana yemek olarak <strong>yavaş pişmiş kuzu tandır</strong> ve tatlı olarak <strong>kabak tatlısı</strong>. Gece boyunca <strong>Tekirdağ Altın Serisi rakı, kırmızı şarap ve beyaz şarap sınırsızdır</strong>; yemekten sonra meyve tabağı ve çerez servis edilir. Restoran Sapanca Kırkpınar'da, DİDİ Otel'in bahçesindedir; menü <strong>kişi başı 7.500 TL</strong>'dir, masa sayısı sınırlıdır ve rezervasyon 0532 354 08 88 numarasından yapılır.",
     "body":"""
<div class="tldr"><b>Özet</b><ul>
<li><strong>Tarih:</strong> 31 Aralık 2026, yılbaşı gecesi.</li>
<li><strong>Menü:</strong> 6 başlangıç, 3 ara sıcak, kuzu tandır, kabak tatlısı.</li>
<li><strong>Fiyat:</strong> Kişi başı 7.500 TL.</li>
<li><strong>Sınırsız içecek:</strong> Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap.</li>
<li><strong>Yer:</strong> Mare Gastro, DİDİ Otel Sapanca bahçesi, Kırkpınar.</li>
<li><strong>Rezervasyon:</strong> 0532 354 08 88, maregastro.com.</li>
</ul></div>
""" + posters([("mare-yilbasi-menu","Mare Gastro 31 Aralık yılbaşı menüsü: başlangıçlar, ara sıcaklar, yavaş pişmiş kuzu tandır, kabak tatlısı; sınırsız Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap")],
              "Mare Gastro'nun yayımladığı yılbaşı menüsü.") + """
<h2>Mare Gastro yılbaşı menüsünde neler var?</h2>
""" + MENU_TABLO + """
<h3>Başlangıçlar: altı meze</h3>
<p>Sofra, rakı ve şarabın yanına yakışan soğuk mezelerle açılır: havuç tarator, humus, pancar borani, pancar ve portakalla hazırlanan Girit ezme, cevizli köz kırmızı biber ve roka salata. Vejetaryen misafirler için sofranın bu bölümü başlı başına doyurucudur.</p>
<h3>Ara sıcaklar</h3>
<p>Üç ara sıcak art arda gelir: mantar, krema ve isli etle hazırlanan patates terin, yaprak ciğer ve dana kuyruk mantı. Dana kuyruk mantı, klasik mantıyı kuyruk etiyle yorumlayan bir Mare tabağıdır.</p>
<h3>Ana yemek: yavaş pişmiş kuzu tandır</h3>
<p>Ana yemek, Mare usulü keşkeğin üzerinde servis edilen yavaş pişmiş kuzu tandırdır. Keşkek, Anadolu düğün sofralarının yemeğidir; yılbaşı gibi kalabalık ve kutlamalı bir geceye iyi oturur.</p>
""" + posters([("mare-yilbasi-ana-yemek","Mare Gastro yılbaşı menüsü ana yemek görseli: Mare usulü keşkek üzerinde yavaş pişmiş kuzu tandır")],
              "Ana yemek: yavaş pişmiş kuzu tandır, Mare usulü keşkek.") + """
<h3>Tatlı ve sonrası</h3>
<p>Tatlı, tahin, ceviz ve kaymakla servis edilen kabak tatlısıdır; Sakarya kabak tatlısıyla bilinen bir yöredir. Yemek servisinden sonra masaya meyve tabağı ve çerez gelir, yani gece yarısına kadar sofra boş kalmaz.</p>
<h2>Sınırsız içecek neleri kapsıyor?</h2>
<p>Menüye üç içecek sınırsız olarak dahildir: <strong>Tekirdağ Altın Serisi rakı</strong>, <strong>kırmızı şarap</strong> ve <strong>beyaz şarap</strong>. Bunların dışındaki alkollü içecekler, örneğin viski ya da kokteyller, ayrıca ücretlendirilir. Alkol kullanmayan misafirler rezervasyon sırasında alkolsüz seçenekleri sorabilir.</p>
<h2>Neden "sınırlı masa"?</h2>
<p>Mare Gastro, gala salonu değil şef restoranıdır. Yılbaşı gecesinde de bu ölçeği korur: masalar sayılıdır, tabaklar mutfaktan tek tek çıkar ve masada servis edilir. Yüzlerce kişilik salonlarda aynı anda servis edilen gala yemeklerinden farkı budur. Google'da 4,9 puan ortalamasına sahip olan restoran, sofrayı gecenin merkezine koyar.</p>
<h2>Yılbaşı gecesi için bilmeniz gerekenler</h2>
<ul>
<li><strong>Çocuk politikası:</strong> Mare Gastro'ya 15:00'ten sonra çocuk kabul edilmez; yılbaşı gecesi yetişkinlere yöneliktir.</li>
<li><strong>Otopark:</strong> Ücretsiz otopark ve vale hizmeti vardır.</li>
<li><strong>Özel istekler:</strong> Pasta, mum ışığı ya da masa süslemesi isteğinizi rezervasyonda belirtirseniz hazırlanır.</li>
<li><strong>Fiyat:</strong> Kişi başı 7.500 TL; menünün tamamı ile sınırsız rakı ve şarap dahil.</li>
<li><strong>Saatler:</strong> Gecenin başlangıç saati rezervasyon sırasında paylaşılır.</li>
</ul>
<h2>Yemekten sonra yola çıkmayın: DİDİ Otel'de konaklama</h2>
<p>Sınırsız içecekli bir geceden sonra direksiyona geçmek seçenek değildir. Mare Gastro'nun bulunduğu bahçe DİDİ Otel Sapanca'ya aittir; odanız restorana birkaç adım uzaklıktadır. Otelin yılbaşı kampanyasında 31 Aralık, 1 ve 2 Ocak geceleri iki gece fiyatına üç gece olarak satılıyor.</p>
""" + KAMPANYA_TABLO + """
<p>Kampanyanın ayrıntıları <a href="/blog/didi-otel-yilbasi-kampanyasi-2027/">DİDİ Otel yılbaşı kampanyası</a> yazısında. Konaklayan misafirlerin 1 Ocak sabahı kahvaltısı da yine Mare Gastro'da servis edilir. Oda için <a href=\"""" + WA + """\">WhatsApp 0533 135 08 88</a>, masa için """ + MARE_TEL + """.</p>
<h2>Mare Gastro'ya nasıl gidilir?</h2>
<p>Restoran Sapanca'nın Kırkpınar mahallesinde, İstasyon 3 Caddesi No: 55 adresindedir. Anadolu Otoyolu'nun (O-4) Sapanca gişelerine yaklaşık 500 metre uzaklıktadır; İstanbul'un Anadolu Yakası'ndan trafiksiz 1,5–2 saat sürer. 31 Aralık öğleden sonra otoyol çok yoğun olur; <a href="/blog/sapanca-yilbasi-tatili/">Sapanca'da yılbaşı rehberindeki</a> ulaşım önerilerine göz atın.</p>
""",
     "sources":[S_MARE],
     "faq":[("Mare Gastro yılbaşı menüsü 2027'de neler var?","Altı başlangıç (havuç tarator, humus, pancar borani, Girit ezme, köz kırmızı biber, roka salata), üç ara sıcak (patates terin, yaprak ciğer, dana kuyruk mantı), ana yemek olarak yavaş pişmiş kuzu tandır ve Mare usulü keşkek, tatlı olarak kabak tatlısı."),
            ("Mare Gastro yılbaşı menüsünde hangi içecekler sınırsız?","Tekirdağ Altın Serisi rakı, kırmızı şarap ve beyaz şarap sınırsızdır. Diğer alkollü içecekler ücrete tabidir."),
            ("Mare Gastro yılbaşı menüsü fiyatı ne kadar?","Mare Gastro yılbaşı menüsü kişi başı 7.500 TL'dir. Fiyata dört aşamalı menü, sınırsız Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap ile yemek sonrası meyve tabağı ve çerez dahildir. Rezervasyon: 0532 354 08 88."),
            ("Mare Gastro nerede?","Sapanca Kırkpınar'da, İstasyon 3 Caddesi No: 55 adresinde, DİDİ Otel Sapanca'nın bahçesinde ve Sapanca Gölü'nün hemen yanındadır."),
            ("Yılbaşı gecesi Mare Gastro'da yemekten sonra nerede kalınır?","Restoranla aynı bahçedeki DİDİ Otel Sapanca'da. Otelin yılbaşı kampanyası 31 Aralık, 1 ve 2 Ocak geceleri için 2 gece fiyatına 3 gece; iki misafir için 20.000 TL'den başlıyor."),
            ("Mare Gastro yılbaşı menüsünde vejetaryen seçenek var mı?","Başlangıçların tamamı (havuç tarator, humus, pancar borani, Girit ezme, köz kırmızı biber, roka salata) ve tatlı etsizdir. Ara sıcak ve ana yemek için alternatif olup olmadığını rezervasyonda sorun.")],
    },
    # ───────────────────────── 5
    {
     "slug":"sapanca-somineli-jakuzili-oda-yilbasi","cat":"Konaklama","img":"lobi","date":D,
     "title":"Sapanca'da Şömineli ve Jakuzili Odada Yılbaşı: Oda Seçme Rehberi",
     "seo_title":"Sapanca Şömineli Jakuzili Otel: Yılbaşı 2027 Oda Rehberi",
     "desc":"Sapanca'da şömineli ve jakuzili odada yılbaşı: otel suiti mi bungalov mu, nelere dikkat edilir; DİDİ Otel'de şömineli ve jakuzili suit fiyatları.",
     "related":["didi-otel-yilbasi-kampanyasi-2027","sapanca-jakuzili-havuzlu-gol-manzarali-oda","sevgiliyle-sapanca-yilbasi"],
     "lead":"Sapanca'da şömineli ve jakuzili odada yılbaşı geçirmek için iki yol var: <strong>bungalov ve villa tesisleri</strong> ya da <strong>şömineli suit odası olan oteller</strong>. Bungalovlar mahremiyet sunar, ancak yemek, ısınma ve gece ulaşımı size kalır. Otel suitinde resepsiyon, restoran ve kahvaltı aynı çatı altındadır. DİDİ Otel Sapanca'da <strong>Junior Suit şömineli</strong>, <strong>King Suit ise hem şömineli hem oda içi jakuzilidir</strong>; yılbaşı kampanyasında üç gece sırasıyla 25.000 TL ve 35.000 TL'dir.",
     "body":"""
<div class="tldr"><b>Özet</b><ul>
<li><strong>Bungalov:</strong> Mahremiyet yüksek; yemek ve hizmet sınırlı, fiyatlar yılbaşında paketle.</li>
<li><strong>Otel suiti:</strong> Şömine ve jakuzi odada; restoran, kahvaltı ve resepsiyon binada.</li>
<li><strong>DİDİ Otel:</strong> Junior Suit (şömine) 3 gece 25.000 TL, King Suit (şömine + jakuzi) 35.000 TL, kahvaltı dahil.</li>
<li><strong>Sorulacaklar:</strong> Şömine gerçek mi dekoratif mi, jakuzi odada mı ortak alanda mı.</li>
</ul></div>
<h2>Şömineli jakuzili otel mi, bungalov mu?</h2>
<table><thead><tr><th>Kriter</th><th>Bungalov / villa</th><th>Otel suiti</th></tr></thead><tbody>
<tr><td>Mahremiyet</td><td>Çok yüksek, müstakil birim</td><td>Yüksek, oda içinde</td></tr>
<tr><td>Yılbaşı yemeği</td><td>Kendiniz hazırlarsınız ya da pakete bağlıdır</td><td>Restoran aynı binada ya da bahçede</td></tr>
<tr><td>Kahvaltı</td><td>Tesise göre değişir</td><td>Dahil</td></tr>
<tr><td>Hizmet</td><td>Sınırlı; gece sorun çıkarsa ulaşmak zor olabilir</td><td>Resepsiyon ve kat hizmeti</td></tr>
<tr><td>Yol</td><td>Çoğu tesis köy yollarında, kışın dik rampalar</td><td>Ana yola ve otoyola yakın oteller var</td></tr>
<tr><td>Fiyat (3 gece, yılbaşı)</td><td>Örnek: Tree Home Sapanca 60.000–80.000 TL</td><td>Örnek: DİDİ Otel 25.000–35.000 TL</td></tr>
</tbody></table>
<p>Kısacası: tamamen baş başa kalmak ve kendi sofranızı kurmak istiyorsanız bungalov, şömine keyfini hizmetle birleştirmek istiyorsanız otel suiti daha doğru tercihtir.</p>
<h2>Rezervasyondan önce sorulması gereken 7 soru</h2>
<ol>
<li><strong>Şömine gerçek mi?</strong> İlanlardaki "şömine" bazen elektrikli ya da görsel şöminedir. Odun yakılan, elektrikli ya da dekoratif; hangisi olduğunu sorun.</li>
<li><strong>Odun dahil mi?</strong> Odunlu şöminelerde odunun ücretli olup olmadığını öğrenin.</li>
<li><strong>Jakuzi nerede?</strong> Oda içinde mi, terasta mı, ortak alanda mı. Kışın açık hava jakuzisi her zaman kullanılabilir olmayabilir.</li>
<li><strong>Sıcak su kapasitesi:</strong> Jakuziyi doldurmak ne kadar sürer, sıcak su yeter mi.</li>
<li><strong>Isıtma:</strong> Şömine dışında merkezi ısıtma ya da klima var mı.</li>
<li><strong>Minimum gece:</strong> Yılbaşında çoğu tesis üç gece ister.</li>
<li><strong>Yemek:</strong> 31 Aralık akşamı nerede yiyeceksiniz ve oraya nasıl gideceksiniz.</li>
</ol>
<h2>DİDİ Otel Sapanca'da şömineli ve jakuzili odalar</h2>
<p>DİDİ Otel, Kırkpınar'da butik bir oteldir ve iki suit tipi kış için özellikle tercih edilir.</p>
""" + posters([("didi-yilbasi-junior-suit","DİDİ Otel Sapanca şömineli Junior Suit yılbaşı kampanya görseli, 3 gece 25.000 TL"),
               ("didi-yilbasi-king-suit","DİDİ Otel Sapanca King Suit: king yatak, şömine ve oda içi jakuzi; yılbaşı kampanyasında 3 gece 35.000 TL")],
              "DİDİ Otel yılbaşı kampanyasında şömineli Junior Suit ve şömineli, jakuzili King Suit.") + """
<h3>Junior Suit: şömineli</h3>
<p><a href="/odalar/junior-suit/">Junior Suit</a> iki kişiliktir ve şöminelidir. Yılbaşı kampanyasında 31 Aralık, 1 ve 2 Ocak geceleri toplam 25.000 TL'dir, kahvaltı dahil.</p>
<h3>King Suit: şömine ve oda içi jakuzi</h3>
<p><a href="/odalar/king-suit/">King Suit</a>, iki kişilik bir suittir: king yatak, şömine ve yatağın yanında bağımsız bir jakuzi küveti. Aynı üç gece için kampanya fiyatı 35.000 TL'dir.</p>
""" + KAMPANYA_TABLO + """
<h2>Şömineli odada yılbaşı gecesi nasıl planlanır?</h2>
<p>En çok tercih edilen akış şöyle: akşam yemeği otel bahçesindeki Mare Gastro'da, gece yarısından sonra oda. Mare Gastro'nun <a href="/blog/mare-gastro-yilbasi-menusu-2027/">yılbaşı menüsü</a> sınırsız rakı ve şarap içerdiği için araç kullanmanız gerekmez; restoran ile oda arasında yalnızca bahçe vardır. Geceyi odada, şöminenin karşısında tamamlamak isteyenler için yeni yılın ilk saatleri en sakin saatlerdir.</p>
<p>Yılbaşını kalabalıksız geçirmek isteyen çiftler için ayrıntılı bir plan <a href="/blog/sevgiliyle-sapanca-yilbasi/">sevgiliyle Sapanca'da yılbaşı</a> yazısında.</p>
<h2>Kışın jakuzili odada nelere dikkat edilir?</h2>
<ul>
<li>Jakuziyi doldurmaya yemeğe çıkmadan önce başlamayın; döndüğünüzde su soğumuş olur. Dönüşte doldurun.</li>
<li>Şömine yanarken odayı kısa aralıklarla havalandırın.</li>
<li>Alkol aldıktan sonra uzun süre sıcak suda kalmayın.</li>
</ul>
<p>Müsaitlik için <a href=\"""" + WA + """\">WhatsApp'tan</a> oda tipini yazmanız yeterli. Şömineli odaların sayısı sınırlıdır ve yılbaşı döneminde hızlı dolar.</p>
""",
     "sources":[S_HAB,S_YP],
     "faq":[("Sapanca'da şömineli jakuzili otel var mı?","Evet. DİDİ Otel Sapanca'da Junior Suit şömineli, King Suit ise hem şömineli hem oda içi jakuzilidir. Ayrıca Sapanca çevresinde şömineli ve jakuzili birçok bungalov ve villa tesisi bulunur."),
            ("Sapanca'da şömineli odada yılbaşı ne kadar?","DİDİ Otel Sapanca'nın yılbaşı kampanyasında üç gece (31 Aralık, 1 ve 2 Ocak) iki misafir için şömineli Junior Suit'te 25.000 TL, şömineli ve jakuzili King Suit'te 35.000 TL'dir; kahvaltı dahildir."),
            ("Yılbaşı için bungalov mu otel mi tercih edilmeli?","Tam mahremiyet ve kendi sofranızı kurmak istiyorsanız bungalov; restoran, kahvaltı ve resepsiyon hizmetiyle birlikte şömine keyfi istiyorsanız otel suiti daha uygundur."),
            ("DİDİ Otel'de jakuzi odanın içinde mi?","Evet, King Suit'te jakuzi oda içindedir."),
            ("Şömineli oda ayırtırken neye dikkat edilmeli?","Şöminenin gerçek mi dekoratif mi olduğunu, odunun ücrete dahil olup olmadığını, odada ek ısıtma bulunup bulunmadığını ve yılbaşı için minimum gece koşulunu sorun.")],
    },
    ]
    from posts_yilbasi2 import posts2
    return A + posts2(fig, posters, KAMPANYA_TABLO, MENU_TABLO)
