# -*- coding: utf-8 -*-
"""Turkish content pages for summarytext.app (26 pages: k1, k2, k3)."""

PAGES = []

# ---------------------------------------------------------------- k1: what to summarize
PAGES += [
dict(key="article", kind="k1", lang="tr", path="/tr/ozetle/makale/", emoji="\U0001F4F0",
     title="Makale Özeti Nasıl Yazılır: Adım Adım Rehber",
     desc="Makale özeti nasıl yazılır? Beş adımda ana fikri bul, önemli noktaları çıkar, örnekleri ayıkla ve kendi cümlelerinle kısa, doğru bir özet yaz.",
     h1="Makale nasıl özetlenir",
     intro="İyi bir makale özeti, yazının neyi savunduğunu ve nedenini çok daha az kelimeyle anlatır. Dergi yazıları, blog gönderileri, köşe yazıları ve açıklayıcı içerikler için işe yarayan güvenilir bir yöntemi aşağıda bulabilirsin.",
     body="""<h2>Önce büyük resmi görmek için oku</h2>
<p>Makaleyi baştan sona bir kez, not almadan oku. İlk okumada tek amacın bir soruyu yanıtlamak: <b>yazar bana ne anlatmaya çalışıyor?</b> Başlıklar ve ara başlıklar yardımcı olur ama tıklanmak için yazılırlar; bu yüzden başlığın ana fikir olduğunu varsayma. Yazarın asıl düşüncesini doğrudan söylediği cümleyi ara; bu cümle genellikle ilk birkaç paragrafta ya da sonuç bölümündedir.</p>
<h2>Beş adımlık yöntem</h2>
<ol class="checks">
<li><b>Ana fikri belirle.</b> Onu kendi cümlelerinle tek bir cümle olarak yaz.</li>
<li><b>Destekleyici noktaları çıkar.</b> Her bölüm ya da paragraf grubu için eklediği tek fikri not et. Makalelerin çoğunda üç ile beş tane vardır.</li>
<li><b>İddiayı kanıttan ayır.</b> İstatistikler, alıntılar ve hikâyeler bir noktayı destekler; özetine giren şey ise noktanın kendisidir.</li>
<li><b>Sonucu not et.</b> Yazar bir şey mi öneriyor, bir şey mi öngörüyor, yoksa açık bir soru mu bırakıyor?</li>
<li><b>Yaz ve kısalt.</b> Ana fikri, destekleyici noktaları ve sonucu tek paragrafta birleştir, sonra anlam katmayan her kelimeyi çıkar.</li>
</ol>
<h2>Neyi tutmalı, neyi atmalı</h2>
<div class="table-scroll"><table>
<tr><th>Tut</th><th>At</th></tr>
<tr><td>Ana argüman ya da bulgu</td><td>Anekdotlar ve dikkat çekici girişler</td></tr>
<tr><td>Temel gerekçeler ve en önemli kanıt</td><td>Aynı noktayı tekrarlayan örnekler</td></tr>
<tr><td>Yazarın vardığı sonuç ya da önerisi</td><td>Uzun alıntılar ve zaten bildiğin arka plan bilgisi</td></tr>
<tr><td>Kaynak göstereceksen yazarın adı ve yayın yeri</td><td>Kendi görüşün (bir yanıt metni yazmıyorsan)</td></tr>
</table></div>
<h2>Makale özeti ne uzunlukta olmalı?</h2>
<p>Çoğu durumda <b>orijinalin kabaca %10-25'ini</b> hedefle. 1.500 kelimelik bir yazı 150-300 kelimelik bir özete dönüşebilir; kendine aldığın hızlı bir not ise iki üç cümle olabilir. Ödevde bir kelime sınırı verilmişse her zaman o geçerlidir. Taslağını kaynakla karşılaştırmak için bir <a href="/tr/kelime-sayaci/">kelime sayacı</a> kullan.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (alıntı):</i> "Bölgedeki pek çok şehir, asfalt okul bahçelerini ağaçlara, çimenlere ve küçük bostanlara dönüştürüyor. Öğretmenler, öğrencilerin teneffüsten sonra daha sakin olduğunu söylüyor; belediyeler de yeşil alanların, eskiden yakındaki sokakları su basmasına yol açan sağanak yağmuru emdiğini belirtiyor. Projeler başta daha pahalı, ancak destekçileri daha düşük bakım masrafı ve daha az sel onarımı sayesinde kendini amorti edeceğini savunuyor."</p><p><i>Özet:</i> Bazı şehirler beton okul bahçelerini yeşil alanlara dönüştürüyor; bu, öğrencileri sakinleştiriyor ve sokaklardaki su baskınlarını azaltıyor gibi görünüyor. Başlangıç maliyeti yüksek olsa da destekçiler uzun vadede tasarruf bekliyor.</p></div>
<h2>Sık yapılan hatalar</h2>
<ul>
<li><b>Paragraf paragraf özetlemek.</b> Sonunda özet değil, kısaltılmış bir kopya elde edersin. Bunun yerine fikirleri grupla.</li>
<li><b>Kendi görüşünü katmak.</b> "İkna edici biçimde" ya da "yanlış olarak" gibi ifadeler eleştiri yazısına aittir, özete değil.</li>
<li><b>İfadeleri kopyalamak.</b> Yazarın birebir sözlerini kullanıyorsan tırnak içine al ve kaynak göster.</li>
<li><b>Sonucu atlamak.</b> Okuyucu argümanın nereye vardığını bilmek ister.</li>
<li><b>Sayıları yanlış aktarmak.</b> Tuttuğun her istatistiği makaleyle yeniden karşılaştır.</li>
</ul>
<h2>İlk taslak için uygulama kullanmak</h2>
<p>Okuman gereken bir yığın makale varsa her birini iPhone ya da iPad'inde Text Summary'ye yapıştır. Kısa bir Summary, en önemli noktayı veren bir Highlight ve birkaç Keywords alırsın; böylece hangi makalelerin dikkatle okunmayı hak ettiğine kolayca karar verirsin. Sonucu bir başlangıç noktası olarak gör: makaleyle karşılaştır, ince ayrıntıları kaçıran yerleri düzelt ve teslim edeceksen son hâlini kendi cümlelerinle yaz.</p>""",
     faq=[
        ("Makale özeti kaç cümle olmalı?", "Kısa bir makale için üç ile beş cümle genellikle ana fikri, temel destekleyici noktaları ve sonucu kapsar. Daha uzun yazılar bir ya da iki tam paragraf gerektirebilir."),
        ("Yazarın adını yazmalı mıyım?", "Özet paylaşılacak ya da notlandırılacaksa evet. Tipik bir giriş şöyledir: Yazar, \"Başlık\" (Yayın, yıl) adlı yazısında ... olduğunu savunuyor."),
        ("Özette alıntı kullanabilir miyim?", "Az miktarda. Özet büyük ölçüde kendi cümlelerinle yazılmalı; bir ifade gerçekten vazgeçilmezse onu birebir alıntıla ve kaynak göster."),
        ("Makale özetlemek ile makale eleştirisi arasındaki fark ne?", "Özet, makalenin ne söylediğini tarafsız biçimde aktarır. Eleştiri ya da inceleme ise bunu ne kadar iyi söylediğini de değerlendirir."),
     ],
     related=["how-to-write-a-summary", "news-story", "how-long-should-a-summary-be"]),

dict(key="research-paper", kind="k1", lang="tr", path="/tr/ozetle/bilimsel-makale/", emoji="\U0001F52C",
     title="Bilimsel Makale Nasıl Özetlenir (Bulguları Kaçırmadan)",
     desc="Bilimsel makale ya da dergi makalesi nasıl özetlenir: doğru sırayla oku; araştırma sorusunu, yöntemi, bulguları ve sınırlılıkları yakalayıp net bir özet yaz.",
     h1="Bilimsel makale nasıl özetlenir",
     intro="Bilimsel makaleler öngörülebilir bir yapıya sahiptir; nereye bakacağını bildiğinde özetlemek kolaylaşır. İşin püf noktası, ayrıntıda boğulmadan araştırma sorusunu, yöntemi, ana bulguyu ve sınırlılıkları yakalamaktır.",
     body="""<h2>Daha akıllıca bir sırayla oku</h2>
<p>Bir makaleyi ilk satırından son satırına kadar okumak zorunda değilsin. Özetlemek için şu sıra zaman kazandırır:</p>
<ol>
<li><b>Başlık ve özet (abstract)</b> - yazarların kendi özeti. Faydalıdır ama çalışmayı en iyi hâliyle sunmak için yazılmıştır.</li>
<li><b>Girişin son paragrafı</b> - araştırma sorusu ya da hipotez genellikle burada belirtilir.</li>
<li><b>Şekiller ve tablolar</b> - temel bulgular çoğu zaman buradadır.</li>
<li><b>Tartışma ve sonuç</b> - yazarların bulguları nasıl yorumladığı ve kabul ettikleri sınırlılıklar.</li>
<li><b>Yöntem</b> - tasarımı, örneklemi ve ölçümleri anlayacak kadarını oku.</li>
</ol>
<h2>Her makale özetinde olması gereken beş şey</h2>
<ol class="checks">
<li><b>Soru:</b> çalışma hangi sorunu ele alıyor ve bu neden önemli?</li>
<li><b>Yöntem:</b> nasıl bir çalışma (deney, anket, kohort, derleme, model), kimlerle ya da neyle ve hangi büyüklükte?</li>
<li><b>Ana bulgular:</b> temel sonuçlar; gerekiyorsa en önemli sayılarla birlikte.</li>
<li><b>Yorum:</b> yazarların bu bulgulardan çıkardığı sonuç.</li>
<li><b>Sınırlılıklar:</b> bulgulara ne kadar güvenebileceğini ya da onları ne kadar genelleyebileceğini etkileyen örneklem büyüklüğü, tasarım zayıflıkları veya açık sorular.</li>
</ol>
<h2>Bulguları iddialardan ayrı tut</h2>
<p>Sık yapılan bir hata, yazarların en güçlü iddiasını bulguymuş gibi aktarmaktır. "Uygulama, bir ilçedeki okullarda sınav puanlarını küçük ama anlamlı bir farkla artırdı" bir bulgudur. "Uygulama öğrenmeyi dönüştürüyor" ise bir yorumdur. Dikkatli bir özet ikisini de aktarır ve hangisinin hangisi olduğunu açıkça belirtir. Özellikle neden-sonuç dili kullanılırken dikkatli ol: korelasyonel bir çalışma, tartışma bölümü öyle ima etse bile bir şeyin başka bir şeye yol açtığını gösteremez.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma bir özet bölümünden alıntı):</i> "Bir dönem boyunca 412 birinci sınıf üniversite öğrencisine uyku düzenlerini ve notlarını sorduk. Hafta içi gecelerde altı saatten az uyuduğunu bildiren öğrencilerin not ortalaması, ders yükü hesaba katıldıktan sonra bile yedi saat ve üzeri uyuyanlardan düşüktü. Veriler öz bildirime dayalı ve gözlemsel olduğu için kısa uykunun düşük notlara yol açıp açmadığını belirleyemiyoruz."</p><p><i>Özet:</i> 412 birinci sınıf öğrencisiyle yapılan bir dönemlik ankette, hafta içi daha kısa uyku daha düşük notlarla ilişkili bulundu; ancak öz bildirime dayalı, gözlemsel tasarım neden-sonuç ilişkisini gösteremiyor.</p></div>
<h2>Uzunluk ve biçim</h2>
<p>Bir literatür taraması ya da açıklamalı kaynakça için makale özeti çoğunlukla <b>100-200 kelimedir</b>. Kendi notların için yapılandırılmış bir biçim iyi çalışır: soru, yöntem, bulgular, sonuç ve sınırlılıklar için birer satır, artı tam künye. Kendi çalışman için resmî bir özet bölümü yazman gerekiyorsa <a href="/tr/rehber/abstract-nasil-yazilir/">abstract nasıl yazılır</a> rehberine bak.</p>
<h2>Kaçınılması gereken hatalar</h2>
<ul>
<li>Abstract'ı kopyalayıp özet diye sunmak - bu yazarların çerçevesidir, seninki değil.</li>
<li>Bulguların ne kadar geniş uygulanabileceğini gösteren örneklemi ya da ortamı atlamak.</li>
<li>Sayıları yuvarlamak ya da yanlış aktarmak. Rakamları doğrudan tablolardan al.</li>
<li>Sınırlılıklar bölümünü görmezden gelmek.</li>
</ul>
<h2>Yapay zekâ özeti nerede işe yarar</h2>
<p>Onlarca makaleyi elerken abstract'ı ve tartışma bölümünü Text Summary'ye yapıştırmak her biri için hızlı bir Summary, bir Highlight ve Keywords verir; bu da ilgili olanları ilgisizlerden ayırmana yardımcı olabilir. Kaynak göstereceğin her şey için makalenin kendisine dön: yapay zekâ özetleri bulgu ile spekülasyon arasındaki farkı bulanıklaştırabilir ve sayıları yanlış aktarabilir.</p>""",
     faq=[
        ("Abstract'ı doğrudan özetim olarak kullanabilir miyim?", "Hayır. Abstract yazarların kendi sözleri ve çerçevesidir. Tırnak işareti olmadan yeniden kullanmak intihaldir ve abstract sınırlılıkları nadiren vurgular."),
        ("Makale özetine istatistik eklemeli miyim?", "Ana bulguyu taşıyan bir ya da iki sayıyı, örneğin örneklem büyüklüğünü ve etkiyi ekle ve bunları makaleden birebir aktar."),
        ("Tam anlamadığım bir makaleyi nasıl özetlerim?", "Soruya, tasarıma ve sonuca sade bir dille odaklan, önemli terimlerin anlamına bak ve tahmin yürütmek yerine emin olmadığın noktaları not et."),
     ],
     related=["how-to-write-an-abstract", "researchers", "check-ai-summaries"]),

dict(key="book-chapter", kind="k1", lang="tr", path="/tr/ozetle/kitap-bolumu/", emoji="\U0001F4D6",
     title="Kitap Bölümü Nasıl Özetlenir: Roman ve Kurgu Dışı",
     desc="Ders ya da sınav için kitap bölümü özeti nasıl çıkarılır: romanda ve kurgu dışında neyi takip etmeli, ne uzunlukta yazmalı ve tekrar kullanılabilir bir şablon.",
     h1="Kitap bölümü nasıl özetlenir",
     intro="Bölüm özetleri uzun bir kitabı dakikalar içinde gözden geçirebileceğin bir şeye dönüştürür. Romanlar ve kurgu dışı kitaplar için yaklaşım farklıdır, ama ikisinde de iş neyin değiştiğini ve bunun neden önemli olduğunu yakalamaya dayanır.",
     body="""<h2>Başlamadan önce</h2>
<p>Neden özetlediğini bil. Sınava hazırlık için bölüm özeti önemli kavramlara ve argümanlara ihtiyaç duyar; bir okuma grubu için olan özet olay örgüsüne ve karakterlere; öğretmen için olan ise metinden kanıtlarla birlikte ikisine de ihtiyaç duyabilir. Dikkatle okumaya başlamadan önce bölüm başlığına, ara başlıklara, ilk ve son paragraflara göz at; bunlar çoğu zaman bütün bölümün çerçevesini çizer.</p>
<h2>Kurgu özetlemek</h2>
<p>Bir roman ya da öykü için <b>ne olduğuna ve neyin değiştiğine</b> odaklan:</p>
<ul>
<li><b>Olaylar:</b> hikâyeyi ilerleten iki ile dört olay. Yalnızca atmosfer yaratan sahneleri atla.</li>
<li><b>Karakterler:</b> kimler var ve durumları, ilişkileri ya da kavrayışları nasıl değişiyor.</li>
<li><b>Mekân:</b> yalnızca değişiyorsa ya da olaylar için önemliyse.</li>
<li><b>Çatışma ve dönüm noktası:</b> hangi sorun ortaya çıkıyor ya da çözülüyor?</li>
<li><b>Temalar ya da motifler:</b> dersin analiz istiyorsa bölümün geliştirdiği fikirler hakkında tek satır.</li>
</ul>
<p>Olayları genellikle şimdiki zamanla anlat ("Mara mektubu buluyor"); edebî metinleri tartışırken yaygın olarak tercih edilen anlatım budur.</p>
<h2>Kurgu dışı metin özetlemek</h2>
<p>Ders kitapları, tarih, bilim ya da iş kitapları için <b>argümana</b> odaklan:</p>
<ul>
<li>Bölümün ana iddiası ya da amacı.</li>
<li>Önemli kavramlar ve yazarın onları nasıl tanımladığı.</li>
<li>Temel destekleyici kanıtlar ya da örnekler - hepsi değil, bir iki tanesi.</li>
<li>Bölümün bir öncekiyle nasıl bağlandığı ve bir sonrakine nasıl zemin hazırladığı.</li>
</ul>
<h2>Tekrar kullanılabilir bir şablon</h2>
<ol class="checks">
<li><b>Bölüm ve sayfalar:</b> numara, başlık, sayfa aralığı.</li>
<li><b>Ana nokta:</b> tek cümle.</li>
<li><b>Önemli olaylar ya da fikirler:</b> üç ile beş madde.</li>
<li><b>Önemli terimler, isimler ya da alıntılar:</b> sayfa numaralarıyla.</li>
<li><b>Neden önemli:</b> bölümü kitabın bütünüyle ilişkilendiren tek cümle.</li>
</ol>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma bir pasaj):</i> "Tomas limana bir daha dönmeyeceğine dair kendine söz vermişti. Ama radyoda fırtına uyarısı geçip kız kardeşi telefonunu açmayınca eski kamyoneti aldı ve yağmurun içinden, kapalı fırının ve boş okulun önünden geçerek iskelenin ucunda hâlâ bağlı duran teknesini görene kadar sürdü."</p><p><i>Özet:</i> Verdiği söze rağmen Tomas, fırtına sırasında kız kardeşini bulmak için limana döner ve teknesinin hâlâ iskelede olduğunu görür.</p></div>
<h2>Ne uzunlukta olmalı?</h2>
<p>Ders notları için bir bölüm özeti genellikle <b>150-300 kelime</b>, yani yaklaşık yarım sayfadır. Bütün bir kitabı bölüm bölüm özetliyorsan her birini kısa tut ki tüm set okunabilir kalsın. Daha fazla pratik kural için <a href="/tr/rehber/ozet-ne-kadar-uzun-olmali/">özet ne kadar uzun olmalı</a> rehberine bak.</p>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Önemli sahneleri seçmek yerine her sahneyi sırayla yeniden anlatmak.</li>
<li>Ödevlerde lazım olacak sayfa numaralarını unutmak.</li>
<li>Bir karakterin inandığı şeyle yazarın savunduğu şeyi karıştırmak.</li>
<li>Görev yalnızca özet isterken analiz yazmak ya da tam tersi.</li>
</ul>
<h2>Uygulama kullanmak</h2>
<p>Daktilo edilmiş notların ya da kullanmana izin verilen dijital bir bölüm kopyan varsa, tekrar için hızlı bir Summary, Highlight ve Keywords almak üzere onu Text Summary'ye yapıştırabilirsin. Sonucu kitapla karşılaştır - kurgu metinlerin yapay zekâ özetleri ironiyi, alt metni ve kimin ne söylediğini kaçırabilir - ve teslim edeceğin her şey için kendi notlarını kullan.</p>""",
     faq=[
        ("Bölüm özetinde alıntı olmalı mı?", "Genellikle sayfa numarasıyla birlikte en fazla bir kısa ve önemli alıntı. Gerisi kendi cümlelerinle olmalı."),
        ("Roman özetinde hangi zamanı kullanmalıyım?", "Edebî bir eserde olanları anlatırken şimdiki zaman yaygın olarak tercih edilir; yine de öğretmeninin ya da okulunun beklentisine uy."),
        ("Çok uzun bir bölümü nasıl özetlerim?", "Onu kısımlara ayır, her kısım için bir cümle yaz, sonra bu cümleleri birleştirip kısaltarak bir paragraf hâline getir."),
     ],
     related=["students", "lecture-notes", "how-to-write-a-summary"]),

dict(key="essay", kind="k1", lang="tr", path="/tr/ozetle/kompozisyon/", emoji="✍️",
     title="Deneme ve Kompozisyon Nasıl Özetlenir: Tez, Argüman, Sonuç",
     desc="Bir deneme ya da kompozisyon nasıl net özetlenir: tezi belirle, her argümanı izle, örnekleri çıkar ve doğru uzunlukta, tarafsız bir dille özet yaz.",
     h1="Deneme ve kompozisyon nasıl özetlenir",
     intro="Denemeler bir tez ve bir argüman zinciri etrafında kurulur; bu da özetine hazır bir iskelet verir. Senin işin bu iskeleti çok daha az kelimeyle, açık ve tarafsız biçimde göstermek.",
     body="""<h2>Önce tezi bul</h2>
<p>Tez, denemenin merkezî iddiasıdır. Öğrenci ödevlerinde ve akademik denemelerde genellikle girişin sonunda yer alır; daha uzun ya da daha edebî denemelerde yavaş yavaş kurulur ve ancak sona doğru açıkça ifade edilir. Kendine sor: <b>yazar yalnızca tek bir cümle söyleyebilseydi bu ne olurdu?</b> Başka bir şey yapmadan önce bu cümleyi kendi kelimelerinle yaz.</p>
<h2>Argümanın izini sür</h2>
<p>Denemelerin çoğu, her biri tezi destekleyen bir dizi noktadan geçer. Paragrafların başındaki konu cümleleri en iyi rehberdir. Her temel gerekçeyi birkaç kelimeyle not et ve yazarın <b>karşı argümanları</b> nasıl ele aldığına dikkat et; iyi bir özet, deneme karşıt bir görüşe değiniyorsa bunu ve verilen yanıtı belirtir.</p>
<h2>Adım adım</h2>
<ol class="checks">
<li>Denemenin tamamını bir kez not almadan oku.</li>
<li>Tezin ve her gelişme paragrafının konu cümlesinin altını çiz.</li>
<li>Her ana noktayı kendi kelimelerinle, birer satır olarak yaz.</li>
<li>Sonucu not et: tezi yineliyor mu, genişletiyor mu, yoksa sınırlıyor mu?</li>
<li>Bir paragraf taslağı yaz: yazar ve başlık, tez, ana noktalar, sonuç.</li>
<li>Örnekleri, retorik soruları ve tekrar eden noktaları çıkar.</li>
<li>Anlamını değiştirmediğinden emin olmak için denemeyi bir kez daha oku.</li>
</ol>
<h2>Tarafsız bir dil kullan</h2>
<p>Özet aktarır; yargılamaz. Yazarın ne yaptığını doğru anlatan aktarma fiilleri kullan: <i>savunur, öne sürer, ileri sürer, açıklar, sorgular, sonucuna varır</i>. Görev bir yanıt ya da eleştiri istemiyorsa <i>parlak biçimde</i> veya <i>başaramıyor</i> gibi değerlendirici ifadelerden kaçın. Fikirleri düzenli olarak yazara bağla ("yazara göre..."), böylece okuyucu denemenin görüşlerini seninkilerle asla karıştırmaz.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma alıntı):</i> "Ev ödevi çoğu zaman disiplin kazandırmanın bir yolu olarak savunulur. Oysa küçük öğrenciler için uzun ödevler, keyif için okumaya, oyuna ve aile zamanına ayrılan vakti elinden alabilir; bunların hepsi de öz denetimi öğretir. Bu nedenle okullar ilkokul öğrencilerinin ödevlerini kısa ve odaklı tutmalı, daha uzun bağımsız projeleri büyük öğrencilere bırakmalıdır."</p><p><i>Özet:</i> Yazar, uzun ödevlerin disiplin kazandıran başka etkinliklerden zaman çaldığını belirterek ilkokulların ödevi kısa ve odaklı görevlerle sınırlaması, büyük projeleri ise daha büyük öğrencilere ayırması gerektiğini savunuyor.</p></div>
<h2>Uzunluk</h2>
<p>Standart bir denemenin özeti çoğunlukla <b>100-250 kelimelik tek bir paragraf</b>, yani orijinalin yaklaşık %10-25'idir. Tek cümlelik bir özet de işe yarar: seni tezi ve ana gerekçesini kesin biçimde ifade etmeye zorlar. Ayrıntılar için <a href="/tr/rehber/ozet-ne-kadar-uzun-olmali/">özet ne kadar uzun olmalı</a> rehberine bak.</p>
<h2>Kaçınılması gereken hatalar</h2>
<ul>
<li>Tez yerine arka plan bilgisiyle başlamak.</li>
<li>Yazarın verdiği her örneği sıralamak.</li>
<li>Birkaç kelimesini değiştirerek cümleleri kopyalamak - bu hâlâ kaynağa fazla yakındır. Bkz. <a href="/tr/rehber/intihalsiz-ozet-yazma/">intihal yapmadan özet yazma</a>.</li>
<li>Kendi karşı argümanlarını eklemek.</li>
</ul>
<h2>Uygulamayla dene</h2>
<p>Ana sayfamızdaki eğitim makalesi gerçek bir örnektir: Text Summary onu bir Summary paragrafına, tek satırlık bir Highlight'a ve birkaç Keywords'e dönüştürdü. Bu tür bir sonuç kendi okumanı kontrol etmek için faydalıdır; uygulamanın Highlight'ı senin belirlediğin tezden farklıysa nedenini görmek için denemeyi yeniden oku. Notlandırılacak çalışmalar için kendi özetini yaz ve okulunun yapay zekâ araçlarıyla ilgili kurallarına uy.</p>""",
     faq=[
        ("Denemede tez nerede bulunur?", "Çoğunlukla girişin sonunda; ama bazen sonuç bölümünde ya da açılışa yayılmış olarak. Her paragrafın desteklediği iddiayı ara."),
        ("Özette kendi görüşüme yer verebilir miyim?", "Saf bir özette hayır. Ödev özet ve yorum istiyorsa özeti tarafsız tut, görüşünü ayrı bir bölüme yaz."),
        ("Deneme özetinde hangi fiilleri kullanmalıyım?", "Savunur, açıklar, öne sürer, ileri sürer, kabul eder ve sonucuna varır gibi tarafsız aktarma fiillerini."),
     ],
     related=["how-to-write-a-summary", "summary-vs-paraphrase", "students"]),

dict(key="news-story", kind="k1", lang="tr", path="/tr/ozetle/haber/", emoji="\U0001F5DE️",
     title="Haber Nasıl Özetlenir: 5N1K Yöntemi",
     desc="Bir haber 5N1K ve ters piramit yöntemiyle iki üç cümlede nasıl özetlenir; bilgileri, kaynakları ve sayıları doğru aktarmanın yolları bu rehberde.",
     h1="Haber nasıl özetlenir",
     intro="Haberler en önemli bilgiler başta gelecek şekilde yazılır; bu da onları özetlenmesi en kolay metinler yapar. Asıl zorluk doğru kalmak ve olanı, insanların olan hakkında söylediklerinden ayırmaktır.",
     body="""<h2>Ters piramitten yararlan</h2>
<p>Haberlerin çoğu <b>ters piramit</b> yapısını izler: temel bilgiler ilk bir iki paragrafta, ardından destekleyici ayrıntılar, alıntılar ve arka plan önem sırasına göre azalarak gelir. Bu, giriş paragrafının çoğu zaman özetinin büyük kısmını zaten içerdiği anlamına gelir. Onu dikkatle oku, sonra geri kalanını onu değiştiren ya da sınırlayan bir şey var mı diye tara.</p>
<h2>5N1K'yi yanıtla</h2>
<div class="table-scroll"><table>
<tr><th>Soru</th><th>Neye bakmalı</th></tr>
<tr><td><b>Kim</b></td><td>İlgili kişiler, kurumlar ya da yerler</td></tr>
<tr><td><b>Ne</b></td><td>Olay, karar ya da bulgu</td></tr>
<tr><td><b>Ne zaman</b></td><td>Tarih ya da zaman aralığı</td></tr>
<tr><td><b>Nerede</b></td><td>Yer</td></tr>
<tr><td><b>Neden</b></td><td>Belirtilen sebep ya da gerekçe - ve bunu kimin söylediği</td></tr>
<tr><td><b>Nasıl</b></td><td>Nasıl olduğu ya da nasıl işleyeceği</td></tr>
</table></div>
<p>Her haber altı sorunun hepsini yanıtlamaz. "Neden" bilinmiyorsa ya da tartışmalıysa boşluğu doldurmak yerine bunu belirt.</p>
<h2>Gerçekler ve birine atfedilen iddialar</h2>
<p>İyi gazetecilik iddiaları kaynağına bağlar: "polisin açıklamasına göre", "bakanlığın verdiği bilgiye göre", "eleştirmenler ... savunuyor". Bu atfı özetinde koru. Haber "hükümet, politikanın maliyetleri düşüreceğini söylüyor" derken senin "politika maliyetleri düşürecek" yazman bir iddiayı gerçeğe dönüştürür. Bu, hem insanların hem de yapay zekânın yazdığı haber özetlerinde en sık rastlanan hatadır.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma haber):</i> "Belediye meclisi salı günü 7'ye karşı 2 oyla, Haziran-Eylül arasında cumartesi günleri Çarşı Caddesi'ni araç trafiğine kapatma kararı aldı. Meclis üyeleri, değişikliğin yerel esnafa yardımcı olacağını ve merkezi yayalar için daha güvenli hâle getireceğini söyledi. Bazı işletme sahipleri ise yakındaki köylerden arabayla gelen müşterilerin uzak durabileceği uyarısında bulunarak plana karşı çıktı."</p><p><i>Özet:</i> Belediye meclisi salı günü 7'ye karşı 2 oyla Çarşı Caddesi'ni yaz aylarında cumartesileri araca kapatma kararı aldı; meclis bunun esnafa ve yayalara yarayacağını söylerken bazı işletme sahipleri arabayla gelen müşterilerini kaybetmekten endişe ediyor.</p></div>
<h2>Ne uzunlukta?</h2>
<p>Bir haber özeti genellikle <b>bir ile üç cümledir</b> - çoğu zaman 60 kelimenin altında. Birkaç haberi kapsayan bir bülten için her habere bir cümle ve kaynak bağlantısı vermek yaygındır. Daha uzun bir dosya haber ya da analiz yazısı içinse <a href="/tr/ozetle/makale/">makale özeti</a> yöntemini kullan.</p>
<h2>Paylaşmadan önce kontrol listesi</h2>
<ol class="checks">
<li>Sayılar, tarihler ve isimler haberle birebir aynı.</li>
<li>İddialar onları dile getiren kişiye atfedilmiş.</li>
<li>Haber bir anlaşmazlığı aktarıyorsa iki taraf da belirtilmiş.</li>
<li>Kaynağı ve tarihi not etmişsin - haberler hızla değişir.</li>
<li>Başlığın çerçevesi, haberin gerçekte aktardığının yerini almamış.</li>
</ol>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Haberin kendisi yerine başlığı özetlemek.</li>
<li>"Ön", "tahminî" ya da "iddia edilen" gibi niteleyicileri atmak.</li>
<li>Okuduğun başka haberlerdeki bilgileri karıştırmak.</li>
</ul>
<h2>Birkaç haberi bir arada özetlemek</h2>
<p>Gelişmekte olan bir olayı takip ediyor ya da günlük bir bülten hazırlıyorsan önce her haberi ayrı ayrı özetle, sonra birleştir. Her güncellemede neyin yeni olduğunu, önceki hangi ayrıntıların düzeltildiğini ve farklı yayın organlarının nerede ayrıştığını not et. Bülteni yayın saatine göre değil, okuyucun için önem sırasına göre düzenle ve herkesin asıl haberi kontrol edebilmesi için her madde için bir bağlantı ve tarih tut.</p>
<h2>Uygulama kullanmak</h2>
<p>Uzun haberleri hızla takip etmek istediğinde metni Text Summary'ye yapıştırıp bir Summary, Highlight ve Keywords al; başka bir işle uğraşırken sesli okuma düğmesiyle dinle. Herhangi bir şeyi başkasına iletmeden önce isimleri, sayıları ve atıfları asıl haberle karşılaştır.</p>""",
     faq=[
        ("Haberin girişi (spot) nedir?", "Haberin açılış cümlesi ya da paragrafıdır; normalde en önemli bilgileri, yani kim, ne, ne zaman ve nerede sorularının yanıtlarını içerir."),
        ("Bir haber özeti ne kadar kısa olabilir?", "Basit bir haber için tek cümle çoğu zaman yeterlidir; yeter ki kim, ne ve ne zaman sorularını doğru yanıtlasın."),
        ("Haberden alıntı eklemeli miyim?", "Genellikle alıntıları kaynağını belirterek kendi cümlelerinle aktar. Yalnızca söylenen sözün kendisi haber değeri taşıyorsa doğrudan alıntıla."),
     ],
     related=["article", "tldr-meaning", "check-ai-summaries"]),
]

PAGES += [
dict(key="email", kind="k1", lang="tr", path="/tr/ozetle/e-posta/", emoji="\U0001F4E7",
     title="E-posta ya da Uzun E-posta Zinciri Nasıl Özetlenir",
     desc="Uzun bir e-postayı ya da karışık bir yazışma zincirini nasıl özetlersin: kararları, görevleri, sorumluları ve tarihleri çıkar, okunacak kısa bir özet yaz.",
     h1="E-posta ya da e-posta zinciri nasıl özetlenir",
     intro="Uzun e-postalar ve herkese yanıtlı yazışmalar önemli olan birkaç şeyi gizler: ne kararlaştırıldı, senin ne yapman gerekiyor ve ne zamana kadar. İyi bir e-posta özeti tam olarak bunları, on saniyede okunabilecek bir biçimde öne çıkarır.",
     body="""<h2>Okuyucu bir e-posta özetinden ne ister</h2>
<p>İster bir yazışmayı kendin yakalamaya çalış, ister bilgiye eklenmemiş bir iş arkadaşına ilet, sorular neredeyse her zaman aynıdır:</p>
<ul>
<li><b>Konu ne?</b> Tek satırlık bağlam.</li>
<li><b>Ne kararlaştırıldı?</b> Uzlaşmalar, onaylar, retler.</li>
<li><b>Ne hâlâ açık?</b> Henüz kimsenin yanıtlamadığı sorular.</li>
<li><b>Kim neyi, ne zamana kadar yapacak?</b> Sorumlusu ve son tarihi belli görevler.</li>
</ul>
<h2>Uzun bir yazışma zinciri nasıl özetlenir</h2>
<ol class="checks">
<li><b>En eski mesajdan başlayarak oku.</b> Zincirler en yeniyi üstte gösterir ama kararlar zamanla oluşur.</li>
<li><b>Fikir değişikliklerini işaretle.</b> Son tarih cumadan pazartesiye kaydıysa yalnızca son değer önemlidir - ama değiştiğini not et.</li>
<li><b>Görevleri</b> okurken, her birini üstlenen kişinin adıyla birlikte topla.</li>
<li><b>Nezaket ifadelerini,</b> imzaları, tekrar eden alıntı metinleri ve "teşekkürler!" yanıtlarını yok say.</li>
<li><b>Özeti</b> aşağıdaki yapıyı kullanarak yaz.</li>
</ol>
<h2>İşe yarayan bir özet biçimi</h2>
<div class="table-scroll"><table>
<tr><th>Bölüm</th><th>İçerik</th></tr>
<tr><td>Bağlam</td><td>Tek cümle: konu ve neden şimdi önemli olduğu</td></tr>
<tr><td>Kararlar</td><td>Üzerinde anlaşılanların madde listesi</td></tr>
<tr><td>Görevler</td><td>İş - sorumlu - son tarih</td></tr>
<tr><td>Açık sorular</td><td>Hâlâ yanıt bekleyenler ve kimden beklendiği</td></tr>
</table></div>
<p>En önemli maddeyi en başa koy. Bir yönetici için özetliyorsan vermesi gereken bir karar varsa onunla başla.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma zincir, kısaltılmış):</i> "Müşteri atölyesini 14'üne alabilir miyiz? / 14'ü bana uyar ama salon dolu, online yapabilir miyiz? / Online olur, yeni davetiyeyi ben gönderirim. / Hukuk ekibi inceleyebilsin diye güncel sunumu da perşembeye kadar paylaşır mısınız?"</p><p><i>Özet:</i> Müşteri atölyesi 14'ünde online yapılacak; yeni davetiyeyi Sam gönderiyor, güncel sunum ise hukuk incelemesi için perşembeye kadar teslim edilmeli.</p></div>
<h2>Kendi e-postanın başına özet yazmak</h2>
<p>Uzun e-postalar yazıyorsan okuyucularına yardım etmek için iki satırlık bir özetle başla; buna bazen <b>TL;DR</b> ya da "Özet" etiketi konur. Önce isteği ya da sonucu söyle, ayrıntıyı altta ver. Bkz. <a href="/tr/rehber/tldr-ne-demek/">TL;DR ne demek ve nasıl kullanılır</a>.</p>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Sonradan geri alınmış erken bir kararı aktarmak.</li>
<li>Sorumlusu belirtilmemiş görevler - bunlar genellikle yapılmaz.</li>
<li>Özeti daha geniş bir gruba iletirken gizli ayrıntıları dahil etmek.</li>
<li>Özeti yazışmanın kendisi kadar uzun tutmak.</li>
</ul>
<h2>Gizlilikle ilgili bir not</h2>
<p>İş e-postalarını herhangi bir online araca ya da yapay zekâ uygulamasına yapıştırmadan önce kurumunun iç bilgilerin ve müşteri bilgilerinin paylaşımıyla ilgili politikasını kontrol et. Mümkün olduğunda isimleri, adresleri ve hassas ayrıntıları çıkar.</p>
<h2>Yazışmaya yeni katılan biri için özetlemek</h2>
<p>Uzun bir yazışmayı bilgiye eklenmemiş bir iş arkadaşına iletirken yalnızca "aşağıya bakabilir misin" yazma. İletilen mesajların üstüne üç dört satır ekle: onu neden dahil ettiğini, şimdiye kadar neyin kararlaştırıldığını ve ondan tam olarak ne beklediğini. Bu küçük özet çoğu zaman onu kırk mesaj okumaktan kurtarır ve grubun zaten verdiği kararların yeniden tartışılmasını önler.</p>
<h2>Uygulama kullanmak</h2>
<p>İşlemene izin verilen uzun bültenler ya da mesajlar için metni iPhone ya da iPad'inde Text Summary'ye yapıştırıp bir Summary, Highlight ve Keywords al, sonra sonucu yanıtına ya da notlarına kopyala. Harekete geçmeden önce isimleri, tarihleri ve verilen sözleri her zaman asıl e-postayla karşılaştır.</p>""",
     faq=[
        ("Bir e-posta özeti ne uzunlukta olmalı?", "Kaydırmadan okunabilecek kadar kısa - genellikle iki ile altı satır ya da birkaç madde."),
        ("E-posta özetinde ilk ne gelmeli?", "Okuyucu için en önemli karar ya da istek; ardından sorumluları ve son tarihleriyle birlikte görevler."),
        ("İş e-postalarını bir yapay zekâ aracına yapıştırmak güvenli mi?", "İşvereninin kurallarına bağlı. Önce politikayı kontrol et, kişisel ya da gizli bilgileri çıkar."),
     ],
     related=["meeting-notes", "professionals", "tldr-meaning"]),

dict(key="meeting-notes", kind="k1", lang="tr", path="/tr/ozetle/toplanti-notlari/", emoji="\U0001F5D2️",
     title="Toplantı Notları Nasıl Özetlenir (Şablonlu)",
     desc="Dağınık toplantı notlarını net bir özete dönüştür: kararlar, görevler, sorumlular, son tarihler ve açık sorular; her seferinde kullanabileceğin basit şablonla.",
     h1="Toplantı notları nasıl özetlenir",
     intro="Toplantı notları genellikle yarım cümlelerin, yan tartışmaların ve ortalara gömülmüş kararların karışımıdır. İyi bir toplantı özeti bunu herkese neyin kararlaştırıldığını ve sırada ne olduğunu söyleyen kısa bir kayda dönüştürür.",
     body="""<h2>Toplantı özetinin amacı</h2>
<p>Kimsenin tutanağın kelimesi kelimesine dökümüne ihtiyacı yok. Katılanlar neyi kabul ettiklerinin teyidini ister; katılamayanlar ise neyin değiştiğini ve yeni görevleri olup olmadığını bilmek ister. Özetin bir dakikadan kısa sürede okunabilmeli ve herkesi hiçbir belirsizlik bırakmadan işine döndürmeli.</p>
<h2>Tekrar kullanabileceğin bir şablon</h2>
<ol class="checks">
<li><b>Toplantı:</b> adı, tarihi, katılımcılar.</li>
<li><b>Amaç:</b> neden toplandığınıza dair tek cümle.</li>
<li><b>Önemli kararlar:</b> her biri tek ve net bir cümleyle.</li>
<li><b>Görevler:</b> iş, sorumlu, son tarih.</li>
<li><b>Açık sorular / bekleyenler:</b> gündeme gelip çözülmeyen konular.</li>
<li><b>Sonraki toplantı:</b> tarih ve devreden gündem maddeleri.</li>
</ol>
<h2>Ham notlar özete nasıl dönüştürülür</h2>
<p><b>Hemen yap.</b> Kısaltmalarının ne anlama geldiğini hâlâ hatırlarken, birkaç saat içinde özeti yaz.</p>
<p><b>Sınıflandır, yeniden anlatma.</b> Notların üzerinden aklında üç renk fosforlu kalemle geç: kararlar, görevler ve açık sorular. Geri kalan her şey - tartışmanın nasıl geçtiği, ilk kimin ne dediği - genellikle atılabilir.</p>
<p><b>Kararları açıkça yaz.</b> Toplantılar çoğu zaman belirsiz bir uzlaşmayla biter. Bunu somut bir ifadeye dönüştür ("Pilot uygulamayı mart ayında iki ekiple başlatıyoruz") ki katılmayan varsa hemen söyleyebilsin.</p>
<p><b>Her görevin tek bir sorumlusu olsun.</b> "Pazarlama bir baksın" bir görev değildir. "Priya brifi 10 Mayıs'a kadar hazırlıyor" ise bir görevdir.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal notlar (uydurma):</i> "bütçe - 3. çeyrekte seyahatte aşım, yakl. %12 / karar: müşteri dışı seyahat eylüle kadar donduruldu / Leo politika belgesini güncelleyecek / Ana ağustostaki konferansı sordu - karar yok / sonraki kontrol 2 hf"</p><p><i>Özet:</i> 3. çeyrekteki yaklaşık %12'lik aşımın ardından müşteri dışı seyahatler eylüle kadar donduruldu; Leo seyahat politikasını güncelliyor, ağustostaki konferans talebi ise iki hafta sonraki kontrol toplantısına kadar açık kalıyor.</p></div>
<h2>Uzunluk ve biçim</h2>
<p>Toplantı özetlerinin çoğu <b>yarım sayfaya</b> sığar. Burada maddeler paragraflardan daha iyidir, çünkü okuyucular kendi adlarını arayarak göz gezdirir. Görevlerdeki sorumluların adlarını kalın yaz. Özeti tüm katılımcılara ve kararlardan etkilenen herkese gönder.</p>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Tartışmayı ayrıntılı kaydedip kararları örtük bırakmak.</li>
<li>Görevleri kişilere değil gruplara vermek.</li>
<li>Son tarihleri unutmak ya da "en kısa sürede" yazmak.</li>
<li>Odada kalması gereken hassas sözleri eklemek.</li>
<li>Özeti kimse bağlamı hatırlamazken, günler sonra göndermek.</li>
</ul>
<h2>Transkriptleri özetlemek</h2>
<p>Toplantı aracın bir transkript üretiyorsa aynı kurallar geçerlidir, yalnızca daha fazla gürültü vardır. Kararları ve görevleri hızla bulmak için "anlaştık", "hadi", "yapabilir misin", "cumaya kadar" ve "sonraki adım" gibi ifadeleri ara. Transkriptleri herhangi bir harici hizmete vermeden önce kurumunun kurallarını kontrol et.</p>
<h2>Uygulama kullanmak</h2>
<p>Notlarını telefonunda yazıyorsan ya da kullanmana izin verilen bir transkriptin varsa, hızlı bir Summary, ana sonucu veren bir Highlight ve birkaç Keywords almak için onu Text Summary'ye yapıştırabilirsin. Ardından görevleri ve sorumluları kendin ekle - bunlar insan muhakemesi gerektirir ve ilgili kişilerle teyit edilmelidir. Önceki sonuçların tarihleriyle Summary Records'ta kalır; bu da eski toplantılara dönüp bakmayı kolaylaştırır.</p>""",
     faq=[
        ("Toplantı tutanağı ile toplantı özeti arasındaki fark ne?", "Tutanak resmî bir kayıttır, bazen kurallar gereği zorunludur ve önergeleri ve oylamaları içerebilir. Özet ise kararlara ve görevlere odaklanan daha kısa, gayriresmî bir derlemedir."),
        ("Toplantı özetini kim yazmalı?", "İdeal olarak toplantı başlamadan önce belirlenen biri; böylece not alırken özeti göz önünde bulundurabilir."),
        ("Konuşan herkesi listelemeli miyim?", "Genellikle hayır. Katılımcıları bir kez listele; kişilerin adını yalnızca bir görevi üstlendikleri ya da bir karar verdikleri yerde an."),
     ],
     related=["email", "report", "professionals"]),

dict(key="report", kind="k1", lang="tr", path="/tr/ozetle/rapor/", emoji="\U0001F4CA",
     title="Rapor Nasıl Özetlenir ve Yönetici Özeti Nasıl Yazılır",
     desc="İş ya da teknik rapor nasıl özetlenir, yönetici özeti nasıl yazılır: önce bulgular, önemli sayılar, öneriler ve karar vericilerin ihtiyaç duyduğu bilgiler.",
     h1="Rapor nasıl özetlenir",
     intro="Raporlar onları okumaya vakti olmayan okuyucular için yazılır. İster başkasının raporunu özetle, ister kendi raporunun yönetici özetini yaz, amaç aynıdır: karar vericilere önce bulguları ve önerileri sunmak.",
     body="""<h2>İki farklı durum</h2>
<p><b>Sana gelen bir raporu özetlemek</b> - örneğin bir sektör araştırmasını ya da bir danışmanın analizini - ekibin için önemli olanı çıkarmak demektir. <b>Kendi raporun için yönetici özeti yazmak</b> ise birinin raporun geri kalanını okumadan harekete geçebileceği, tek başına anlamlı bir genel bakış hazırlamak demektir. Teknikler örtüşür ama ikincisi kendi başına eksiksiz olmalıdır.</p>
<h2>Özü hızla bul</h2>
<ol>
<li><b>Önce mevcut özeti, sonucu ve önerileri oku</b> - raporun nereye vardığını gösterirler.</li>
<li><b>Girişte amaç ve kapsamı kontrol et</b>: rapor hangi soruyu, kimin için ve hangi dönem için yanıtlıyor?</li>
<li><b>Ara başlıkları, grafikleri ve tabloları</b> temel sonuçlar için tara.</li>
<li><b>Yöntemi kısaca oku</b>, böylece bulguların ne kadar ağırlık taşıyabileceğini bilirsin.</li>
</ol>
<h2>Yönetici özetinde neler bulunur</h2>
<ol class="checks">
<li><b>Amaç:</b> raporun ele aldığı soru ya da sorun.</li>
<li><b>Temel bulgular:</b> en önemli sayılarla birlikte, her biri tek cümlelik üç ile beş bulgu.</li>
<li><b>Sonuçlar:</b> bulguların ne anlama geldiği.</li>
<li><b>Öneriler:</b> ne yapılmalı, kim tarafından ve bunun için ne gerekiyor.</li>
<li><b>Riskler ya da sınırlılıklar:</b> sonucu değiştirebilecek her şey.</li>
</ol>
<p>Cevapla başla. Karar vericiler özü arka plandan sonra değil, ilk paragrafta öğrenmek ister.</p>
<h2>Uzunluk</h2>
<p>Yönetici özeti genellikle <b>bir sayfa ya da daha azdır</b> ve çoğu zaman tam raporun kabaca %5-10'u kadardır. Dışarıdan gelen bir raporun kendi ekibin için hazırlanan özeti daha da kısa olabilir: sayfa referanslarıyla bir paragraf ve birkaç madde.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma rapor alıntısı):</i> "Müşteri destek talepleri, büyük ölçüde mart ayında yeni fatura biçimine geçilmesinin ardından gelen faturalandırma sorularının etkisiyle bir önceki yıla göre %34 arttı. Ortalama ilk yanıt süresi 4 saatten 9 saate çıktı. Faturalandırma SSS'lerine doğrudan faturalardan bağlantı verilen bir pilot uygulama, altı hafta içinde faturalandırma taleplerini yaklaşık beşte bir oranında azalttı."</p><p><i>Özet:</i> Destek talepleri çoğunlukla martta değişen faturalarla ilgili sorular nedeniyle %34 arttı ve yanıt süreleri iki katından fazlasına çıktı; altı haftalık bir pilotta faturalardan SSS'ye bağlantı vermek faturalandırma taleplerini yaklaşık beşte bir azalttı, bu yüzden tam uygulamaya geçiş değerlendirilmeye değer.</p></div>
<h2>Sayıları sunmak</h2>
<ul>
<li>Rakamları birebir aktar; birimlerini ve dönemlerini koru.</li>
<li>Tutarlı biçimde yuvarla ve yuvarladığında "yaklaşık" de.</li>
<li>Ham sayı listesi yerine tek bir anlamlı karşılaştırmayı tercih et ("iki katına çıktı", "geçen yıla göre %34 arttı").</li>
<li>Raporun çekincelerini koru: tahminler, küçük örneklemler ve projeksiyonlar öyle olduklarını belirterek verilmeli.</li>
</ul>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Özet yerine giriş yazmak - arka plan bir bulgu değildir.</li>
<li>Raporda olmayan bilgiler eklemek.</li>
<li>Öneriyi en sona gömmek.</li>
<li>Hedef okuyucunun bilmeyeceği jargonu kullanmak.</li>
</ul>
<h2>Kendi ekibin için rapor özetlemek</h2>
<p>Rapor dışarıdan geliyorsa ilgisine dair tek satır ekle: ekibinin planları ya da kararları için ne anlama geldiğini. Meslektaşların ayrıntıları kendileri kontrol edebilsin diye yayıncıyı, tarihi ve sayfa referanslarını ekle.</p>
<h2>İlk geçiş için uygulama kullanmak</h2>
<p>Bir araçla paylaşmana izin verilen uzun raporlarda bölümleri Text Summary'ye yapıştırmak her kısım için hızlı bir Summary, Highlight ve Keywords verir; bu da yazmaya başlamadan önce genel yapıyı görmene yardımcı olur. Bunu yalnızca taslak olarak kullan: her sayıyı raporla karşılaştır, okuyucularının ihtiyaç duyduğu önerileri ve bağlamı kendin ekle.</p>""",
     faq=[
        ("Yönetici özeti giriş bölümüyle aynı şey mi?", "Hayır. Giriş raporu hazırlar; yönetici özeti ise bulgular ve öneriler dahil raporun tamamını yoğunlaştırır."),
        ("Yönetici özetini ne zaman yazmalıyım?", "En son, rapor bittikten sonra; böylece nihai bulguları yansıtır."),
        ("Yönetici özetinde grafik olmalı mı?", "Genellikle hayır; ama özet bir sayfadan uzunsa basit bir temel grafik yardımcı olabilir."),
     ],
     related=["professionals", "meeting-notes", "how-long-should-a-summary-be"]),

dict(key="lecture-notes", kind="k1", lang="tr", path="/tr/ozetle/ders-notlari/", emoji="\U0001F393",
     title="Ders Notları Nasıl Özetlenir: Etkili Tekrar İçin",
     desc="Ders notlarını tekrara hazır özetlere dönüştür: ne zaman yapmalı, neyi tutmalı, soru ve anahtar kelime nasıl eklenir ve tekrar nasıl verimli yapılır.",
     h1="Ders notları nasıl özetlenir",
     intro="Ham ders notları bir ay sonra nadiren işe yarar. Onları dersten kısa süre sonra özetlemek, dağınık noktaları gerçekten tekrar yapabileceğin derli toplu bir fikir setine dönüştürür.",
     body="""<h2>Notlarını özetlemek neden işe yarar</h2>
<p>Notları yoğunlaştırılmış biçimde yeniden yazmak seni neyin önemli olduğuna ve fikirlerin nasıl bağlandığına karar vermeye zorlar. Asıl mesele bu çabadır: bu, bilgiyi işlemenin aktif bir yoludur ve genellikle fosforlu kalemle çizilmiş sayfaları yeniden okumaktan daha kalıcı öğrenme sağlar. Özet ayrıca sınavlardan önce elli sayfa not yerine gözden geçirebileceğin kısa bir belge verir.</p>
<h2>Ne zaman özetlemeli</h2>
<p>İdeal olarak dersten sonraki <b>24 saat içinde</b>, boşlukları hâlâ hafızandan doldurabilirken. Her dersten sonra kısa bir özet çıkarmak, bütün bir dönemi sınavdan önceki hafta özetlemekten çok daha kolaydır.</p>
<h2>Adım adım</h2>
<ol class="checks">
<li><b>Önce boşlukları doldur.</b> Yarım kalmış noktaları slaytlar, ders kitabı ya da bir sınıf arkadaşının notlarıyla tamamla.</li>
<li><b>Dersin ana sorusunu bul.</b> Bugünkü konu neyi açıklamaya çalışıyordu? Bunu en üste yaz.</li>
<li><b>Noktaları üç ile beş başlık altında grupla.</b> Dersler dağılabilir; özetin dağılmamalı.</li>
<li><b>Tanımları, önemli örnekleri ve formülleri</b> birebir koru - sınavlarda sorulan bunlardır.</li>
<li><b>Tekrarları,</b> şakaları, idari duyuruları ve zaten iyi bildiğin her şeyi çıkar.</li>
<li><b>Sorular ekle.</b> Her başlığı ezberden yanıtlayabileceğin bir soruya dönüştür.</li>
<li><b>Anahtar kelimeleri</b> hızlı tekrar için en alta listele.</li>
</ol>
<h2>İyi çalışan biçimler</h2>
<div class="table-scroll"><table>
<tr><th>Biçim</th><th>En uygun olduğu durum</th></tr>
<tr><td>Cornell tarzı sayfa (ipuçları, notlar, özet)</td><td>Çoğu ders; kendini test etme yerleşik olarak var</td></tr>
<tr><td>Maddeli taslak</td><td>Yapılandırılmış, bilgi yoğun dersler</td></tr>
<tr><td>Kavram haritası</td><td>İlişkilerin önemli olduğu konular</td></tr>
<tr><td>Tek paragraf özet + anahtar kelimeler</td><td>Haftalık hızlı tekrar</td></tr>
</table></div>
<p>Bunlarla ilgili daha fazlası <a href="/tr/rehber/not-alma-yontemleri/">not alma yöntemleri</a> rehberinde.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal notlar (uydurma):</i> "arz/talep - fiyat artar -> talep düşer (çoğu mal) / istisnalar? lüks? / esneklik = talebin ne kadar tepki verdiği / esnek olmayan ör. temel gıda, ilaç / esnek ör. restoran yemeği / hoca: sınavda esneklik sorusu muhtemel"</p><p><i>Özet:</i> Fiyatlar arttığında talep genellikle düşer ve esneklik bu tepkinin ne kadar güçlü olduğunu ölçer: temel gıda ve ilaç gibi zorunlu ihtiyaçlar esnek değildir, restoran yemeği gibi isteğe bağlı harcamalar ise esnektir.</p></div>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Notları yoğunlaştırmadan temize çekmek.</li>
<li>Tanımları atıp genel izlenimlerle yetinmek.</li>
<li>Kendini hiç test etmemek - yalnızca yeniden okuduğun bir özet çok daha az etkilidir.</li>
<li>Sınav haftasını beklemek.</li>
</ul>
<h2>Özetleri tekrara dönüştürmek</h2>
<p>Özet ancak kullanırsan işe yarar. Haftada bir özetini kapat ve her başlığı sesli olarak ya da boş bir sayfaya açıklamaya çalış, sonra neyi kaçırdığını kontrol et. Sınavlardan önce haftalık özetleri her konu için tek bir genel bakışta birleştir ve konuların nasıl bağlandığını not et. Bu kısa tekrarları birkaç haftaya yaymak, her şeyi sonda yeniden okumaktan genellikle çok daha iyi sonuç verir ve hangi derslere dönmen gerektiğini erkenden gösterir.</p>
<h2>Kayıtlarla çalışmak</h2>
<p>Dersler kaydediliyorsa kaydın tamamını yazıya dökmek yerine onu boşlukları doldurmak ve tanımları kontrol etmek için kullan. Yeniden bakmak istediğin kısımların zaman damgalarını not et.</p>
<h2>Uygulama kullanmak</h2>
<p>Notlarını klavyeyle yazıyorsan onları Text Summary'ye yapıştırmak sana bir Summary, dersin ana noktasını veren bir Highlight ve bir Keywords listesi verir - tekrar kartları için iyi bir başlangıç noktası. Sonuçların tarihleriyle Summary Records'ta kalır, böylece her haftanın özetini yeniden bulabilirsin. Tanımların ve formüllerin hâlâ birebir doğru olduğunu kontrol et ve kendi sorularını ekle: öğrenme, o kısmı kendin yaptığında gerçekleşir.</p>""",
     faq=[
        ("Bir ders özeti ne uzunlukta olmalı?", "Her ders için yaklaşık bir sayfa ya da daha az. Orijinal notlarının yarısından uzunsa yoğunlaştırmaya devam et."),
        ("Slaytları mı yoksa kendi notlarımı mı özetlemeliyim?", "İkisini de: doğruluk için slaytları, hocanın vurguladığı ya da sözlü açıkladığı şeyler için kendi notlarını kullan."),
        ("Slaytlar zaten elimdeyse özetlemeye değer mi?", "Evet. Slaytlar hocanın taslağıdır; özetlemek seni fikirleri kendin anlamaya ve birbirine bağlamaya zorlar."),
     ],
     related=["note-taking-methods", "students", "how-to-find-keywords"]),

dict(key="terms-and-conditions", kind="k1", lang="tr", path="/tr/ozetle/kullanim-kosullari/", emoji="\U0001F4DC",
     title="Kullanım Koşulları Nasıl Okunur ve Özetlenir",
     desc="Kullanım koşullarını ya da gizlilik politikalarını okuyup özetleme ipuçları: önce hangi bölümlere bakmalı, ne not etmeli. Genel öneriler, hukuki tavsiye değil.",
     h1="Kullanım koşulları nasıl okunur ve özetlenir",
     intro="Hizmet şartlarını baştan sona okuyan pek az kişi vardır, ama seni etkileyen kısımların odaklı bir özeti yalnızca birkaç dakika sürer. Bunlar bir belgeyi anlamana yardım edecek genel okuma ipuçlarıdır - hukuki tavsiye değildir.",
     body="""<h2>Önemli: bu hukuki tavsiye değildir</h2>
<p>Kullanım koşullarının özeti, ister sen yaz ister bir araç, yalnızca bir okuma yardımcısıdır. Geçerli olan tam metindir ve yasalar ülkeden ülkeye değişir. Gerçek mali ya da hukuki sonuçları olan sözleşmelerde - kira, iş sözleşmesi, kredi - belgenin tamamını oku ve belirsiz bir şey varsa yetkin bir uzmana danış.</p>
<h2>Önce nereye bakmalı</h2>
<p>Hizmet şartları genellikle benzer bölüm başlıkları kullanır. Bunlara atlamak için tarayıcının bul işlevini kullan:</p>
<div class="table-scroll"><table>
<tr><th>Bölüm</th><th>Neyi not etmeli</th></tr>
<tr><td>Ödeme, yenileme, iptal</td><td>Nasıl ücretlendirildiğin, otomatik yenilenip yenilenmediği, nasıl ve ne zaman iptal edeceğin, iadeler</td></tr>
<tr><td>Veri ve gizlilik</td><td>Neyin toplandığı, nasıl kullanıldığı, paylaşılıp satılmadığı, nasıl silineceği</td></tr>
<tr><td>Senin içeriğin</td><td>Yüklediğin şeyler üzerinde hangi hakları verdiğin</td></tr>
<tr><td>Koşullarda değişiklik</td><td>Haber vermeden değiştirilip değiştirilemeyeceği ve nasıl bilgilendirileceğin</td></tr>
<tr><td>Fesih</td><td>Hesabını ne zaman kapatabilecekleri, verilerine ne olacağı</td></tr>
<tr><td>Uyuşmazlıklar</td><td>Anlaşmazlıkların nerede ve nasıl çözüleceği</td></tr>
</table></div>
<h2>Özetlemek için bir yöntem</h2>
<ol class="checks">
<li>Belgenin tarihini ve sürümünü not et - koşullar değişir.</li>
<li>Yukarıdaki bölümleri oku ve her biri için sade bir dille tek satır yaz.</li>
<li><i>otomatik, ücret, üçüncü taraf, paylaşmak, saklamak, feragat, fesih</i> gibi kelimeleri ara.</li>
<li>Şaşırtıcı ya da beklemeyeceğin her şeyi işaretle.</li>
<li>Metinden yanıtlayamadığın soruları listele.</li>
</ol>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma madde):</i> "Aboneliğiniz, dönem bitiminden en az 24 saat önce iptal etmediğiniz sürece her faturalandırma döneminin sonunda otomatik olarak yenilenir. İptal, mevcut dönemin sonunda geçerli olur ve yasanın gerektirdiği durumlar dışında ödenmiş ücretler iade edilmez."</p><p><i>Özet:</i> Abonelik, dönem bitiminden en az bir gün önce iptal edilmezse otomatik yenilenir; iptal bir sonraki yenilemeyi durdurur ama yasa gerektirmedikçe mevcut dönemin ücretini iade etmez.</p></div>
<h2>Sade dil ipuçları</h2>
<ul>
<li>Uzun hukuki cümleleri "yapabilirsin / yapamazsın / onlar yapabilir / onlar yapacak" kalıbına çevir.</li>
<li>Koşulları koru: "-medikçe", "hariç" ve "en az 24 saat" gibi ifadeler anlamı tamamen değiştirir.</li>
<li>İstisnaları özetleyip yok etme - çoğu zaman en önemli kısım onlardır.</li>
<li>İleride dayanman gerekebilecek her şey için birebir ifadeyi alıntıla.</li>
</ul>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Riskler yüksekken tam metin yerine bir özete güvenmek.</li>
<li>Koşulların ayrı bir gizlilik politikasına ya da ücret tarifesine atıf yaptığını gözden kaçırmak.</li>
<li>Güncelliğini yitirmiş bir sürümü özetlemek.</li>
</ul>
<h2>İki hizmeti karşılaştırmak</h2>
<p>Uygulamalar ya da hizmetler arasında seçim yapıyorsan her biri için aynı bölümleri küçük bir tabloda özetle: fiyat ve yenileme, iptal, veri paylaşımı ve hesap silme. Özetler yan yana durduğunda farklar hemen göze çarpar ve tam metne yalnızca kararın için önemli noktalarda dönebilirsin.</p>
<h2>Uygulama kullanmak</h2>
<p>Uzun bir bölümü Text Summary'ye yapıştırmak, dikkatle okumaya başlamadan önce yön bulman için hızlı bir Summary, Highlight ve Keywords verebilir. Yapay zekâ özetleri istisnaları ve koşulları atlayabilir; hukuki metinlerde ise asıl önemli olan çoğu zaman bunlardır. Bu yüzden önemli her ayrıntıyı her zaman orijinal ifadeden teyit et.</p>""",
     faq=[
        ("Kullanım koşullarının bir özetine güvenebilir miyim?", "Yalnızca yön bulmak için. Geçerli olan tam metindir; önemli sözleşmelerde metnin tamamını okumalı ya da profesyonel destek almalısın."),
        ("Koşulların en önemli kısmı hangisi?", "Çoğu insan için: ödemeler ve iptal, veri ve gizlilik ve içeriğin üzerinde hangi hakları verdiğin."),
        ("Koşullardaki değişiklikleri nasıl takip ederim?", "Kabul ettiğinde bir kopya kaydet ya da tarihi ve sürümü not et, güncelleme bildirimleri geldiğinde de onları oku."),
     ],
     related=["check-ai-summaries", "professionals", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k2: who it's for
PAGES += [
dict(key="students", kind="k2", lang="tr", path="/tr/kimler-icin/ogrenciler/", emoji="\U0001F392",
     title="Öğrenciler İçin Özet Çıkarma: Daha Hızlı Çalış, Daha Çok Hatırla",
     desc="Öğrenciler özetle nasıl daha hızlı okur, daha iyi tekrar yapar ve ödev yazar: pratik teknikler, sınav ipuçları ve yapay zekâ özetlerini sorumlu kullanmak.",
     h1="Öğrenciler için özet çıkarma",
     intro="Özet çıkarmak, geliştirebileceğin en faydalı çalışma becerilerinden biridir: okuma listelerini bitirmene, sınavlara hazırlanmana ve daha iyi ödevler yazmana yardım eder. Yapay zekâyla ya da onsuz, bunu nasıl iyi kullanacağın aşağıda.",
     body="""<h2>Özetler en çok nerede işe yarar</h2>
<ul>
<li><b>Okuma listeleri:</b> her makale ya da bölümden sonra kısa bir özet yazarsan hatırlamak için metnin tamamını bir daha okumak zorunda kalmazsın.</li>
<li><b>Sınav tekrarı:</b> bir dönemin notlarını birkaç sayfaya indirmek neyi bildiğini ve neyi bilmediğini gösterir.</li>
<li><b>Ödevler ve araştırma:</b> kaynaklarının özetleri yazarları karşılaştırmayı ve bir argüman kurmayı çok kolaylaştırır.</li>
<li><b>Grup çalışması:</b> ortak bir özet herkesi hızla aynı noktaya getirir.</li>
</ul>
<h2>Yalnızca kısaltmak için değil, öğrenmek için özetle</h2>
<p>Öğrenme, neyin önemli olduğuna karar verip onu kendi cümlelerinle anlatma çabasından gelir. Birkaç alışkanlık bu çabayı değerli kılar:</p>
<ol class="checks">
<li><b>Önce kitabı kapat.</b> Bir bölümü okuduktan sonra hatırladıklarını yaz, sonra kontrol edip düzelt.</li>
<li><b>Kendi cümlelerinle yaz.</b> Bir fikri başka sözlerle ifade edemiyorsan muhtemelen henüz anlamamışsındır.</li>
<li><b>Sorular ekle.</b> Her ana noktayı bir soruya dönüştür ve sonra kendini test et.</li>
<li><b>Tanımları ve formülleri birebir koru</b> - sınavların ödüllendirdiği ayrıntılar bunlardır.</li>
<li><b>Düzenli tekrar yap.</b> Günlere ve haftalara yayılmış kısa tekrarlar tek bir uzun oturumdan daha etkilidir.</li>
</ol>
<h2>Farklı dersler için özetler</h2>
<div class="table-scroll"><table>
<tr><th>Ders</th><th>Özetinde odaklanman gerekenler</th></tr>
<tr><td>Fen bilimleri</td><td>Tanımlar, süreçler, neden-sonuç ilişkileri, formüller</td></tr>
<tr><td>Tarih ve sosyal bilimler</td><td>Olaylar, nedenler, sonuçlar, temel argümanlar ve tarihler</td></tr>
<tr><td>Edebiyat</td><td>Olay örgüsü, karakterlerin değişimi, temalar, sayfa numaralı önemli alıntılar</td></tr>
<tr><td>Yabancı diller</td><td>Ana fikirler, yeni kelimeler, kullanışlı ifadeler</td></tr>
</table></div>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma ders kitabı pasajı):</i> "Fotosentez büyük ölçüde bitkilerin yapraklarında gerçekleşir. Kloroplastlar güneş ışığından aldıkları enerjiyle havadaki karbondioksiti ve topraktaki suyu glikoza dönüştürür; bitki bu glikozu enerji ve büyüme için kullanır. Yan ürün olarak oksijen açığa çıkar."</p><p><i>Özet:</i> Fotosentezde bitkiler güneş ışığını kullanarak karbondioksit ve suyu enerji için glikoza dönüştürür ve oksijen açığa çıkarır.</p></div>
<h2>Yapay zekâ özetlerini sorumlu kullanmak</h2>
<p>Yapay zekâ araçları zaman kazandırabilir ama öğrenciler için gerçek riskler de taşır:</p>
<ul>
<li><b>Doğruluk:</b> yapay zekâ özetleri ince ayrıntıları kaçırabilir, fikirleri birleştirebilir ya da bilgileri yanlış aktarabilir. Önemli her şeyi kaynakla karşılaştır.</li>
<li><b>Akademik dürüstlük:</b> yapay zekânın yazdığı bir özeti kendi çalışman olarak teslim etmek okulunun kurallarını çiğneyebilir. Dersin politikasını oku, emin değilsen sor.</li>
<li><b>Kaynak gösterme:</b> aracı değil, özetlediğin orijinal kaynağı göster. Bazı kurumlar yapay zekâ kullandığını belirtmeni de ister.</li>
<li><b>Öğrenme:</b> özetlemenin tamamını yapay zekâ yaparsa seni hatırlatan adımı atlamış olursun.</li>
</ul>
<p>İyi bir orta yol: önce kendi özetini yaz, sonra neyi kaçırdığını görmek için onu bir yapay zekâ özetiyle karşılaştır - ya da hangi okumaları dikkatle çalışacağına karar vermek için yapay zekâ özetini kullan.</p>
<h2>Text Summary'nin yeri</h2>
<p>iPhone ya da iPad'de bir okuma metnini ya da yazdığın notları Text Summary'ye yapıştır ve "Summarize text" düğmesine dokun. Sonuç sana bir Summary paragrafı, ana noktayı veren bir Highlight ve birkaç Keywords verir - anladığını kontrol etmenin ya da tekrar kartları hazırlamanın hızlı bir yolu. Önceki sonuçlar tarihleriyle Summary Records'ta kalır, böylece bütün bir dönemin özetlerini kolayca yeniden bulursun. Uygulama olmadan hızlıca önemli cümleleri görmek için ücretsiz <a href="/tr/metin-ozetleme/">online metin özetleme</a> aracını dene.</p>""",
     faq=[
        ("Özetleyici kullanmak kopya sayılır mı?", "Bir metni anlamak için kullanmak genellikle sorun değildir; çıktısını kendi çalışman gibi teslim etmek ise çoğu zaman sorundur. Kararı okulunun kuralları verir, onları kontrol et."),
        ("Özetlediğim bir şeyi nasıl kaynak gösteririm?", "Orijinal yazarı ve eseri, istenen kaynak gösterme biçiminde, tıpkı bir parafrazda yaptığın gibi göster."),
        ("Özetlerden tekrar yapmanın en iyi yolu ne?", "Özetlerini yalnızca yeniden okumak yerine onlardan çıkardığın sorularla kendini test et ve tekrarları birkaç güne yay."),
        ("Ders özetlerim ne uzunlukta olmalı?", "Hızlıca gözden geçirebileceğin kadar kısa: her ders ya da bölüm için yaklaşık bir sayfa iyi bir hedeftir."),
     ],
     related=["lecture-notes", "summarize-without-plagiarism", "note-taking-methods"]),

dict(key="researchers", kind="k2", lang="tr", path="/tr/kimler-icin/arastirmacilar/", emoji="\U0001F9EA",
     title="Araştırmacılar İçin Özet: Literatür Taramasını Kolaylaştır",
     desc="Araştırmacılar makale elemek, literatür taraması ve okuma notları için özeti nasıl kullanır; yapay zekâ özeti nerede işe yarar, nerede yaramaz.",
     h1="Araştırmacılar için özet çıkarma",
     intro="Araştırma, hatırlayabileceğinden çok daha fazlasını okumak demektir. Tutarlı bir özetleme alışkanlığı bu okumaları literatür taramaları, proje önerileri ve makaleler için aranabilir, yeniden kullanılabilir bir kaynağa dönüştürür.",
     body="""<h2>Üç derinlikte özet</h2>
<p>Her makale aynı emeği hak etmez. Pek çok araştırmacı katmanlar hâlinde çalışır:</p>
<div class="table-scroll"><table>
<tr><th>Aşama</th><th>Özet</th><th>Amaç</th></tr>
<tr><td>Eleme</td><td>Bir ya da iki cümle</td><td>Makalenin ilgili olup olmadığına karar vermek</td></tr>
<tr><td>Okuma notları</td><td>Yapılandırılmış özet, 100-200 kelime</td><td>Soruyu, yöntemi, bulguları ve sınırlılıkları kaydetmek</td></tr>
<tr><td>Sentez</td><td>Makaleler arası tematik özetler</td><td>Bulguları karşılaştırmak, boşlukları görmek, argüman kurmak</td></tr>
</table></div>
<h2>Her makale için yapılandırılmış bir not</h2>
<ol class="checks">
<li>Tam künye ve DOI gibi kalıcı bir tanımlayıcı.</li>
<li>Araştırma sorusu ya da amacı.</li>
<li>Tasarım, örneklem ve ortam.</li>
<li>Önemli sayılar birebir aktarılarak ana bulgular.</li>
<li>Yazarların vardığı sonuçlar.</li>
<li>Sınırlılıklar - onlarınkiler ve seninkiler.</li>
<li>Projenle ilişkisi, tek satırda.</li>
<li>Sonradan bulmak için anahtar kelimeler ya da etiketler.</li>
</ol>
<p>Son iki madde çoğu insanın atladığı ve atladığına en sık pişman olduğu maddelerdir. Ayrıntılı bir anlatım için <a href="/tr/ozetle/bilimsel-makale/">bilimsel makale nasıl özetlenir</a> rehberine bak.</p>
<h2>Özetlerden senteze</h2>
<p>Literatür taraması bir özetler listesi değildir. Pek çok makale hakkında notun olduğunda onları temaya, yönteme ya da bulguya göre grupla ve her grubun özetini yaz: çalışmalar nerede örtüşüyor, nerede çelişiyor ve neden farklı olabilirler (örneklem, ölçümler, ortam). Tek tek özetlerin ham maddedir; sentez ise senin katkındır.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (üç çalışmadan uydurma bulgular):</i> "A çalışması, bir okuma uygulamasının 9 yaşındaki çocuklarda 8 hafta içinde kelime dağarcığını geliştirdiğini buldu. B çalışması 12 yaşındakilerde 4 hafta boyunca bir fark bulmadı. Yetişkinlerle yapılan C çalışması ise yalnızca uygulamayı her gün kullanan katılımcılarda kazanım buldu."</p><p><i>Sentez özeti:</i> Okuma uygulamalarına dair kanıtlar karışık: kazanımlar daha küçük çocuklarda, daha uzun kullanımda ya da günlük pratikte görülüyor; bu da yaşın ve maruz kalma süresinin uygulamanın kendisinden daha önemli olabileceğini düşündürüyor.</p></div>
<h2>Yapay zekâ özetleri nerede işe yarar, nerede yaramaz</h2>
<p><b>Faydalı:</b> büyük arama sonuçlarını önceliklendirmek, kendi alanın dışındaki bir makalenin özünü kavramak, sonra düzelteceğin ilk taslak bir not hazırlamak, etiketleme için anahtar kelime çıkarmak.</p>
<p><b>Riskli:</b> kesin sayıları aktarmak, bulguyu spekülasyondan ayırmak, yöntemsel çekinceleri yakalamak ve ince bir niteleyicinin anlamı değiştirdiği her durum. Yapay zekâ özetleri makalenin söylemediği şeyleri de kendinden emin biçimde ifade edebilir. Bir makaleyi asla yalnızca bir özete dayanarak kaynak gösterme.</p>
<p>Kurumunun, fon sağlayıcının ve hedef dergilerinin yapay zekâ kullanımına ilişkin politikalarını kontrol et; yayımlanmamış, gizli ya da katılımcılara ait verileri harici araçlara yapıştırma.</p>
<h2>Özetleri bulunabilir tutmak</h2>
<p>Bulamadığın bir özet boşa harcanmış emektir. Her notu kaynağıyla birlikte, ideal olarak bir kaynak yönetim programında ya da tek bir aranabilir not sisteminde sakla ve temalar, yöntemler ve örneklem grupları için tutarlı etiketler kullan. Makaleyi okuduğun tarihi ve tamamını mı okuduğunu yoksa yalnızca elediğini mi ekle. Aylar sonra bir konuya döndüğünde bu bilgiler hangi özetlere güvenebileceğini ve hangileri için makaleye yeniden bakman gerektiğini anında söyler.</p>
<h2>Text Summary'nin yeri</h2>
<p>Telefonunda ya da tabletinde hızlı bir ilk geçiş için bir abstract'ı, tartışma bölümünü ya da kendi notlarını Text Summary'ye yapıştır. Bir Summary, merkezî noktayı veren bir Highlight ve kaynak yönetim programında etikete dönüşebilecek Keywords alırsın. Summary Records her sonucu tarihiyle saklar. Bunları eleme yardımcısı olarak gör ve yazına girmeden önce her şeyi makaleyle doğrula.</p>""",
     faq=[
        ("Okuma notlarım ne kadar ayrıntılı olmalı?", "Ana bulgusunu doğru biçimde kaynak göstermek için makaleyi yeniden açman gerekmeyecek kadar ayrıntılı - genellikle sabit bir yapıda 100-200 kelime."),
        ("Yapay zekâ özetleri makaleyi okumanın yerini tutabilir mi?", "Kaynak göstereceğin ya da üzerine bir şey inşa edeceğin hiçbir şey için hayır. Yalnızca eleme ve yön bulma için faydalıdırlar."),
        ("Literatür taraması için özetleri nasıl düzenlemeliyim?", "Her birini temalar ve yöntemlerle etiketle, sonra makaleleri tek tek anlatmak yerine bulguları karşılaştırmak için grupla."),
     ],
     related=["research-paper", "how-to-write-an-abstract", "check-ai-summaries"]),

dict(key="professionals", kind="k2", lang="tr", path="/tr/kimler-icin/profesyoneller/", emoji="\U0001F4BC",
     title="İş Hayatında Özet: Raporlar, E-postalar ve Toplantılar",
     desc="Profesyoneller iş yerinde zaman kazanmak için özeti nasıl kullanır: yöneticiyi bilgilendirmek, toplantı özeti, raporları sindirmek ve okunan e-postalar yazmak.",
     h1="Profesyoneller için özet çıkarma",
     intro="İş yerinde neyin önemli olduğunu net söyleyebilen kişi herkesin zamanını kurtarır. Özetler raporları ve yazışmaları daha hızlı sindirmene yardım eder; kendi güncellemelerini ve e-postalarını da başkalarının harekete geçmesi için çok daha kolay hâle getirir.",
     body="""<h2>İş yerinde özetlemenin karşılığını aldığın yerler</h2>
<ul>
<li><b>Yukarıya bilgi vermek:</b> yöneticiler ve müşteriler önce özü ister. Üç satırlık bir özet çoğu zaman uzun belgenin okunup okunmayacağını belirler.</li>
<li><b>Toplantılar:</b> kararların ve görevlerin net bir özeti toplantıların tekrarlanmasını önler. Bkz. <a href="/tr/ozetle/toplanti-notlari/">toplantı notlarını özetlemek</a>.</li>
<li><b>E-posta:</b> yeni katılan bir iş arkadaşı için uzun bir yazışmayı özetlemek ona yarım saat kazandırır. Bkz. <a href="/tr/ozetle/e-posta/">e-postaları özetlemek</a>.</li>
<li><b>Raporlar ve araştırma:</b> 40 sayfalık bir sektör raporunu ekibinin okuyacağı yarım sayfaya dönüştürmek.</li>
<li><b>Devir teslim:</b> bir projenin durumunu anlatan özet, izne çıkmadan önce bırakabileceğin en değerli belgedir.</li>
</ul>
<h2>Özle başla</h2>
<p>Pek çok profesyonel yazım rehberi sonucu ya da isteği en başa koymayı önerir - buna bazen BLUF, yani "bottom line up front" (önce sonuç) denir. Karşılaştır:</p>
<div class="table-scroll"><table>
<tr><th>Gömülü</th><th>Önce sonuç</th></tr>
<tr><td>"Tüm bölgelerin 2. çeyrek verilerini analiz etmemizin ve satış sorumlularıyla yaptığımız birkaç görüşmenin ardından bazı eğilimler tespit ettik..."</td><td>"Öneri: etkinlik bütçesinin %15'ini online kampanyalara kaydıralım. 2. çeyrek verileri online gelen potansiyel müşterilerin daha düşük maliyetle iki kat daha sık dönüştüğünü gösteriyor."</td></tr>
</table></div>
<h2>Her iş özeti için hızlı bir yapı</h2>
<ol class="checks">
<li><b>Öz:</b> sonuç, gereken karar ya da istek.</li>
<li><b>Neden:</b> bunu destekleyen iki üç temel bilgi.</li>
<li><b>Sırada ne var:</b> görevler, sorumlular, tarihler.</li>
<li><b>Daha fazlası nerede:</b> ayrıntılar için bağlantı ya da ek.</li>
</ol>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma durum güncellemesi):</i> "Bu hafta yeni ödeme ekranının Android testlerini bitirdik ve iki küçük yerleşim sorunu bulduk, ikisi de düzeltildi. iOS testleri çarşamba başladı ve yaklaşık yarısı tamamlandı. Ödeme sağlayıcısı, test ortamının pazartesi bakımda olacağını teyit etti; bu yüzden son test turunu salıya aldık."</p><p><i>Özet:</i> Ödeme ekranı planlandığı gibi ilerliyor: Android testleri bitti ve sorunlar düzeltildi, iOS'un yarısı tamam; ödeme sağlayıcısının bakımı nedeniyle son test pazartesiden salıya kaydı.</p></div>
<h2>Okunan özetler için ipuçları</h2>
<ul>
<li>Tek bir okuyucu için yaz. Bu kişinin neye karar vermesi ya da ne yapması gerekiyor?</li>
<li>Sayıları çıplak değil, bağlamıyla ver ("geçen çeyreğe göre %12 arttı").</li>
<li>Okuyucunun bilmediği jargonu çıkar.</li>
<li>Tek ekrana sığdır.</li>
</ul>
<h2>İş yerinde yapay zekâ özetleri</h2>
<p>Yapay zekâ sana bir özetin hızlı ilk taslağını verebilir ama gönderdiğin şeyden hâlâ sen sorumlusun. Rakamları, isimleri ve verilen sözleri kaynakla karşılaştır; hangi belgelerin harici araçlara yapıştırılabileceği konusunda kurumunun politikasına uy - müşteri verileri, kişisel veriler ve gizli bilgiler çoğu zaman yapıştırılamaz.</p>
<h2>Sunumlarda özet</h2>
<p>Aynı ilke slaytlar için de geçerlidir. Sonucu ve öneriyi belirten tek bir slaytla aç, kalan slaytları kanıt olarak kullan. Üst düzey birinin yalnızca beş dakikası varsa o ilk slayt sunumunun tamamıdır - tek başına ayakta durabildiğinden emin ol ve kararların ve sonraki adımların kısa bir özetiyle bitir.</p>
<h2>Text Summary'nin yeri</h2>
<p>Toplantıların arasında bitirmen gereken uzun bir makale, rapor bölümü ya da bülten olduğunda onu iPhone ya da iPad'inde Text Summary'ye yapıştır. Summary, Highlight ve Keywords sana saniyeler içinde özü verir, sesli okuma düğmesi yoldayken dinlemeni sağlar ve Summary Records önceki sonuçları tarihleriyle saklar. Paylaşmadan önce sonucu kendi cümlelerinle düzenle.</p>""",
     faq=[
        ("BLUF ne demek?", "Bottom line up front, yani önce sonuç: sonuçla, öneriyle ya da istekle başla, destekleyici ayrıntıları sonra ver."),
        ("Yöneticim için hazırladığım özet ne uzunlukta olmalı?", "İdeal olarak bir dakikadan kısa sürede okunabilmeli - tam belgeye bağlantı içeren birkaç satır ya da madde."),
        ("Şirket belgelerini yapay zekâ araçlarına yapıştırabilir miyim?", "Yalnızca kurumunun politikası izin veriyorsa. Emin değilsen sor ve gizli ayrıntıları çıkar."),
     ],
     related=["report", "email", "meeting-notes"]),

dict(key="writers", kind="k2", lang="tr", path="/tr/kimler-icin/yazarlar/", emoji="\U0001F58B️",
     title="Yazarlar İçin Özet: Sinopsis, Arka Kapak Yazısı ve Araştırma",
     desc="Yazarlar ve blog yazarları özeti nasıl kullanır: tek cümlelik tanıtım, sinopsis, arka kapak yazısı, meta açıklama, araştırma notları ve taslağı kontrol etmek.",
     h1="Yazarlar için özet çıkarma",
     intro="Yazarlar sürekli özetler: bir hikâyeyi sunarken, araştırmayı yoğunlaştırırken, arka kapak yazısı ya da meta açıklama yazarken veya bir taslağın gerçekten derdini anlatıp anlatmadığını kontrol ederken. Her biri biraz farklı bir özet türü ister.",
     body="""<h2>Yazarların ihtiyaç duyduğu özetler</h2>
<div class="table-scroll"><table>
<tr><th>Tür</th><th>Tipik uzunluk</th><th>Amaç</th></tr>
<tr><td>Logline ya da tek cümlelik tanıtım</td><td>Tek cümle</td><td>Eserin neyle ilgili olduğunu ve neden ilginç olduğunu söylemek</td></tr>
<tr><td>Sinopsis</td><td>Bir roman için çoğu zaman bir iki sayfa, ama her ajansın ya da yayınevinin yönergelerine uy</td><td>Sonu dahil hikâyenin tamamını göstermek</td></tr>
<tr><td>Arka kapak yazısı</td><td>Kabaca 100-200 kelime</td><td>Sonu açık etmeden okuru yakalamak</td></tr>
<tr><td>Makale spotu</td><td>Bir ya da iki cümle</td><td>Okura yazıdan ne alacağını söylemek</td></tr>
<tr><td>Meta açıklama</td><td>Yaklaşık 150-160 karakter</td><td>Bir web sayfasını arama sonuçları için özetlemek</td></tr>
</table></div>
<p>Sinopsis ile arka kapak yazısı arasındaki farka dikkat et: sinopsis sonu dahil her şeyi açıklar; arka kapak yazısı ise temel fikri satar ve çözümü saklar.</p>
<h2>Kendi taslağını özetle</h2>
<p>En iyi revizyon testlerinden biri, taslağının kısa bir özetini <b>ona bakmadan</b> yazmaktır. Zorlanıyorsan metnin henüz net bir merkezi olmayabilir. Sonra özeti taslakla karşılaştır: her bölüm az önce yazdığın noktaya hizmet etmeli. Hizmet etmeyen bölümler çıkarılmaya adaydır.</p>
<p>Bir başka faydalı test de taslağını bir özetleyiciden geçirip ne çıktığına bakmaktır. Highlight ya da önemli cümleler senin metninin konusu olduğunu düşündüğün şey değilse okurlar da derdini kaçırabilir.</p>
<h2>Araştırma için özetler</h2>
<ol class="checks">
<li>Okurken her kaynağı tam künyesiyle birlikte kendi cümlelerinle özetle.</li>
<li>Birebir alıntıları açıkça işaretle ki sonradan onları kendi parafrazınla asla karıştırma.</li>
<li>Sayfa numaralarını ya da URL'leri ve erişim tarihini not et.</li>
<li>Kaynağın metnine nasıl oturduğuna dair tek satır yaz.</li>
</ol>
<p>Alıntıları ve özetleri baştan ayrı tutmak istemeden intihal yapmaktan kaçınmanın en kolay yoludur. Bkz. <a href="/tr/rehber/intihalsiz-ozet-yazma/">intihal yapmadan özet yazma</a>.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma hikâye fikri):</i> "Büyükbabası öldükten sonra bir ses mühendisi onun eski ses kaseti koleksiyonunu miras alır ve kasetlerden birinde, elli yıl önce kasabanın değirmenini yok eden yangın hakkında bir konuşma olduğunu keşfeder - herkese bir kaza olduğu söylenen bir yangın."</p><p><i>Tek cümlelik tanıtım:</i> Bir ses mühendisi, rahmetli büyükbabasının koleksiyonunda kasabasının ünlü değirmen yangınının bir kaza olmadığını düşündüren bir kaset bulur.</p></div>
<h2>Sıkı özetler için ipuçları</h2>
<ul>
<li>Somut isimler ve etken fiiller kullan; önce sıfatları at.</li>
<li>Merkezî çatışmayı ya da soruyu adlandır.</li>
<li>Tanıtım metinlerinde neyin tehlikede olduğunu söyle.</li>
<li>Say: kesin bir sınır olduğunda bir <a href="/tr/kelime-sayaci/">kelime ve karakter sayacı</a> kullan.</li>
</ul>
<h2>Röportajları ve kaynakları özetlemek</h2>
<p>Bir röportajdan sonra, aklındayken kısa bir özet yaz: kişinin söylediği en önemli üç şey, doğrulaman gereken bilgiler ve zaman damgalarıyla en iyi doğrudan alıntılar. Hangi satırların alıntı, hangilerinin senin parafrazın olduğunu açıkça işaretle. Bu, taslak yazmayı hızlandırır ve seni sonradan birinin sözlerini yanlış aktarmaktan korur.</p>
<h2>Text Summary'nin yeri</h2>
<p>Bir taslağı, röportaj dökümünü ya da araştırma notlarını iPhone ya da iPad'de Text Summary'ye yapıştırıp bir Summary, Highlight ve Keywords gör. Highlight, ana fikrinin okura ulaşıp ulaşmadığına dair pratik bir sağlama yöntemidir; Keywords ise etiket ya da arama terimi önerebilir. Onu bir hayalet yazar olarak değil, bir ayna olarak kullan - tanıtım ve arka kapak yazın yine senin sesini taşımalı.</p>""",
     faq=[
        ("Sinopsis ile arka kapak yazısı arasındaki fark ne?", "Sinopsis, genellikle ajanslar ya da editörler için sonu dahil hikâyenin tamamını özetler. Arka kapak yazısı ise sonu açık etmeden okuru yakalayan tanıtım metnidir."),
        ("Meta açıklama ne uzunlukta olmalı?", "Arama motorları genellikle 150-160 karakter civarını gösterir; bu yüzden bu aralıkta eksiksiz bir özet hedefle."),
        ("Özetlemek düzeltme yapmama nasıl yardım eder?", "Taslağını bir iki cümlede özetleyemiyorsan odağı belirsiz olabilir; özete hizmet etmeyen bölümler çoğu zaman çıkarılabilir."),
     ],
     related=["tldr-meaning", "summary-vs-paraphrase", "how-to-find-keywords"]),

dict(key="teachers", kind="k2", lang="tr", path="/tr/kimler-icin/ogretmenler/", emoji="\U0001F34E",
     title="Özet Yazmayı Öğretmek: Öğretmenler İçin Etkinlik ve İpuçları",
     desc="Özet yazmayı öğretmek: sınıf etkinlikleri, basit bir değerlendirme ölçütü, farklı seviyeler için destekler ve yapay zekâ özetleyicileri hakkında konuşmak.",
     h1="Öğretmenler için özet çıkarma",
     intro="Özetlemek temel bir okuma ve yazma becerisidir ve öğrencilerin çoğu zaman sandığından zor bulduğu bir beceridir. Bu fikirler onu adım adım öğretmene ve öğrencilerle yapay zekâ özetleyicileri hakkında dürüstçe konuşmana yardım eder.",
     body="""<h2>Öğrenciler özette neden zorlanır</h2>
<p>Öğrenciler çoğu zaman cümleleri kopyalar, her ayrıntıyı ekler, kendi görüşlerini katar ya da ana fikri tamamen kaçırır. Bunun altında iki beceri yatar: <b>neyin önemli olduğunu belirlemek</b> ve <b>onu yeni kelimelerle yeniden ifade etmek</b>. Bunları ayrı ayrı öğretmek işe yarar.</p>
<h2>Sınıf etkinlikleri</h2>
<ol class="checks">
<li><b>Başlık at:</b> öğrenciler bir paragraf için en fazla sekiz kelimelik bir başlık yazar. Bu onları ana fikri bulmaya zorlar.</li>
<li><b>Küçülen özet:</b> bir metni 50, sonra 25, sonra 10 kelimede özetle. Her adımda neyin atıldığını tartışın.</li>
<li><b>Tut, at, birleştir:</b> öğrencilere bir paragraf ver ve cümleleri temel, destekleyici ya da atılabilir olarak işaretlemelerini iste.</li>
<li><b>Biri-İstedi-Ama-Bu yüzden-Sonra:</b> küçük öğrencileri karakter, amaç, sorun, çözüm ve sonuç üzerinden yürüten, anlatı metinleri için klasik bir çerçeve.</li>
<li><b>Metni sakla:</b> öğrenciler okur, kitabı kapatır ve hatırladıklarını yazar, sonra kontrol edip düzeltir.</li>
<li><b>Özetleri karşılaştır:</b> aynı metnin iki üç özetini göster ve öğrencilerin hangisinin en iyi olduğunu ve nedenini değerlendirmesini sağla.</li>
</ol>
<h2>Basit bir değerlendirme ölçütü</h2>
<div class="table-scroll"><table>
<tr><th>Ölçüt</th><th>Güçlü bir özet</th></tr>
<tr><td>Ana fikir</td><td>Merkezî noktayı doğru ve erken ifade eder</td></tr>
<tr><td>Temel destek</td><td>Küçük ayrıntıları değil, önemli noktaları içerir</td></tr>
<tr><td>Kendi cümleleri</td><td>Yeniden ifade edilmiştir; her alıntı işaretlenmiş ve kaynağı gösterilmiştir</td></tr>
<tr><td>Tarafsızlık</td><td>Kişisel görüş yoktur; fikirler yazara atfedilir</td></tr>
<tr><td>Öz olma</td><td>Uzunluk sınırı içindedir, tekrar yoktur</td></tr>
</table></div>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma sınıf metni):</i> "Arılar pek çok ürün için önemlidir. Nektar toplamak için çiçekten çiçeğe giderken bitkilerin meyve ve tohum oluşturmak için ihtiyaç duyduğu poleni taşırlar. Arıların sayısı azaldığında çiftçilerin hasadı küçülebilir."</p><p><i>Örnek öğrenci özeti:</i> Arılar çiçekler arasında polen taşıyarak ürünlerin büyümesine yardım eder; bu yüzden arı sayısının azalması daha küçük hasat anlamına gelebilir.</p></div>
<h2>Yapay zekâ özetleyicileri hakkında konuşmak</h2>
<p>Öğrenciler, dersinde izin verilsin ya da verilmesin, yapay zekâ özetleyicileriyle karşılaşacak. Faydalı konuşmalar şunları içerir:</p>
<ul>
<li><b>Kuralı her görev için açıkça belirt:</b> serbest, belirtmek şartıyla serbest ya da yasak.</li>
<li><b>Yapay zekâ çıktısını birlikte eleştirin.</b> Öğrencilerin bir yapay zekâ özetini kaynakla karşılaştırıp neyin eksik, çarpıtılmış ya da eklenmiş olduğunu bulmalarını sağla. Bu, özetin gerektirdiği muhakemeyi tam olarak geliştirir.</li>
<li><b>Ürünün yanında süreci de değerlendir</b> - açıklamalar, taslaklar ve öz değerlendirmeler anlamayı gösterir.</li>
<li><b>Kaynak göstermeyi konuşun:</b> hangi araç yardım etmiş olursa olsun kaynak her zaman orijinal yazardır.</li>
</ul>
<h2>Farklılaştırma</h2>
<p>Daha küçük ya da kendine daha az güvenen okurlar için cümle başlatıcılar ("Metin temel olarak ... hakkındadır", "Yazar ... olduğunu açıklıyor") ve yapısı net, daha kısa metinler sağla. İleri düzey öğrenciler için karşı argümanlar içeren tartışmacı metinler kullan ya da belirli uzunlukta özetler iste.</p>
<h2>Özetlere geri bildirim vermek</h2>
<p>Odaklı geri bildirim her hatayı işaretlemekten daha iyi çalışır. Öğrencilerden ana fikir cümlelerinin altını çizmelerini iste ve önce onu kontrol et; o yanlışsa geri kalanı da yanlış olacaktır. Sonra kopyalanmış ifadeleri ve araya sızmış görüşleri işaretle. Öğrencilerin tek bir özeti senin geri bildiriminle düzeltmesi, birkaç yeni özet yazmasından daha öğreticidir.</p>
<h2>Text Summary'nin yeri</h2>
<p>iPhone ya da iPad'de Text Summary yapıştırılan herhangi bir metinden bir Summary, Highlight ve Keywords üretir. Bu üç parçalı sonuç sınıfta faydalı bir tartışma başlatıcı olabilir: Highlight öğrencilerinin bulduğu ana fikirle örtüşüyor mu? Keywords doğru kelimeler mi? Karşılaştırma ve tartışma için kullanıldığında beceriyi ikame etmez, destekler. Öğrencilerin yapay zekâ araçlarını kullanımı konusunda okulunun politikalarına uy.</p>""",
     faq=[
        ("Öğrenciler kaç yaşında özetlemeyi öğrenebilir?", "Basit yeniden anlatım erken başlar; bilgilendirici metinlerin yapılandırılmış özetlenmesi çoğu zaman ilkokulun son yıllarında öğretilir ve ortaokul ile lisede geliştirilir."),
        ("Öğrencilerin cümle kopyalamasını nasıl önlerim?", "Özetleri metin gizliyken yazmalarını, ardından doğruluğu kontrol etmelerini sağla."),
        ("Öğrencilerin yapay zekâ özetleyicileri kullanmasına izin verilmeli mi?", "Bu, okulunun politikasına ve öğrenme hedeflerine bağlı. Her görev için açık olmak genel bir yasaktan daha etkilidir."),
     ],
     related=["how-to-write-a-summary", "check-ai-summaries", "students"]),

dict(key="language-learners", kind="k2", lang="tr", path="/tr/kimler-icin/dil-ogrenenler/", emoji="\U0001F30D",
     title="Dil Öğrenenler İçin Özet: Daha İyi Oku ve Yaz",
     desc="Dil öğrenenler uzun metinleri okumak, kelime dağarcığı geliştirmek ve İngilizce yazma pratiği için özeti nasıl kullanır: seviyeye göre ipuçları ve kalıplar.",
     h1="Dil öğrenenler için özet çıkarma",
     intro="Bir dil öğrenirken özetlemek güçlü bir alıştırmadır: okuduğunu anlamayı, kelime bilgisini ve yazmayı tek bir görevde birleştirir. Ayrıca pek çok dil sınavında sık karşılaşılan bir soru türüdür.",
     body="""<h2>Özetlemek öğrenmene neden yardım eder</h2>
<ul>
<li><b>Anlama:</b> anlamadığın şeyi özetleyemezsin; bu yüzden boşlukların nerede olduğunu sana dürüstçe gösterir.</li>
<li><b>Kelime bilgisi:</b> fikirleri yeniden ifade etmek seni eş anlamlılar ve yeni yapılar kullanmaya zorlar.</li>
<li><b>Yazma:</b> özet, net bir modeli - orijinal metni - olan kısa ve odaklı bir yazma pratiğidir.</li>
<li><b>Sınavlar:</b> pek çok dil sınavı ve üniversite giriş sınavı özet ya da okuma-yazmayı birleştiren görevler içerir.</li>
</ul>
<h2>Dil öğrenenler için bir yöntem</h2>
<ol class="checks">
<li><b>Doğru metni seç.</b> Seviyenin biraz üstünde, iki kez okuyabileceğin kadar kısa.</li>
<li><b>İlk okuma: yalnızca genel anlam.</b> Sözlük kullanma. Metin ne hakkında?</li>
<li><b>İkinci okuma: ayrıntılar.</b> Yalnızca ana noktaları anlamak için gereken kelimelere bak.</li>
<li><b>Ana fikri bul</b> ve onu basit tek bir cümleyle yaz.</li>
<li><b>Özeti</b> metin kapalıyken, emin olduğun cümlelerle yaz.</li>
<li><b>Karşılaştır ve düzelt.</b> Anlamı metinle, dilbilgisini bir öğretmen, çalışma arkadaşı ya da kaynakla kontrol et.</li>
<li><b>Bir kelime listesi tut</b>; kullandığın yeni kelimeleri ve ifadeleri ekle.</li>
</ol>
<h2>İngilizce özetler için kullanışlı kalıplar</h2>
<div class="table-scroll"><table>
<tr><th>Amaç</th><th>Kalıplar</th></tr>
<tr><td>Metni tanıtmak</td><td>The article / text is about... ; In this essay, the author...</td></tr>
<tr><td>Fikirleri aktarmak</td><td>The author argues / explains / suggests / points out that...</td></tr>
<tr><td>Nokta eklemek</td><td>She also notes that... ; In addition, ...</td></tr>
<tr><td>Karşıtlık</td><td>However, ... ; On the other hand, ...</td></tr>
<tr><td>Sonuca bağlamak</td><td>The author concludes that... ; Overall, the text shows...</td></tr>
</table></div>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma metin):</i> "Pek çok insan yetişkinken dil öğrenmenin neredeyse imkânsız olduğunu düşünür. Aslında yetişkinler, stratejiler kullanabildikleri ve bilinçli olarak çalışabildikleri için başlangıçta dilbilgisini ve kelimeleri çoğu zaman çocuklardan daha hızlı öğrenir. Çocukların uzun vadedeki avantajı ise daha çok telaffuzdadır."</p><p><i>Özet:</i> Metin, yetişkinlerin dilleri iyi öğrenebildiğini ve başlangıçta çoğu zaman çocuklardan daha hızlı ilerlediğini, ancak çocukların uzun vadede genellikle daha iyi bir telaffuz geliştirdiğini açıklıyor.</p></div>
<h2>Seviyeye göre ipuçları</h2>
<p><b>Başlangıç:</b> çok kısa metinleri iki üç basit cümleyle özetle. Bu aşamada metinden bazı kelimeleri kullanmak sorun değil.</p>
<p><b>Orta:</b> fikirlerin çoğunu başka sözlerle ifade etmeyi, bağlaçlar kullanmayı ve bir kelime sınırına uymayı hedefle.</p>
<p><b>İleri:</b> tartışmacı metinleri tarafsız aktarma fiilleriyle ve kişisel görüş katmadan doğru biçimde özetle.</p>
<h2>Dil öğrenenlerin sık yaptığı hatalar</h2>
<ul>
<li>Anlamı düşünmek yerine kafanda kelime kelime çeviri yapmak.</li>
<li>Doğru göründükleri için uzun ifadeleri kopyalamak; bu, gerçekte neyi anladığını gizler.</li>
<li>"I think" ile görüş eklemek; bir özette bu olmamalı.</li>
<li>Bağlaçları unutmak; özet bir liste gibi okunur.</li>
<li>Çok fazla yazmak: ana noktaları seç, sonra dur ve dilbilgini kontrol et.</li>
</ul>
<h2>Uygulamayı sağlama aracı olarak kullanmak</h2>
<p>Text Summary uygulamasının arayüzü İngilizcedir. Kendi İngilizce özetini yazdıktan sonra orijinal İngilizce metni uygulamaya yapıştırıp kendi sürümünü onun Summary, Highlight ve Keywords çıktısıyla karşılaştırabilirsin. Aynı ana noktayı buldun mu? Keywords öğrenmen gereken kelimeleri içeriyor mu? Sesli okuma düğmesi özeti dinlemeni de sağlar; bu da dinleme ve telaffuza yardım eder. Önce kendi özetini yaz - öğrenme orada gerçekleşir.</p>""",
     faq=[
        ("Ana dilimde mi yoksa İngilizce mi özetlemeliyim?", "Dil pratiği için öğrendiğin dilde yaz. İngilizce bir metni Türkçe özetlemek anlayıp anlamadığını kontrol etmeye yardım edebilir ama bu farklı bir beceridir."),
        ("Orijinal metinden kelime kopyalayabilir miyim?", "Başlangıç seviyesinde biraz kopyalamak sorun değil. İlerledikçe yeniden ifade etmeye çalış ve yalnızca basit bir eş anlamlısı olmayan temel terimleri koru."),
        ("Ne sıklıkla özet alıştırması yapmalıyım?", "Haftada birkaç kez yazılan kısa bir özet, beceriyi tek bir uzun oturumdan daha hızlı geliştirir."),
     ],
     related=["summary-vs-paraphrase", "how-to-write-a-summary", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k3: guides
PAGES += [
dict(key="how-to-write-a-summary", kind="k3", lang="tr", path="/tr/rehber/ozet-nasil-yazilir/", emoji="\U0001F9ED",
     title="Özet Nasıl Yazılır: Örnekli 7 Adım",
     desc="Özet nasıl yazılır? Yedi net adım: ana fikri bulmak için oku, önemli noktaları belirle, kendi cümlelerinle yaz ve kontrol et. Örnek ve sık yapılan hatalarla.",
     h1="Özet nasıl yazılır",
     intro="Özet, bir metnin ana fikrinin ve önemli noktalarının kendi cümlelerinle yapılmış kısa ve doğru bir yeniden anlatımıdır. Aşağıdaki yöntem bir haberden ders kitabı bölümüne kadar neredeyse her metin için işe yarar.",
     body="""<h2>İyi bir özeti iyi yapan nedir</h2>
<p>İyi bir özet <b>doğrudur</b> (anlamı değiştirmez), <b>eksiksizdir</b> (ana fikri ve temel destekleyici noktaları kapsar), <b>özlüdür</b> (örnek, tekrar ya da küçük ayrıntı içermez), <b>tarafsızdır</b> (senin görüşlerini içermez) ve <b>kendi cümlelerinle</b> yazılmıştır. Orijinali okumamış biri için de anlamlı olmalıdır.</p>
<h2>Yedi adım</h2>
<ol class="checks">
<li><b>Amacını ve sınırını bil.</b> Özet kimin için ve ne uzunlukta olabilir?</li>
<li><b>Metnin tamamını bir kez oku</b> ve onu bir bütün olarak anla. Henüz not alma.</li>
<li><b>Ana fikri bul.</b> Kendine sor: yazarın anlamamı istediği tek şey ne? Bunu tek cümleyle yaz.</li>
<li><b>Önemli noktaları belirle.</b> Yeniden oku ve ana fikri destekleyen düşünceleri işaretle - genellikle her bölüm ya da paragraf grubu için bir tane.</li>
<li><b>Bakmadan yaz.</b> Metni kapat ve ana fikri, ardından önemli noktaları kendi cümlelerinle yaz. Bu kopyalamayı önler.</li>
<li><b>Uzunluk ve akış için gözden geçir.</b> Gerekli olmayan her şeyi çıkar, ilişkili noktaları birleştir ve bağlaçlar ekle.</li>
<li><b>Kaynakla karşılaştır.</b> Her ifade doğru mu? Metinde olmayan bir şey ekledin mi? Birebir ifadeler tırnak içinde ve kaynağı gösterilmiş mi?</li>
</ol>
<h2>Özete nasıl başlanır</h2>
<p>Akademik ya da resmî özetlerde yaygın bir açılış cümlesi yazarı, başlığı ve ana fikri belirtir:</p>
<ul>
<li>"Yazar, <i>Başlık</i> adlı eserinde ... olduğunu savunuyor."</li>
<li>"Yazarın <i>Başlık</i> (yıl) adlı makalesi ... nasıl olduğunu açıklıyor."</li>
<li>"Kurumun bu raporu ... olduğunu ortaya koyuyor."</li>
</ul>
<p>Notlarda ya da gayriresmî özetlerde doğrudan ana fikirle başla.</p>
<h2>Neleri dışarıda bırakmalı</h2>
<div class="table-scroll"><table>
<tr><th>Genellikle çıkarılanlar</th><th>Neden</th></tr>
<tr><td>Örnekler, hikâyeler, anekdotlar</td><td>Bir noktayı somutlaştırırlar; sen noktayı tut</td></tr>
<tr><td>Tekrarlar</td><td>Yazar aynı şeyi birkaç farklı biçimde söyleyebilir</td></tr>
<tr><td>Ayrıntılı istatistikler</td><td>Yalnızca bulguyu taşıyan sayıyı tut</td></tr>
<tr><td>Uzun alıntılar</td><td>Kendi cümlelerinle anlat; yalnızca başka türlü söylenemeyecek olanı alıntıla</td></tr>
<tr><td>Senin görüşün</td><td>Özete değil, bir yanıt ya da değerlendirme yazısına aittir</td></tr>
</table></div>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma pasaj):</i> "Kütüphaneler artık yalnızca kitap ödünç alınan yerler değil. Birçoğu alet ödünç veriyor, ücretsiz internet erişimi sunuyor ve iş başvurusundan kodlamaya kadar her konuda kurslar düzenliyor. Evinde bilgisayarı olmayan insanlar için kütüphane, online formları doldurabilecekleri ya da iş arayabilecekleri tek yer olabilir. Hizmetler internete taşındıkça bu roller önemini yitirmiyor, aksine artırıyor."</p><p><i>Özet:</i> Kütüphaneler kitap ödünç vermenin ötesine geçerek internet erişimi, kurslar ve başka hizmetler sunuyor; hizmetler internete taşındıkça bunlar evinde bilgisayarı olmayanlar için giderek daha hayati hâle geliyor.</p></div>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Metni paragraf paragraf izleyip kısaltılmış bir kopya üretmek.</li>
<li>Orijinal cümlelerde birkaç kelimeyi değiştirmek (kaynağa fazla yakın).</li>
<li>Metin bir hikâyeyle açıldığı için ana fikri kaçırmak.</li>
<li>Yorum, yargı ya da metin dışı bilgi eklemek.</li>
<li>Kelime sınırını göz ardı etmek.</li>
</ul>
<h2>Yardımcı olabilecek araçlar</h2>
<p>Bir kelime sayacı sınıra uymana yardım eder; ücretsiz <a href="/tr/metin-ozetleme/">online metin özetleme</a> aracımız da hangi cümlelerin en çok bilgi taşıdığını gösterir - 4. adım için faydalı bir harita. iPhone ya da iPad'de yepyeni bir yapay zekâ taslağı için Text Summary bir Summary, Highlight ve Keywords verir; onu kendi özetinle karşılaştır ve kaynakla kontrol et. Özet bir ders içinse okulunun yapay zekâ araçlarıyla ilgili kurallarına uy.</p>""",
     faq=[
        ("Bir metnin ana fikrini nasıl bulurum?", "Başlığa, girişe ve sonuca bak ve her paragrafın neyi desteklediğini sor. Onu tek cümleyle ifade etmeye çalış."),
        ("Özette alıntı olabilir mi?", "Gerçekten gerekli ve kaynağı gösterilmişse kısa bir alıntı sorun değil; ama özetin büyük kısmı kendi cümlelerinle olmalı."),
        ("Özetin bir sonuç bölümü olmalı mı?", "Yazarın vardığı sonucu içermeli. Senin yazacağın ayrı bir sonuç paragrafına ihtiyacı yok."),
        ("Hangi zamanı kullanmalıyım?", "Bir metnin ne söylediğini aktarırken genellikle geniş ya da şimdiki zaman kullanılır: yazar savunuyor, çalışma ortaya koyuyor."),
     ],
     related=["how-long-should-a-summary-be", "summary-vs-paraphrase", "summarize-without-plagiarism"]),

dict(key="summary-vs-paraphrase", kind="k3", lang="tr", path="/tr/rehber/ozet-ve-parafraz-farki/", emoji="\U0001F501",
     title="Özet ve Parafraz Farkı (ve Alıntı): Örneklerle",
     desc="Özet ve parafraz farkı nedir? Her biri ne demek, ne uzunlukta olmalı, ne zaman kullanılır, nasıl kaynak gösterilir; yan yana örnekler ve karşılaştırma tablosu.",
     h1="Özet ve parafraz farkı (ve alıntı)",
     intro="Özetlemek, parafraz yapmak ve alıntılamak, başkasının fikirlerini kendi yazında kullanmanın üç yoludur. Uzunlukları, ifadeleri ve amaçları farklıdır ve üçü de kaynak göstermeyi gerektirir.",
     body="""<h2>Kısa cevap</h2>
<p><b>Özet</b>, bütün bir metnin ya da büyük bir kısmının ana fikirlerini kendi cümlelerinle çok daha kısa bir sürüme indirir. <b>Parafraz</b> belirli bir pasajı kabaca aynı ayrıntı düzeyinde kendi cümlelerinle yeniden ifade eder; bu yüzden çoğu zaman orijinal kadar uzundur. <b>Alıntı</b> ise birebir sözleri tırnak içinde aktarır.</p>
<h2>Yan yana karşılaştırma</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Özet</th><th>Parafraz</th><th>Alıntı</th></tr>
<tr><td>Kapsadığı</td><td>Bütün bir metnin ya da bölümün ana fikirleri</td><td>Tek bir pasaj ya da fikir</td><td>Birebir sözler</td></tr>
<tr><td>Uzunluk</td><td>Orijinalden çok daha kısa</td><td>Kabaca aynı uzunlukta</td><td>Aynı</td></tr>
<tr><td>İfade</td><td>Senin</td><td>Senin</td><td>Yazarın, tırnak içinde</td></tr>
<tr><td>Ayrıntı</td><td>Yalnızca ana noktalar</td><td>Pasajdaki tüm fikirler</td><td>Her şey</td></tr>
<tr><td>Kaynak gerekir mi?</td><td>Evet</td><td>Evet</td><td>Evet, çoğu zaman sayfa numarasıyla</td></tr>
</table></div>
<h2>Aynı pasaj, üç farklı biçimde</h2>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma):</i> "Uzaktan çalışma pek çok çalışana programı üzerinde daha fazla kontrol sağladı, ama aynı zamanda iş ile ev arasındaki sınırı da bulanıklaştırdı. Günün bittiğini belirleyecek bir işe gidiş-geliş olmadığından bazı insanlar kendilerini akşam geç saatlere kadar mesajları kontrol ederken buluyor; bu da dinlenmeyi zorlaştırabiliyor."</p><p><i>Özet:</i> Uzaktan çalışma esnekliği artırıyor ama işten kopmayı zorlaştırabiliyor.</p></div>
<p><b>Parafraz:</b> Evden çalışmak birçok kişinin ne zaman çalışacağına kendisinin karar vermesini sağlıyor; ancak iş hayatıyla özel hayatı birbirine de karıştırabiliyor. İş gününü kapatacak bir eve dönüş yolculuğu olmadığından bazı çalışanlar geceleri iş mesajlarını okumaya devam ediyor ve toparlanmakta zorlanıyor.</p>
<p><b>Alıntı:</b> Yazar, uzaktan çalışmanın "aynı zamanda iş ile ev arasındaki sınırı da bulanıklaştırdığını" belirtiyor.</p>
<h2>Hangisini ne zaman kullanmalı</h2>
<ul>
<li><b>Özetle:</b> bir kaynağın özüne ihtiyacın olduğunda - arka plan için, bir literatür taramasında ya da yazarları karşılaştırmak için.</li>
<li><b>Parafraz yap:</b> belirli bir fikir ya da açıklama önemli olduğunda ve onu kendi sesinle ayrıntılı anlatmak istediğinde.</li>
<li><b>Alıntıla:</b> birebir ifade önemli olduğunda: bir tanım, çarpıcı bir ifade ya da çözümlediğin bir dil.</li>
</ul>
<p>Akademik yazının büyük kısmı özet ve parafraza dayanır; alıntılar ölçülü kullanılır.</p>
<h2>Yamalı yazım: sık düşülen tuzak</h2>
<p>Orijinal cümle yapısını koruyup birkaç kelimeyi eş anlamlılarıyla değiştirmek parafraz değildir. Buna bazen <b>yamalı yazım</b> (patchwriting) denir ve pek çok kurum bunu kaynak gösterilse bile intihal sayar. Gerçek bir parafraz hem kelimeleri hem de yapıyı değiştirir. Yamalı yazımdan kaçınmanın en güvenilir yolu kaynağı kapatmak, anladığından yola çıkarak yazmak ve sonra kendi sürümünü orijinalle karşılaştırmaktır. Daha fazlası için <a href="/tr/rehber/intihalsiz-ozet-yazma/">intihal yapmadan özet yazma</a> rehberine bak.</p>
<h2>İkisi de kaynak gerektirir mi?</h2>
<p>Evet. Özetlemek ya da parafraz yapmak kelimeleri değiştirir, fikirlerin kime ait olduğunu değil. Orijinal yazarı dersinin ya da yayının istediği kaynak gösterme biçiminde belirt. APA gibi bazı biçimler, faydalı olduğu yerlerde parafrazlar için sayfa numarası önerir, alıntılar için ise zorunlu tutar.</p>
<h2>Araçların yeri</h2>
<p>iPhone ve iPad'deki Text Summary bir parafraz aracı değil, bir özetleyicidir: metnini kısa bir Summary, bir Highlight ve Keywords'e indirir. Çalışmanda herhangi bir yapay zekâ çıktısı kullanırsan onu kaynakla karşılaştır, orijinali kaynak göster ve kurumunun yapay zekâ kurallarına uy.</p>""",
     faq=[
        ("Parafraz orijinalden daha mı kısadır?", "Mutlaka değil. Parafraz pasajdaki tüm fikirleri korur, bu yüzden çoğu zaman yaklaşık aynı uzunluktadır. Kısa olan özettir."),
        ("Bir özet için kaynak göstermem gerekir mi?", "Evet. Başkasının fikirlerini kullandığın her durumda, ister özetle ister parafraz ister alıntı olsun, kaynak göstermen gerekir."),
        ("Birkaç kelimeyi değiştirmek parafraz için yeterli mi?", "Hayır. Yapıyı koruyup eş anlamlılarla değiştirmek yamalı yazımdır ve intihal sayılabilir."),
     ],
     related=["summarize-without-plagiarism", "how-to-write-a-summary", "essay"]),

dict(key="how-long-should-a-summary-be", kind="k3", lang="tr", path="/tr/rehber/ozet-ne-kadar-uzun-olmali/", emoji="\U0001F4CF",
     title="Özet Ne Kadar Uzun Olmalı? Kelime Sayıları ve Kurallar",
     desc="Özet kaç kelime olmalı? Tek cümlelik özetten yönetici özetine ve abstract'a kadar türe göre pratik kurallar; taslağı kısaltmanın ya da genişletmenin yolları.",
     h1="Özet ne kadar uzun olmalı?",
     intro="Tek bir doğru uzunluk yoktur, ama güvenilir pratik kurallar vardır. Doğru uzunluk orijinal metne, amacına ve her şeyden önce sana verilmiş bir sınır olup olmadığına bağlıdır.",
     body="""<h2>Birinci kural: verilen sınır her zaman kazanır</h2>
<p>Öğretmenin, editörün, dergin ya da platformun bir uzunluk belirtiyorsa onu kullan. Aşağıdakilerin hepsi sınır belirlenmemiş durumlar için yol göstericidir.</p>
<h2>Genel pratik kural</h2>
<p>Yaygın bir ölçüt, özetin <b>orijinalin kabaca %10-25'i</b> olmasıdır. Kısa metinler üst sınıra yakın durur - 200 kelimelik bir paragrafı anlam kaybetmeden 20 kelimede özetleyemezsin - kitaplar ya da raporlar gibi uzun metinler ise çok daha küçük bir paya sığdırılabilir.</p>
<h2>Türe göre tipik uzunluklar</h2>
<div class="table-scroll"><table>
<tr><th>Özet türü</th><th>Tipik uzunluk</th></tr>
<tr><td>Tek cümlelik özet ya da TL;DR</td><td>15-40 kelime</td></tr>
<tr><td>Haber özeti</td><td>1-3 cümle</td></tr>
<tr><td>Makale ya da deneme özeti</td><td>Tek paragraf, kabaca 100-250 kelime</td></tr>
<tr><td>Bilimsel makale notu</td><td>100-200 kelime</td></tr>
<tr><td>Akademik özet (abstract)</td><td>Çoğunlukla 150-250 kelime; dergiye ya da okula uy</td></tr>
<tr><td>Kitap bölümü özeti</td><td>150-300 kelime</td></tr>
<tr><td>Yönetici özeti</td><td>Genellikle bir sayfa ya da daha az, çoğu zaman raporun %5-10'u civarı</td></tr>
<tr><td>Toplantı özeti</td><td>Yarım sayfa madde</td></tr>
</table></div>
<p>Özetini orijinalle karşılaştırmak için <a href="/tr/kelime-sayaci/">kelime sayacımızı</a> kullan.</p>
<h2>Amaç uzunluğu değiştirir</h2>
<ul>
<li><b>Bir şeyi okuyup okumamaya karar vermek:</b> bir iki cümle.</li>
<li><b>Ders notları:</b> sınav sorularını orijinale bakmadan yanıtlayabilecek kadar ayrıntı.</li>
<li><b>Birini bilgilendirmek:</b> harekete geçmesine izin verecek kadar, ama olabildiğince kısa.</li>
<li><b>Literatür taraması:</b> değişir; temel çalışmalar kenardaki çalışmalardan daha fazla yer alır.</li>
</ul>
<h2>Özetin çok uzunsa</h2>
<ol class="checks">
<li>Örnekleri ve anekdotları sil.</li>
<li>Benzer şeyler söyleyen noktaları birleştir.</li>
<li>Okuyucunun zaten bildiği arka planı çıkar.</li>
<li>İfadeleri tek kelimelerle değiştir ("bu durumun sebebi olarak" yerine "çünkü").</li>
<li>Çekinceleri ve dolgu ifadeleri çıkar ("şunu belirtmek ilginçtir ki").</li>
</ol>
<h2>Çok kısaysa</h2>
<p>Her önemli destekleyici noktayı, yazarın vardığı sonucu ve önemli her niteleyici ifadeyi eklediğini kontrol et. Yalnızca konuyu belirten bir özet ("Bu makale iklim politikası hakkında") bir tanımdır, özet değil.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma, 60 kelime):</i> "Yürüyüş toplantıları bazı ofislerde popüler hâle geliyor. İki üç meslektaş bir toplantı odasında oturmak yerine dışarıda yürürken bir konuyu tartışıyor. Destekçileri, insanların daha rahat hissettiğini ve daha açık konuştuğunu, hareketin de düşünmeye yardım ettiğini söylüyor. Bu biçim büyük gruplar, ekran ya da belge gerektiren toplantılar veya hareket kısıtlılığı olan meslektaşlar için daha az uygun."</p><p><i>Özet (yaklaşık 25 kelime):</i> Yürüyüş toplantıları küçük tartışmaları daha rahat ve açık hâle getirebilir; ancak büyük gruplara, belge ağırlıklı konulara ya da hareket kısıtlılığı olan meslektaşlara pek uymaz.</p></div>
<h2>Cümle sayısıyla uzunluk</h2>
<p>Kelime yerine cümle üzerinden düşünüyorsan faydalı bir kalıp şudur: ana fikir için bir cümle, her temel destekleyici nokta için bir cümle ve sonuç için bir cümle. Üç temel noktası olan tipik bir makale için bu, beş cümlelik bir özet eder - notlar, e-postalar ve kısa ödevler için genellikle doğru boyut. Tek bir destekleyici noktanın anlaşılması için iki cümle gerekiyorsa sorun değil; yalnızca yer doldurmak için örnek eklemekten kaçın.</p>
<h2>Uygulama kullanmak</h2>
<p>iPhone ve iPad'deki Text Summary kısa bir Summary paragrafının yanında tek satırlık bir Highlight yazar; bu da sana aynı anda iki uzunluk verir: Highlight tek cümlelik bir sürüm, Summary ise bir paragraf işlevi görür. Belirli bir kelime sayısına ihtiyacın varsa sonucu düzenle ve bir sayaçla kontrol et, içeriği de orijinalle doğrula.</p>""",
     faq=[
        ("1.000 kelimelik bir makalenin özeti kaç kelime olmalı?", "Bir sınır verilmediyse genellikle 100-250 kelime civarında."),
        ("Özet tek cümle olabilir mi?", "Evet. Ana fikri ve temel gerekçeyi belirten tek cümlelik bir özet notlar, e-postalar ve TL;DR'lar için faydalıdır."),
        ("Özet orijinalin %25'inden uzun olabilir mi?", "Bazen, çok kısa ya da çok yoğun metinlerde. Yarıya yaklaşıyorsa muhtemelen özetlemek yerine parafraz yapıyorsundur."),
     ],
     related=["how-to-write-a-summary", "tldr-meaning", "how-to-write-an-abstract"]),

dict(key="extractive-vs-abstractive", kind="k3", lang="tr", path="/tr/rehber/cikarimsal-ve-soyutlayici-ozet/", emoji="\U0001F916",
     title="Çıkarımsal ve Soyutlayıcı Özetleme Farkı",
     desc="Çıkarımsal ve soyutlayıcı özetleme sade bir dille: her yöntem nasıl çalışır, örnekler, güçlü ve zayıf yönler, hangi özetleyici ne zaman kullanılmalı.",
     h1="Çıkarımsal ve soyutlayıcı özetleme",
     intro="Otomatik özetleyiciler genel olarak iki yoldan biriyle çalışır: ya metindeki mevcut cümleleri seçerler ya da yenilerini yazarlar. Farkı bilmek doğru aracı seçmene ve tipik hatalarını fark etmene yardım eder.",
     body="""<h2>Çıkarımsal özetleme</h2>
<p><b>Çıkarımsal</b> (extractive) bir özetleyici orijinaldeki en önemli cümleleri seçer ve onları genellikle orijinal sıralarıyla bir araya getirir. Yeni bir şey yazmaz. Klasik yöntemler cümleleri, içerdikleri kelimelerin metin boyunca ne sıklıkla geçtiği, metindeki konumları ya da diğer cümlelere ne kadar benzedikleri gibi özelliklere göre puanlar ve en yüksek puanlıları tutar.</p>
<p>Ücretsiz <a href="/tr/metin-ozetleme/">online metin özetleme</a> aracımız çıkarımsaldır: cümleleri içerdikleri önemli kelimelere göre sıralar ve tamamen tarayıcında çalışır.</p>
<h2>Soyutlayıcı özetleme</h2>
<p><b>Soyutlayıcı</b> (abstractive) bir özetleyici, tıpkı bir insanın yapacağı gibi ana fikirleri ifade eden yeni bir metin üretir. Modern soyutlayıcı özetleyiciler, çok büyük miktarda metinle eğitilmiş büyük dil modellerine dayanır. Bir belgenin farklı yerlerindeki fikirleri birleştirebilir, yeniden ifade edebilir ve sadeleştirebilirler.</p>
<p>iPhone ve iPad için Text Summary uygulaması soyutlayıcıdır: yapay zekâsı yeni ifadelerle yeni bir Summary yazar ve buna bir Highlight ile Keywords ekler.</p>
<h2>Karşılaştırma</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Çıkarımsal</th><th>Soyutlayıcı</th></tr>
<tr><td>Çıktı</td><td>Seçilmiş orijinal cümleler</td><td>Üretilmiş yeni cümleler</td></tr>
<tr><td>İfade</td><td>Kaynaktakiyle birebir aynı</td><td>Yeniden ifade edilmiş</td></tr>
<tr><td>Okunabilirlik</td><td>Kopuk ya da bağlamdan yoksun gelebilir</td><td>Genellikle akıcı ve bağlantılı</td></tr>
<tr><td>Tipik hata</td><td>Cümlelere yayılmış fikirleri kaçırır; "bu" gibi boşta kalan göndermeler</td><td>Kaynağın söylemediği şeyleri söyleyebilir ya da ince ayrıntıları bulanıklaştırabilir</td></tr>
<tr><td>İzlenebilirlik</td><td>Kolay: her cümle kaynakta var</td><td>Daha zor: kaynakla karşılaştırılması gerekir</td></tr>
<tr><td>Hesaplama</td><td>Hafif; tarayıcıda çalışabilir</td><td>Daha ağır; genellikle büyük yapay zekâ modelleri kullanır</td></tr>
</table></div>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma):</i> "Müze ocak ayında yenileme için kapanacak. Çalışmalar yeni bir çatıyı ve galeriler için daha iyi bir iklimlendirmeyi kapsıyor. Kapalı kalınan sürede koleksiyonun bir kısmı ortak müzelere gidecek. Müzenin bir sonraki baharda yeniden açılması bekleniyor."</p><p><i>Çıkarımsal:</i> "Müze ocak ayında yenileme için kapanacak. Müzenin bir sonraki baharda yeniden açılması bekleniyor."<br><i>Soyutlayıcı:</i> Müze yeni çatı ve iklimlendirme iyileştirmeleri için ocaktan bir sonraki bahara kadar kapanıyor ve bu sürede koleksiyonunun bir kısmını ortak müzelere ödünç veriyor.</p></div>
<h2>Hangisini kullanmalısın?</h2>
<ul>
<li><b>Çıkarımsalı kullan:</b> alıntılayabileceğin ve izini sürebileceğin birebir ifadelere ihtiyacın olduğunda, metin iyi yapılandırılmışsa ya da gizlilik önemliyse ve işlemin kendi cihazında yapılmasını istiyorsan.</li>
<li><b>Soyutlayıcıyı kullan:</b> okunaklı bir paragraf, tek bir ana çıkarım ya da notlar veya transkriptler gibi gevşek yapılı bir materyalin özetini istediğinde.</li>
</ul>
<h2>Halüsinasyon sorunu</h2>
<p>Soyutlayıcı sistemler akıcı ama kaynak tarafından desteklenmeyen ifadeler üretebilir - bunlara genellikle <b>halüsinasyon</b> denir. Bunlar küçük (yanlış bir sayı, birleştirilmiş bir isim) ya da daha büyük (yazarın hiç varmadığı bir sonuç) olabilir. Çıkarımsal özetler uydurma içerikten kaçınır ama bağlamı dışarıda bırakarak yine de yanıltıcı olabilir. Her iki durumda da önemli ayrıntıları orijinalle karşılaştır. Bkz. <a href="/tr/rehber/yapay-zeka-ozetini-kontrol-etme/">yapay zekâ özeti nasıl kontrol edilir</a>.</p>
<h2>Karma yaklaşımlar</h2>
<p>Pratikteki pek çok sistem ikisini birleştirir: önce en ilgili pasajları bulur, sonra onlardan bir özet üretir. Okuyucu olarak sen de aynısını elle yapabilirsin - bir metnin özünü bulmak için önemli cümleleri kullan, sonra buna dayanarak bir özet yaz ya da ürettir.</p><p>Hangi yöntemi kullanırsan kullan, son söz orijinal metindedir: özetler neyi dikkatle okuyacağına karar vermene yardım eder, okumanın yerini almaz.</p>
""",
     faq=[
        ("ChatGPT tarzı özetleme çıkarımsal mı, soyutlayıcı mı?", "Büyük dil modeli özetleri soyutlayıcıdır: cümleleri kopyalamak yerine yeni metin üretirler."),
        ("Hangi tür daha doğru?", "Çıkarımsal özetler asla ifade uydurmaz ama bağlamı atlayabilir; soyutlayıcı olanlar daha iyi okunur ama hata katabilir. Önemli kullanımlarda ikisi de kontrol gerektirir."),
        ("Çıkarımsal bir özet intihal olabilir mi?", "Cümleleri birebir kopyalandığı için onları kendi çalışmanda kullanırsan tırnak içine almalı ve kaynak göstermelisin."),
     ],
     related=["check-ai-summaries", "tldr-meaning", "how-to-write-a-summary"]),

dict(key="how-to-find-keywords", kind="k3", lang="tr", path="/tr/rehber/anahtar-kelime-bulma/", emoji="\U0001F511",
     title="Metinde Anahtar Kelime Nasıl Bulunur: 6 Pratik Yöntem",
     desc="Bir metinde anahtar kelime nasıl bulunur: makale, bilimsel çalışma ve notlarda temel terimleri yakalamak için özet, tekrar, etiket ve arama amaçlı 6 yöntem.",
     h1="Bir metindeki anahtar kelimeler nasıl bulunur",
     intro="Anahtar kelimeler, bir metnin temel kavramlarını taşıyan birkaç terimdir. Onları bulmak özetlemene, tekrar yapmana, belgeleri etiketlemene ve ilgili kaynakları aramana yardım eder.",
     body="""<h2>Anahtar kelime ne sayılır?</h2>
<p>Anahtar kelime, metnin merkezî bir kavramını, varlığını ya da konusunu adlandıran bir kelime veya kısa ifadedir - "fotosentez", "enflasyon hedefi", "uzaktan çalışma". İyi anahtar kelimeler belirgindir: "öğrenme" fazla geniştir, "aralıklı tekrar" ise metnin gerçekte ne hakkında olduğunu söyler. Genellikle isim ya da isim tamlamasıdırlar.</p>
<h2>Altı yöntem</h2>
<ol class="checks">
<li><b>Bariz yerlere bak.</b> Başlıklar, ara başlıklar, ilk ve son paragraflar, kalın ya da italik terimler, şekil açıklamaları. Yazarlar önemi yapı aracılığıyla işaret eder.</li>
<li><b>Tekrarları ara.</b> Yazarın tekrar tekrar döndüğü terimler genellikle merkezîdir. "ve", "insanlar" ya da "önemli" gibi yaygın kelimeleri yok say.</li>
<li><b>Tanımlanan terimleri bul.</b> "olarak tanımlanır", "anlamına gelir" ya da "olarak bilinir" gibi ifadeler yazarın temel saydığı kavramları işaret eder.</li>
<li><b>Özet testini uygula.</b> Tek cümlelik bir özet yaz; anlamı kaybetmeden çıkaramadığın isimler senin anahtar kelimelerindir.</li>
<li><b>Özel adlara bak.</b> Metnin odağındaki kişiler, kurumlar, yerler, kuramlar, yöntemler ve ürünler.</li>
<li><b>Mevcut anahtar kelimeleri kullan.</b> Bilimsel makaleler çoğu zaman abstract'ın altında yazar anahtar kelimelerini listeler. Bunları başlangıç noktası olarak kullan ama ihtiyacına uyduklarını kontrol et.</li>
</ol>
<h2>Kaç anahtar kelime?</h2>
<p>Çoğu metin için <b>üç ile sekiz</b> fazlasıyla yeterlidir. Akademik dergiler yazarlardan genellikle dört ile altı civarında anahtar kelime ister. Ondan fazlaysa muhtemelen geçerken değinilen konuları listeliyorsundur.</p>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma):</i> "Kentsel ısı adaları, şehirler bitki örtüsünün yerine gündüz ısıyı emip gece geri veren asfalt ve beton koyduğunda oluşur. Bunun sonucunda şehir merkezleri çevredeki kırsal alanlardan belirgin biçimde daha sıcak kalabilir. Sokaklara ağaç dikmek, yeşil çatılar oluşturmak ve daha açık renkli kaplamalar kullanmak, bu etkiyi azaltmanın en yaygın yolları arasındadır."</p><p><i>Özet:</i> Sert yüzeyler ısıyı depoladığı için şehirler kırsal alanlardan daha sıcak kalır; ama ağaçlar, yeşil çatılar ve açık renkli kaplamalar bunu azaltabilir.<br><i>Anahtar kelimeler:</i> kentsel ısı adası, asfalt ve beton, sokak ağaçları, yeşil çatılar, açık renkli kaplama.</p></div>
<h2>Anahtar kelimelerin kullanım alanları</h2>
<div class="table-scroll"><table>
<tr><th>Amaç</th><th>Anahtar kelimeler nasıl yardım eder</th></tr>
<tr><td>Özetleme</td><td>Önemli bir terimi içermeyen özet muhtemelen bir fikri kaçırmıştır</td></tr>
<tr><td>Tekrar</td><td>Her anahtar kelime bir bilgi kartına ya da kendini test etme sorusuna dönüşür</td></tr>
<tr><td>Araştırma</td><td>Veri tabanlarında arama yapmak için anahtar kelimeleri ve eş anlamlılarını birleştir</td></tr>
<tr><td>Düzen</td><td>Notları, belgeleri ve kaynakları sonradan bulmak için etiketle</td></tr>
<tr><td>Web için yazmak</td><td>Okurların hangi terimleri arayabileceğini gösterir</td></tr>
</table></div>
<h2>Arama için anahtar kelimeler</h2>
<p>Kaynak bulmak için anahtar kelime kullanırken her kavram için eş anlamlıları ve ilgili terimleri listele ("uzaktan çalışma", "evden çalışma", "tele çalışma") ve kavramları AND, alternatifleri OR ile birleştir. Pek çok kütüphane veri tabanı tırnak içindeki ifadeleri aramana da izin verir.</p>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Sık geçen ama genel kelimeleri seçmek.</li>
<li>Kavram bir ifadeyken yalnızca tek kelimeler seçmek.</li>
<li>Yazar anahtar kelimelerini metnin gövdesini kontrol etmeden kopyalamak.</li>
</ul>
<h2>Yardımcı araçlar</h2>
<p>Ücretsiz <a href="/tr/metin-ozetleme/">online metin özetleme</a> aracımız önemli cümlelerin yanında en sık geçen anlamlı kelimeleri de listeler. iPhone ve iPad için Text Summary uygulaması her Summary ve Highlight ile birlikte kısa bir Keywords listesi verir; bu da bilgi kartları ve etiketler için kullanışlıdır. Her iki durumda da listeyi gözden geçir: araçlar sık geçen terimleri öne çıkarır ve en önemli kavram her zaman en çok tekrarlanan kavram değildir.</p>""",
     faq=[
        ("Anahtar kelime ile konu arasındaki fark ne?", "Konu genel bir alandır; anahtar kelimeler ise metnin onu ele alırken kullandığı belirli terimler ve kavramlardır."),
        ("Akademik bir makalede kaç anahtar kelime olmalı?", "Dergiler genellikle dört ile altı civarında anahtar kelime ister. Kesin sayı için yazar yönergelerine bak."),
        ("Anahtar kelimeler ifade olabilir mi?", "Evet. 'İklim uyumu' gibi kısa ifadeler çoğu zaman tek kelimelerden daha kesindir."),
     ],
     related=["how-to-write-an-abstract", "lecture-notes", "note-taking-methods"]),
]

PAGES += [
dict(key="how-to-write-an-abstract", kind="k3", lang="tr", path="/tr/rehber/abstract-nasil-yazilir/", emoji="\U0001F9FE",
     title="Abstract (Özet Bölümü) Nasıl Yazılır: Yapı, Uzunluk, Örnek",
     desc="Makale, tez ya da bildiri için abstract nasıl yazılır: yapı, tipik 150-250 kelime uzunluk, bilgilendirici ve betimleyici türler, örnek ve sık yapılan hatalar.",
     h1="Abstract (özet bölümü) nasıl yazılır",
     intro="Abstract, kendi araştırmanın ya da makalenin kısa ve kendi başına anlamlı bir özetidir. Çoğu zaman insanların okuduğu tek kısımdır; bu yüzden ne yaptığını, ne bulduğunu ve bunun neden önemli olduğunu açıkça anlatmalıdır.",
     body="""<h2>Abstract nedir (ve ne değildir)</h2>
<p>Abstract çalışmanın tamamını özetler: amaç, yöntem, bulgular ve sonuç. Bir giriş, merak uyandırıcı bir tanıtım ya da konu listesi değildir. Okurlar, hakemler ve veri tabanları çalışmanın ilgili olup olmadığına karar vermek için onu kullanır; bu yüzden tam metne atıf yapmadan kendi başına anlaşılır olmalıdır.</p>
<h2>İki ana tür</h2>
<div class="table-scroll"><table>
<tr><th>Tür</th><th>Ne yapar</th><th>Yaygın olduğu alanlar</th></tr>
<tr><td>Bilgilendirici</td><td>Amacı, yöntemleri, ana bulguları ve sonuçları aktarır</td><td>Fen ve sosyal bilimler, çoğu araştırma makalesi</td></tr>
<tr><td>Betimleyici</td><td>Bulgular olmadan çalışmanın neyi kapsadığını anlatır</td><td>Bazı beşerî bilimler makaleleri, kısa raporlar</td></tr>
</table></div>
<p>Pek çok dergi ayrıca Arka Plan, Yöntem, Bulgular ve Sonuç gibi sabit başlıklar içeren <b>yapılandırılmış abstract</b> kullanır.</p>
<h2>Dört bölümlü bir yapı</h2>
<ol class="checks">
<li><b>Amaç (1-2 cümle):</b> sorun ve araştırma sorun ya da hedefin.</li>
<li><b>Yöntem (1-2 cümle):</b> ne yaptığın - tasarım, veri, katılımcılar, materyaller.</li>
<li><b>Bulgular (2-3 cümle):</b> uygun yerlerde önemli sayılarla birlikte ana bulgular.</li>
<li><b>Sonuç (1-2 cümle):</b> bulguların ne anlama geldiği ve neden önemli olduğu; ilgiliyse önemli bir sınırlılıkla birlikte.</li>
</ol>
<h2>Uzunluk</h2>
<p>Abstract'lar çoğunlukla <b>150-250 kelimedir</b>, ama sınırlar dergiler, kongreler ve üniversiteler arasında büyük farklılık gösterir; bazı tezler daha uzununa izin verir. Kesin gereksinimi her zaman kontrol et ve göndermeden önce bir <a href="/tr/kelime-sayaci/">kelime sayacı</a> kullan.</p>
<div class="example"><b>Örnek</b><p><i>Abstract (uydurma çalışma):</i> "Ders çalışma oturumlarında kısa molalar sıklıkla önerilir, ancak molaların zamanlamasına ilişkin kanıtlar sınırlıdır. 120 üniversite öğrencisinden, rastgele sırayla, bir kez ortada 5 dakikalık mola vererek ve bir kez molasız olmak üzere iki adet 60 dakikalık okuma görevini tamamlamalarını istedik. Okuduğunu anlama her oturumdan sonra 20 soruluk bir testle ölçüldü. Puanlar molalı oturumdan sonra daha yüksekti (ortalama 15,2'ye karşı 13,9 doğru). Çalışma tek bir ortamda tek tür görev kullandığından, gelecekteki araştırmalar etkinin başka dersler ve mola süreleri için de geçerli olup olmadığını test etmelidir. Ortada verilen kısa bir mola, uzun okuma oturumlarında okuduğunu anlamayı desteklemenin basit bir yolu olabilir."</p></div>
<h2>İyi yazmak için ipuçları</h2>
<ul>
<li><b>En son yaz,</b> makale bittikten sonra; böylece gerçek bulgularınla örtüşür.</li>
<li><b>Genel arka planla değil,</b> sorunla başla.</li>
<li><b>Somut ol:</b> "puanlar %9 arttı", "puanlar önemli ölçüde arttı"dan iyidir.</li>
<li>Özellikle ilk cümlelerde okurların arayacağı <b>anahtar kelimeleri kullan</b>. Bkz. <a href="/tr/rehber/anahtar-kelime-bulma/">anahtar kelime nasıl bulunur</a>.</li>
<li>Kaynak gösterimlerinden, tanımlanmamış kısaltmalardan, şekillerden ve makalede olmayan bilgilerden <b>kaçın</b>.</li>
<li>Alanındaki zaman kullanımı geleneklerini kontrol et; pek çok alan yöntem ve bulgular için geçmiş zaman, sonuçlar için geniş zaman kullanır.</li>
</ul>
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Abstract'ın yarısını arka plana ayırmak.</li>
<li>Bulguları belirtmek yerine vaat etmek ("... olduğunu göstereceğiz").</li>
<li>Kanıtın desteklediğinden daha güçlü iddialarda bulunmak.</li>
<li>Kelime sınırını aşmak.</li>
</ul>
<h2>Yapay zekâ yardımcı olabilir mi?</h2>
<p>Kendi makalenin neredeyse son hâlini Text Summary gibi bir özetleyiciye yapıştırıp bir okurun neyi aklında tutabileceğini görebilirsin - Highlight senin ana bulgun değilse makalen onu yeterince net vurgulamıyor olabilir. Ama abstract'ı kendin yaz: kesin olmalıdır ve pek çok dergi ve üniversitenin yapay zekâ ile üretilmiş metinle ilgili, bunun belirtilmesini gerektiren ya da yasaklayan kuralları vardır. Gizli ya da yayımlanmamış verileri kurumunun onaylamadığı bir araca asla yapıştırma.</p>""",
     faq=[
        ("Abstract ne uzunlukta olur?", "Genellikle 150-250 kelime; ama her zaman derginin, kongrenin ya da üniversitenin belirlediği sınıra uy."),
        ("Abstract ile özet aynı şey mi?", "Abstract özel bir özet türüdür: yazar tarafından, kendi çalışması hakkında, alanın ve yayının kurallarına uygun olarak yazılır."),
        ("Abstract'ta kaynak gösterimi olmalı mı?", "Genellikle hayır. Abstract kaynaklara atıf yapmadan kendi başına anlaşılır olmalıdır."),
        ("Abstract'ı ne zaman yazmalıyım?", "En son, makale ve bulguları kesinleştiğinde."),
     ],
     related=["research-paper", "how-long-should-a-summary-be", "researchers"]),

dict(key="tldr-meaning", kind="k3", lang="tr", path="/tr/rehber/tldr-ne-demek/", emoji="\U0001F4AC",
     title="TL;DR Ne Demek? Anlamı ve Nasıl Kullanılır",
     desc="TL;DR ne demek: açılımı, nereden geldiği, e-postalarda ve gönderilerde kibarca nasıl kullanılacağı ve gerçekten işe yarayan bir TL;DR'ın nasıl yazılacağı.",
     h1="TL;DR ne demek?",
     intro="TL;DR, İngilizce \"too long; didn't read\" yani \"çok uzun; okumadım\" ifadesinin kısaltmasıdır. İnternet argosu olarak başladı ve bugün gönderilerde, e-postalarda ve belgelerde uzun bir metnin kısa özetini etiketlemek için yaygın olarak kullanılıyor.",
     body="""<h2>İki kullanım</h2>
<p><b>Tepki olarak:</b> biri uzun bir gönderiye "tl;dr" diye yanıt verir; yani çok uzun olduğu için okumamıştır. Bu küçümseyici algılanabilir.</p>
<p><b>Etiket olarak:</b> yazar, okurların ana fikri hızla kavrayabilmesi için kendi metninin bir iki cümlelik özetinin önüne "TL;DR:" ekler. Bugün daha yaygın ve daha faydalı olan kullanım budur; e-postalarda, forum gönderilerinde, dokümantasyonda ve proje güncellemelerinde böyle görürsün.</p>
<h2>Yazılış ve çeşitleri</h2>
<ul>
<li>TL;DR, TLDR, tl;dr ve TL:DR'ın hepsi kullanılır. Yazıda en yaygını noktalı virgüllü TL;DR'dır.</li>
<li>Bazıları "TL;DR versiyonu" yazar ya da "Özet", "Kısacası" veya "Ana çıkarım" gibi alternatifler kullanır.</li>
<li>Resmî ya da profesyonel yazılarda "Özet" veya "Sonuç olarak" çoğu zaman TL;DR'dan daha güvenlidir.</li>
</ul>
<h2>Nereye koymalı</h2>
<p>Ya <b>en üste</b> (en faydalısı: okurlar ihtiyaçları buysa orada durabilir) ya da <b>en alta</b> (uzun gönderilerde toparlama olarak yaygındır). İş e-postalarında en üstte bir özet genellikle en iyisidir.</p>
<h2>İyi bir TL;DR nasıl yazılır</h2>
<ol class="checks">
<li>Konuyu değil, ana noktayı ya da sonucu söyle. "TL;DR: lansmanı mayısa alıyoruz", "TL;DR: lansmanla ilgili bir güncelleme"den iyidir.</li>
<li>Gereken bir eylem varsa ekle: "Lütfen bütçeyi cumaya kadar onaylayın."</li>
<li>Bir iki cümlede, ideal olarak yaklaşık 40 kelimenin altında tut.</li>
<li>Doğru olsun - tam metni abartmamalı ya da anlamını değiştirmemeli.</li>
<li>Ana metinden sonra yaz, böylece gerçekte yazdığını yansıtır.</li>
</ol>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma gönderi, kısaltılmış):</i> "Bu yaz balkondaki domateslerimi sulamanın üç yolunu denedim: her gün elle, damla sulama seti ve kendi kendini sulayan saksılar. Damla sulama seti en az suyu kullandı ama iki kez tıkandı. Elle sulamak işe yaradı ama sıcak hava dalgalarında angaryaya dönüştü. Kendi kendini sulayan saksılar en dengeli büyümeyi sağladı ve yalnızca birkaç günde bir doldurulması gerekti."</p><p><i>TL;DR:</i> Balkon domateslerim için en iyi sonucu kendi kendini sulayan saksılar verdi - az emekle dengeli büyüme - damla sulama seti ise su tasarrufu sağladı ama tıkandı.</p></div>
<h2>TL;DR ve diğer özet biçimleri</h2>
<div class="table-scroll"><table>
<tr><th>Biçim</th><th>Tipik bağlam</th><th>Uzunluk</th></tr>
<tr><td>TL;DR</td><td>Gönderiler, sohbetler, gayriresmî e-postalar</td><td>1-2 cümle</td></tr>
<tr><td>Yönetici özeti</td><td>İş raporları</td><td>Bir sayfaya kadar</td></tr>
<tr><td>Abstract</td><td>Akademik makaleler</td><td>Çoğunlukla 150-250 kelime</td></tr>
<tr><td>Ana çıkarımlar</td><td>Makaleler, sunumlar</td><td>3-5 madde</td></tr>
</table></div>
<h2>Görgü kuralları</h2>
<p>Kendi uzun mesajına bir TL;DR eklemek düşünceli bir davranıştır. Başkasının mesajına "tl;dr" diye yanıt vermek ise kaba gelebilir; bir özete ihtiyacın varsa kibarca iste ya da kendin bir özet önerip doğru anlayıp anlamadığını sor.</p>
<h2>TL;DR'ı nerelerde görürsün</h2>
<p>Forum gönderileri ve sohbetlerin yanı sıra TL;DR etiketleri proje dokümantasyonunda, pull request'lerde, ürün güncellemelerinde ve bültenlerde de görülür. Bazı yazarlar onu uzun sosyal medya gönderilerinde ya da blog yazılarında, en üstte kısa bir kutu ya da en sonda bir satır olarak da kullanır. Nerede görünürse görünsün kural aynıdır: TL;DR, meşgul bir okurun geri kalanını okumadan ana fikri ve gereken eylemi anlamasını sağlamalıdır.</p>
<h2>Hızlıca TL;DR almak</h2>
<p>Elinde uzun bir makale olduğunda ve özünü istediğinde, iPhone ve iPad'deki Text Summary uygulamasının Highlight'ı bir TL;DR gibi çalışır: daha uzun bir Summary ve Keywords'ün yanında en önemli noktayı veren tek bir satır. Başkasına iletmeden önce onu kaynakla karşılaştır.</p>""",
     faq=[
        ("TL;DR'ın açılımı ne?", "Too long; didn't read, yani \"çok uzun; okumadım\". Ya uzun bir metne tepki olarak ya da daha faydalı biçimde kısa bir özetin etiketi olarak kullanılır."),
        ("TL;DR kaba mı?", "Birine 'tl;dr' diye yanıt vermek kaba olabilir. Kendi uzun mesajına TL;DR eklemek ise genellikle yardımsever bulunur."),
        ("İş e-postasında TL;DR kullanabilir miyim?", "Gayriresmî iş ortamlarında evet. Resmî bağlamlarda 'Özet' ya da 'Sonuç olarak' genellikle daha iyi bir seçimdir."),
     ],
     related=["email", "how-long-should-a-summary-be", "extractive-vs-abstractive"]),

dict(key="note-taking-methods", kind="k3", lang="tr", path="/tr/rehber/not-alma-yontemleri/", emoji="\U0001F4DD",
     title="5 Not Alma Yöntemi: Cornell, Taslak, Zihin Haritası ve Fazlası",
     desc="Beş not alma yöntemini karşılaştır - Cornell, taslak, haritalama, tablo ve cümle yöntemi - ve notlarını öğrenebileceğin özetlere nasıl dönüştüreceğini öğren.",
     h1="Not alma yöntemleri karşılaştırması",
     intro="Not alma biçimin, notlarının sonradan ne kadar kolay özetlenip tekrar edileceğini belirler. İşte iyi bilinen beş yöntem, her birinin neye yaradığı ve notları faydalı özetlere nasıl dönüştüreceğin.",
     body="""<h2>1. Cornell yöntemi</h2>
<p>Cornell Üniversitesi'nde geliştirilen bu yöntem sayfayı üç alana böler: sağda geniş bir <b>notlar</b> sütunu, solda dar bir <b>ipucu</b> sütunu ve altta bir <b>özet</b> bölümü. Ders ya da okuma sırasında notlarını sağa yazarsın. Sonra ipucu sütununa sorular ya da anahtar kelimeler ekler ve en alta kısa bir özet yazarsın. Tekrar ederken notları kapatıp ipuçlarını ezberden yanıtlarsın.</p>
<p><b>En uygun olduğu durum:</b> çoğu ders, özellikle yerleşik bir kendini test etme ve özet istediğinde.</p>
<h2>2. Taslak (outline) yöntemi</h2>
<p>Ana konular solda, alt konular ve ayrıntılar onların altında içeriden. Okuması hızlıdır ve net bir hiyerarşi oluşturur.</p>
<p><b>En uygun olduğu durum:</b> iyi düzenlenmiş dersler ve ders kitapları. <b>Daha az uygun olduğu durum:</b> konular arasında atlayan hızlı tartışmalar.</p>
<h2>3. Haritalama (zihin haritaları, kavram haritaları)</h2>
<p>Ortaya ana konuyu yaz, ilgili fikirlere dallar çiz ve aralarında bağlantılar kur. Kavram haritaları bağlantıları adlandırır ("neden olur", "bir parçasıdır").</p>
<p><b>En uygun olduğu durum:</b> ilişkilerin önemli olduğu konular, beyin fırtınası ve görsel öğrenenler.</p>
<h2>4. Tablo yöntemi</h2>
<p>Önceden bildiğin kategoriler için sütunları olan bir tablo - örneğin kuramlar, önemli düşünürler, güçlü ve zayıf yönler.</p>
<p><b>En uygun olduğu durum:</b> birkaç öğeyi aynı özellikler üzerinden karşılaştırmak.</p>
<h2>5. Cümle yöntemi</h2>
<p>Her yeni fikir kendi numaralı satırını ya da kısa cümlesini alır. Basittir ve çok şeyi yakalar ama sonradan düzenlenmesi gerekir.</p>
<p><b>En uygun olduğu durum:</b> yapısını önceden tahmin edemediğin hızlı içerikler.</p>
<h2>Hızlı karşılaştırma</h2>
<div class="table-scroll"><table>
<tr><th>Yöntem</th><th>Ders sırasında hız</th><th>Tekrar kolaylığı</th><th>Yerleşik özet</th></tr>
<tr><td>Cornell</td><td>Orta</td><td>Yüksek</td><td>Var</td></tr>
<tr><td>Taslak</td><td>Orta</td><td>Yüksek</td><td>Yok</td></tr>
<tr><td>Haritalama</td><td>Orta</td><td>Orta</td><td>Kısmen (merkez)</td></tr>
<tr><td>Tablo</td><td>Hazırlıklıysan hızlı</td><td>Karşılaştırmalar için yüksek</td><td>Yok</td></tr>
<tr><td>Cümle</td><td>Hızlı</td><td>Düzenlenene kadar düşük</td><td>Yok</td></tr>
</table></div>
<h2>Elle mi, klavyeyle mi?</h2>
<p>İkisi de işe yarar. Klavyeyle yazmak daha hızlıdır ama kelimesi kelimesine dökme isteği uyandırır; bazı çalışmalar elle not alanların ilerledikçe yoğunlaştırmak zorunda kaldıkları için materyali daha fazla işlediğini öne sürer. Hangisini kullanırsan kullan, önemli olan her şeyi kopyalamak yerine fikirleri kendi cümlelerinle yazmaktır.</p>
<h2>Notlardan özete</h2>
<ol class="checks">
<li>Notlarını bir gün içinde gözden geçir.</li>
<li>Boşlukları doldur ve belirsiz kısaltmaları düzelt.</li>
<li>Ana soruyu ya da temayı en üste yaz.</li>
<li>Cornell yöntemindeki gibi en alta birkaç cümlelik bir özet yaz.</li>
<li>Kendini test etmek için sorular ve anahtar kelimeler ekle.</li>
</ol>
<div class="example"><b>Örnek</b><p><i>Orijinal notlar (uydurma, cümle yöntemi):</i> "1. Su döngüsü = suyun sürekli hareketi. 2. Okyanuslardan, göllerden buharlaşma. 3. Yoğunlaşma bulutları oluşturur. 4. Yağış - yağmur, kar. 5. Nehirlerde, yeraltı suyunda toplanma, denize geri dönüş."</p><p><i>Özet:</i> Su döngüsü suyu buharlaşma, bulutlara yoğunlaşma, yağış ve toplanma yoluyla sürekli hareket ettirir ve sonunda su denize geri döner.</p></div>
<h2>Uygulamanın yeri</h2>
<p>Notlarını klavyeyle yazıyorsan onları iPhone ya da iPad'de Text Summary'ye yapıştırıp bir Summary, Highlight ve Keywords alabilir, sonra Keywords'ü kendini test etmek için ipucu olarak kullanabilirsin. Sonuç tarihiyle Summary Records'a kaydedilir. En iyi öğrenme aracı yine kendi özetindir; uygulamanın sürümünü karşılaştırmak ve boşlukları doldurmak için kullan. Daha fazlası için <a href="/tr/ozetle/ders-notlari/">ders notlarını özetlemek</a> rehberine bak.</p>""",
     faq=[
        ("En iyi not alma yöntemi hangisi?", "Tek bir en iyi yöntem yok. Cornell güçlü bir çok yönlü yöntemdir; taslak yapılandırılmış içeriğe, haritalama bağlantılı fikirlere, tablo ise karşılaştırmalara uyar."),
        ("Elle mi yoksa dizüstü bilgisayarda mı not almalıyım?", "Fikirleri kendi cümlelerinle yoğunlaştırdığın sürece ikisi de işe yarar. Her şeyi kelimesi kelimesine yazmaktan kaçın."),
        ("Notlarımı ne sıklıkla tekrar etmeliyim?", "Dersten kısa süre sonra, ardından birkaç gün ve bir hafta sonra gibi giderek artan aralıklarla yeniden."),
     ],
     related=["lecture-notes", "students", "how-to-find-keywords"]),

dict(key="check-ai-summaries", kind="k3", lang="tr", path="/tr/rehber/yapay-zeka-ozetini-kontrol-etme/", emoji="✅",
     title="Yapay Zekâ Özeti Doğru mu? Kontrol Listesi",
     desc="Yapay zekâ özetleri ayrıntı kaçırabilir ya da bilgi uydurabilir. Bilgileri, sayıları, alıntıları, atıfları ve tonu orijinalle doğrulamak için kontrol listesi.",
     h1="Yapay zekâ özeti nasıl kontrol edilir",
     intro="Yapay zekâ özetleyicileri zaman kazandırır, ama önemli koşulları atlayabilir, fikirleri birleştirebilir ya da kaynağın hiç söylemediği şeyleri ifade edebilir. Birkaç dakikalık kontrol, sorunların çoğunu notlarına, ödevine ya da gelen kutuna ulaşmadan yakalar.",
     body="""<h2>Yapay zekâ özetleri neden yanılır</h2>
<p>Soyutlayıcı yapay zekâ özetleyicileri, çok büyük miktarda yazıdan öğrenilmiş örüntülere dayanarak yeni metin üretir. Çoğu zaman sonuç makul bir yoğunlaştırmadır, ama tipik hata türleri şunlardır:</p>
<ul>
<li><b>Atlama:</b> bir istisnayı, bir sınırlılığı ya da bir argümanın öbür tarafını dışarıda bırakmak.</li>
<li><b>Abartma:</b> "azaltabilir", "azaltır"a dönüşür; bir korelasyon nedenselliğe dönüşür.</li>
<li><b>Yanlış atıf:</b> bir eleştirmenin görüşü yazarınki gibi sunulur ya da bir alıntı yanlış kişiye verilir.</li>
<li><b>Sayı hataları:</b> yanlış rakamlar, birimler, tarihler ya da dönemler.</li>
<li><b>Uydurma:</b> kaynakta hiç bulunmayan akıcı ifadeler; bunlara genellikle halüsinasyon denir.</li>
<li><b>Kaybolan ton:</b> ironi, mizah ya da belirsizliğin tarafsız ifadelere düzleştirilmesi.</li>
</ul>
<h2>Kontrol listesi</h2>
<ol class="checks">
<li><b>Ana fikir:</b> özetin merkezî noktası yazarın teziyle örtüşüyor mu? Kaynakta onu destekleyen cümleyi bul.</li>
<li><b>Sayılar ve tarihler:</b> her rakamı birimler ve zaman aralıkları dahil orijinalle karşılaştır.</li>
<li><b>İsimler ve alıntılar:</b> kişiler, kurumlar ve alıntılanan sözler tam olarak doğru mu?</li>
<li><b>Çekinceler:</b> "olabilir", "bazı", "ön" ya da "bu örneklemde" gibi ifadeler korunmuş mu?</li>
<li><b>Atıf:</b> iddialar hâlâ onları dile getirene atfediliyor mu?</li>
<li><b>Denge:</b> kaynak birkaç görüş sunuyorsa özet de sunuyor mu?</li>
<li><b>Fazlası yok:</b> her ifadenin kaynağı bulunabiliyor mu? Bulunamayanı sil ya da doğrula.</li>
<li><b>Amaca uygunluk:</b> uzunluk ve ayrıntı, onu nasıl kullanacağına uygun mu?</li>
</ol>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma):</i> "İki okulda yapılan küçük bir pilot uygulamada, yeni okuma programını kullanan öğrenciler dönem boyunca kullanmayanlardan biraz daha fazla kitap okudu. Araştırmacılar, okulların pilot uygulamaya gönüllü olarak katıldığı ve diğerlerinden farklı olabileceği konusunda uyarıyor."</p><p><i>Hatalı, yapay zekâ tarzı özet:</i> "Yeni okuma programı öğrencilerin daha fazla kitap okumasını sağlıyor."<br><i>Düzeltilmiş özet:</i> İki okulluk küçük bir pilot uygulamada okuma programındaki öğrenciler biraz daha fazla kitap okudu; ancak gönüllü okullar tipik olmayabilir.</p></div>
<h2>Hızlı teknikler</h2>
<ul>
<li>Tarayıcının ya da uygulamanın bul işleviyle özetteki önemli terimleri ve sayıları <b>kaynakta ara</b>.</li>
<li>Orijinalin <b>sonuç ve sınırlılıklar bölümlerini oku</b> - yapay zekânın en çok sıkıştırdığı kısımlar bunlardır.</li>
<li><b>Çıkarımsal bir özetle karşılaştır.</b> Ücretsiz <a href="/tr/metin-ozetleme/">online metin özetleme</a> aracımız önemli cümleleri kaynağın kendi sözleriyle gösterir; yapay zekâ özeti bu cümlelerin vurgulamadığı bir şeyi vurguluyorsa daha yakından bak.</li>
<li>Yalnızca orada olanın doğru olup olmadığını değil, <b>neyin eksik olduğunu da sor</b>.</li>
</ul>
<h2>Kontrol en çok ne zaman önemlidir</h2>
<div class="table-scroll"><table>
<tr><th>Düşük risk</th><th>Yüksek risk</th></tr>
<tr><td>Bir makaleyi okuyup okumamaya karar vermek</td><td>Kaynak göstereceğin ya da teslim edeceğin her şey</td></tr>
<tr><td>Kişisel hatırlatmalar</td><td>Sağlık, hukuk ya da finans bilgileri</td></tr>
<tr><td>Bir bültenin özünü kavramak</td><td>İş arkadaşlarıyla ya da müşterilerle paylaşılan özetler</td></tr>
</table></div>
<p>Yüksek riskli kullanımlarda orijinalin ilgili kısımlarını kendin oku; sağlık, hukuk ya da finansla ilgili kararlarda yetkin bir uzmana danış.</p>
<h2>Text Summary'yi dikkatli kullanmak</h2>
<p>Text Summary, iPhone ya da iPad'de yapıştırdığın her metin için bir Summary, Highlight ve Keywords verir. Keywords hızlı bir ilk kontroldür - orijinaldeki önemli bir kavram eksikse özet onu atlamış olabilir. Bir sonuca güvenmeden önce yukarıdaki kontrol listesini kullan, özeti değil orijinal kaynağı göster ve okulunun ya da işvereninin yapay zekâ kurallarına uy.</p>""",
     faq=[
        ("Yapay zekâ özetleri güvenilir mi?", "Çoğu zaman faydalıdırlar ama doğrulukları garanti değildir. Önemli bilgileri, sayıları, alıntıları ve sonuçları kaynakla karşılaştır."),
        ("Bir özette yapay zekâ halüsinasyonu nedir?", "Kaynak metin tarafından desteklenmeyen akıcı bir ifade - örneğin uydurma bir rakam ya da yazarın hiç varmadığı bir sonuç."),
        ("Bir yapay zekâ özetini kaynak gösterebilir miyim?", "Özetlediğin orijinal eseri kaynak göster. Bazı kurumlar ayrıca yapay zekâ desteği aldığını belirtmeni ister."),
     ],
     related=["extractive-vs-abstractive", "summarize-without-plagiarism", "research-paper"]),

dict(key="summarize-without-plagiarism", kind="k3", lang="tr", path="/tr/rehber/intihalsiz-ozet-yazma/", emoji="\U0001F6E1️",
     title="İntihal Yapmadan Özet Nasıl Yazılır: Pratik Rehber",
     desc="Bir kaynağı intihal yapmadan özetle: anladığından yola çıkarak yaz, yamalı yazımdan kaçın, doğru kaynak göster, yapay zekâyı kurum kurallarına göre kullan.",
     h1="İntihal yapmadan özet nasıl yazılır",
     intro="Başkasının çalışmasını özetlemek, kelimeler senin, emek onların olduğu sürece akademik ve profesyonel yazıda meşru ve beklenen bir şeydir. Bu alışkanlıklar özetlerini çizginin açıkça doğru tarafında tutar.",
     body="""<h2>Bir özette ne intihal sayılır?</h2>
<p>İntihal, başkasının sözlerini ya da fikirlerini kendininmiş gibi sunmaktır. Özetlerde en sık üç biçimde görülür:</p>
<ul>
<li><b>Kaynak göstermemek:</b> bir kaynağın fikirlerini adını anmadan özetlemek.</li>
<li><b>Kopyalanmış ifadeler:</b> kaynak gösterilse bile ifadeleri ya da cümleleri tırnak işareti olmadan yeniden kullanmak.</li>
<li><b>Yamalı yazım:</b> orijinal cümle yapısını koruyup eş anlamlı kelimeler yerleştirmek.</li>
</ul>
<p>Bir yapay zekâ aracının ürettiği metni kendi yazın olarak teslim etmek de kurumuna bağlı olarak akademik dürüstlük kurallarını çiğneyebilir.</p>
<h2>Kopyalamayı önleyen bir yöntem</h2>
<ol class="checks">
<li><b>Anlayana kadar oku.</b> Açıklayamadığın şeyi kendi cümlelerinle özetleyemezsin.</li>
<li><b>Notlarını kendi cümlelerinle al,</b> kopyaladığın her birebir ifadeyi tırnak işareti ve sayfa numarasıyla işaretle.</li>
<li><b>Kaynağı kapat</b> ve özeti notlarından ve hafızandan yaz.</li>
<li>Doğruluk ve ifadelerinin istemeden kaynağa benzeyip benzemediği için <b>orijinalle karşılaştır</b>.</li>
<li><b>Kaynağı</b> istenen biçimde, hem metin içinde hem de kaynakçada <b>göster</b>.</li>
</ol>
<h2>Yamalı yazım ve gerçek özet</h2>
<div class="example"><b>Örnek</b><p><i>Orijinal (uydurma):</i> "Mahalle bostanları, sakinlere buluşabilecekleri, iş birliği yapabilecekleri ve çevreleriyle gurur duyabilecekleri ortak bir alan sunarak mahalleleri güçlendirebilir."</p><p><i>Yamalı yazım (kaçın):</i> Mahalle bostanları, yerel halka toplanabilecekleri, ortak çalışabilecekleri ve çevreleriyle övünebilecekleri paylaşılan bir alan sağlayarak mahalleleri sağlamlaştırabilir.<br><i>Gerçek özet:</i> Yazara göre mahalle bostanları komşuları bir araya getirmeye yardım ediyor.</p></div>
<p>Yamalı yazım orijinali kelime kelime izler. Özet ise fikri yoğunlaştırır ve onu yeni bir yapıyla, atıf yaparak ifade eder.</p>
<h2>Özetlerde kaynak göstermek</h2>
<div class="table-scroll"><table>
<tr><th>Durum</th><th>Ne yapmalı</th></tr>
<tr><td>Bütün bir kaynağı özetlemek</td><td>Yazarı ve yılı (ya da kullandığın biçimdeki karşılığını) belirt ve kaynakçaya ekle</td></tr>
<tr><td>Belirli bir bölümü özetlemek</td><td>Kullandığın biçim öneriyorsa sayfa ya da bölüm numarası ekle</td></tr>
<tr><td>Kendine özgü bir ifadeyi korumak</td><td>Onu tırnak içine al ve kaynak göster</td></tr>
<tr><td>Genel bilgi</td><td>Herkesçe bilinen bilgiler genellikle kaynak gerektirmez; emin değilsen kaynak göster</td></tr>
</table></div>
<h2>Gönderme ifadeleri yardımcı olur</h2>
<p>"Yılmaz, ... olduğunu savunuyor" ya da "Rapora göre..." gibi ifadeler hangi fikirlerin kaynaktan geldiğini açıkça gösterir ve senin katkını da daha görünür kılar. Bunları başta kullan; daha uzun özetlerde okura belli aralıklarla hatırlat.</p>
<h2>Yapay zekâ araçları ve akademik dürüstlük</h2>
<ul>
<li>Değerlendirilecek çalışmalarda yapay zekâ özetleyicileri kullanmadan önce dersinin ya da kurumunun politikasını kontrol et.</li>
<li>Yapay zekâ kullanımına izin veriliyorsa belirtme yükümlülüklerine uy.</li>
<li>Fikirler için özetleme aracını değil, orijinal kaynağı göster.</li>
<li>Özeti kaynakla doğrula - hatalardan sen sorumlusun.</li>
<li>Benzerlik tarama programlarının ve öğretmenlerin senin yazına benzemeyen metinleri işaretleyebileceğini unutma.</li>
</ul>
<h2>Text Summary'nin yeri</h2>
<p>iPhone ve iPad'deki Text Summary metinleri hızla anlamana yardım etmek için tasarlanmıştır: bir okuma metnini yapıştır, bir Summary, Highlight ve Keywords al. Bu şekilde - kendi özetini notlarından yazmadan önce ana fikri kavramak için - kullanıldığında öğrenmeyi destekler. Çıktısını değerlendirilecek bir çalışmaya kopyalamaya izin verilmeyebilir; bu yüzden kurumunun kurallarına uy. Ayrıca bkz. <a href="/tr/rehber/ozet-ve-parafraz-farki/">özet ve parafraz farkı</a>.</p><p>Bir şeyin kaynak gerektirip gerektirmediğinden emin değilsen öğretmenine sor ya da kurumunun akademik dürüstlük yönergelerine bak; fazla kaynak göstermek nadiren sorun olur, az göstermek ise çoğu zaman olur.</p>
""",
     faq=[
        ("Kendi cümlelerimi kullandıysam da özet için kaynak göstermem gerekir mi?", "Evet. Kelimeler senin ama fikirler kaynağın; bu yüzden kaynak göstermek zorunludur."),
        ("Yamalı yazım nedir?", "Bir pasajın yapısını koruyup kelimelerini eş anlamlılarıyla değiştirerek yeniden yazmak. Pek çok kurum bunu intihal sayar."),
        ("İntihal tarama programı yapay zekâ özetlerini tespit edebilir mi?", "Bazı araçlar dener, ama güvenilirlikleri değişir. Tespit edilsin ya da edilmesin, kurumunun yapay zekâ kullanımına ilişkin politikasına uy."),
     ],
     related=["summary-vs-paraphrase", "check-ai-summaries", "students"]),
]
