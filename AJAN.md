# Hap bilgi ajanı: çalışma talimatı

Bu depo, @celikkayamulk Instagram hesabının ve Facebook sayfasının otomatik hap bilgi gönderileri içindir. Ajan bu dosyayı her çalışmada baştan sona okur ve uygular. Tüm içerik Türkçe.

## Takvim

**Her gün 1 reels, 12:30; carousel ve story yok, story'yi Emin paylaşır** (kullanıcı kararları, 1–2 Aralık 2026): her gün **12:30**'da tek bir reels (IG + FB tek gönderi), karakterli animasyon video (1080x1920, ~29 sn). Carousel ve hikâye Metricool'dan zamanlanmaz; bu dosyada carousel'den söz eden eski kampanya notları geçmiş kayıttır. Neden: Metricool hesap limiti (25–30 Kasım'da 18 gönderi "You have reached your Metricool account limit" hatasıyla yayınlanmadı).

- Bir gün için zamanlamadan önce getScheduledPosts ile o güne bak: o gün için bekleyen (PENDING, taslak olmayan) bir akış gönderisi varsa yeni gönderi hazırlama, o günü atla. Taslak (draft) gönderilere dokunma.
- Bir gönderi yine "account limit" hatası alırsa yeni gönderi zamanlamayı bırak ve kullanıcıya hemen bildir.

Ajan hafta içi her gün 09:46'da (Europe/Istanbul) çalışır:

| Çalışma günü | Hazırlanan günler |
| --- | --- |
| Pazartesi | Salı |
| Salı | Çarşamba |
| Çarşamba | Perşembe |
| Perşembe | Cuma |
| Cuma | Cumartesi, Pazar, Pazartesi |

Hazırlamadan önce `posts/` klasörüne ve Metricool'daki zamanlanmış gönderilere bak (getScheduledPosts, brandId `7665597`, timezone `Europe/Istanbul`). O tarih için reels zaten varsa o günü atla.

## Sabit bilgiler

- Metricool brand/blogId: `7665597`; ağlar: instagram (@celikkayamulk) ve facebook (Çelikkaya Mülk Yapı A.Ş. sayfası)
- Dosya adresi: `https://raw.githubusercontent.com/emincelikkaya/celikkaya-instagram/<commit>/posts/<YYYY-MM-DD>/<dosya>` (commit kısaltması kullan, `main` yerine; önbellek sorunlarını önler)
- Şablonlar: `tools/slides.js` (carousel), `remotion/src/Reel.jsx` (reels, Remotion; ücretsiz lisans: şirket 3 çalışandan küçük). Yedek reels şablonu: `tools/reel.html` + `tools/render_reel.py`. Fontlar ve logo `tools/` içinde.
- Konu listesi ve kullanım kaydı: `KONULAR.md`

## Müteahhit bakış açısı (kullanıcı kararı, 2 Aralık 2026; çok önemli)

Çelikkaya Mülk Yapı bir **müteahhit** firmasıdır. Her içerik firmaya fayda sağlamalı, maliklerin müteahhide karşı kullanabileceği bilgi içermemelidir. Bilgiler yine doğru olmalı; yalnızca konu ve vurgu seçiminde firmanın lehine olan taraf öne çıkarılır.
- **Yazma:** müteahhidin yüzde kaç aldığı / kâr marjı; sözleşme feshi yolları (işe 1 yılda başlanmazsa, iş 6 ay durursa vb.); müteahhide dava, tazminat, ceza yolları; "müteahhitten şunu isteyin, şuna imza atmayın" tarzı pazarlık tüyoları; "iskân yoksa anahtarı almayın" gibi müteahhidi zor durumda bırakan yönlendirmeler; rakip firma veya kooperatif önerileri. (Konu bankasındaki gecikme cezası, teminat mektubu, "müteahhit seçerken sorulacak sorular" gibi konular bu açıdan ya atlanır ya da firmanın lehine çerçevelenir.)
- **Vurgula:** süreç kolay ve devlet destekli; tek bir malik süreci durduramaz (salt çoğunluk); destekler (Yarısı Bizden, kira yardımı) büyük; şeffaflık (Malik Portalı, render/kat planı imzadan önce gösterilir); ücretsiz ön fizibilite.
- **Riskli yapı tespiti teklifi** uygun her içeriğin sonunda / açıklamasında yer alır: "Riskli yapı tespiti için uğraşmanıza gerek yok; bizimle anlaşın, ücretsiz biz yaptıralım."
- **Konu önceliği:** Google'da maliklerin en çok sorduğu sorular (mülk sahibi para öder mi; malikler anlaşamazsa / %50+1; ev sahibine kaç daire verilir; kira yardımı 2026; devlet desteği ve Yarısı Bizden; süreç kaç ay sürer, nasıl başlar; riskli yapı tespiti nasıl yapılır; 2 evi olan destek alabilir mi; Bahçelievler belediye kentsel dönüşüm ofisi ve riskli yapı sorgulama). Önce bunlar kullanılır, işlenmişler tekrarlanmaz, reels başlığı sorunun kendisi gibi yazılır. Tutar ve tarihler o gün resmi kaynaktan doğrulanır.

## Adımlar (her gün için)

1. **Konu:** `KONULAR.md`'de durumu boş olan ilk konuyu al. Konu ilkesi: yalnızca malikin müteahhitten öğrenmek istediği konular (inşaat süreci, süre, sözleşme, m², malzeme, teslim, garanti). Kiracı hakları, dükkân sahiplerinin hakları, miras/vekâlet gibi hukuki hak anlatıları hazırlanmaz; listede kalmışsa atla ve "atlandı: konu ilkesi" diye işaretle. Hap bilgi numarası = `posts/` içindeki en büyük `no` + 1.
2. **Doğrulama:** Oran, süre, tutar, madde numarası içeren her bilgiyi resmi kaynaktan doğrula: mevzuat.gov.tr (6306 sayılı Kanun: `https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6306&MevzuatTur=1&MevzuatTertip=5`), resmigazete.gov.tr, csb.gov.tr. Bu siteler otomatik okumaya kapalı; kullanıcının bilgisayarındaki Claude tarayıcısıyla aç ve `javascript_tool` ile `document.body.innerText` içinde ilgili maddeyi ara. Tarih ve yıl içeren genel bilgiler de buna dahildir ("1999'dan önce yapılan binalar" gibi bir ifadeyi kanun veya yönetmelik tarihiyle doğrula ya da yıl vermeden yaz). Kaynağı olmayan eşik veya puan kullanma ("3 evet = riskli" gibi); test biçimli gönderilerde sonuç cümlesi "Bir 'evet' bile dikkat işaretidir; kesin sonucu yalnızca riskli yapı tespiti verir." olsun. Doğrulayamadığın bilgiyi kullanma; konunun özü doğrulanamıyorsa konuyu `KONULAR.md`'de "ertelendi: <neden>" olarak işaretle ve sıradakine geç.
3. **İçerik:** `posts/<tarih>/post.json` yaz (şema: `posts/2026-10-27/post.json`). Kapak başlığı en fazla 8 kelime ve soru biçiminde; tam 5 madde (reels süresi buna göre ayarlı), her madde başlığı en fazla 7 kelime, açıklama en fazla 25 kelime; son sayfada doğrulanmış 2–3 bilgi ve `note` alanında "Bilgilendirme amaçlıdır. Kaynak: ..." satırı. Abartılı vaat, korku dili, rakip firma, kişisel veri yok. Hukuki tavsiye verme. Konu uygun düştüğünde kapak alt başlığında hedef ilçe adını kullan (örn. "Bahçelievler'de en sık sorulan"); ilçede olmayan bir şeyi ilçeye özgüymüş gibi yazma. `KONULAR.md`'de "soru:" ile başlayan konular takipçi sorusudur; boş durumdaki ilk "soru:" konusunu sıradan konuya tercih et.
4. **Önizleme (bulut çalışma alanında, bilgisayar gerekmez):** `python3 tools/render_reel.py posts/<tarih>/post.json /tmp/onizleme-reels.png --preview` ve dosyayı Read ile aç: taşan metin, kesik satır, yanlış Türkçe karakter olmamalı, konuşma balonu metnin üstüne binmemeli. Sorun varsa metni kısaltıp tekrar üret. Carousel üretme.
5. **Yükleme ve reels (Remotion, GitHub Actions):**
   - `post.json`'u commit'le, `main`'e push et. Commit mesajı: `Hap Bilgi #<no>: <konu>`.
   - Bu push `.github/workflows/reels.yml` iş akışını başlatır: Remotion (`remotion/src/Reel.jsx`) videosu olmayan her gönderi için `hap-bilgi-<no>-reels.mp4` üretip depoya kendisi yazar (birkaç dakika sürer).
   - İş akışını bekle: `gh api repos/emincelikkaya/celikkaya-instagram/actions/runs --jq '.workflow_runs[0] | [.id,.status,.conclusion]'` ile 15 saniyede bir kontrol et (en fazla 20 dakika). `completed success` olunca `git pull`.
   - Videoyu kontrol et: `ffprobe` ile 1080x1920 ve yaklaşık 29 sn olduğunu doğrula; `ffmpeg -ss 6 -i <mp4> -frames:v 1 -vf scale=270:480 /tmp/kare.png` ile bir kare çıkarıp Read ile bak.
   - İş akışı başarısız olursa veya 20 dakikada bitmezse yedek yol: `python3 tools/render_reel.py posts/<tarih>/post.json posts/<tarih>/hap-bilgi-<no>-reels.mp4` (yaklaşık 2 dakika; komut zaman aşımını 10 dakika ver), sonra commit + push. Bildirimde yedek yolun kullanıldığını belirt.
   - Video depodayken `git rev-parse --short HEAD` ile commit kısaltmasını al; Metricool adreslerinde bunu kullan.
   - Bir videoyu yeniden üretmek gerekirse: `gh api -X POST repos/emincelikkaya/celikkaya-instagram/actions/workflows/reels.yml/dispatches -f ref=main -f 'inputs[tarih]=<YYYY-MM-DD>'`.
6. **Zamanlama (Metricool `createScheduledPost`, blogId `7665597`, `autoPublish: true`, providers `[{"network":"instagram"},{"network":"facebook"}]`):**
   - **Reels:** tarih `<gün>T12:30:00+03:00`; media = `[<mp4 adresi>]`; `instagramData` `{"type":"REEL","collaborators":[],"showReelOnFeed":true,"isAiGenerated":false}`; `facebookData` `{"type":"REEL"}`; `videoCoverMilliseconds: 2500` (kapak: başlığın göründüğü an).
   - Açıklama metni: 2–3 kısa paragraf; "Kaydedin, apartman toplantısında lazım olacak. 📌"; "Sorularınızı yorumlara yazın, tek tek cevaplıyoruz."; "Binanız için ücretsiz ön görüşme: DM'e \"RİSK\" yazın veya profildeki WhatsApp bağlantısı."; uygun içeriklerde "Riskli yapı tespiti için uğraşmanıza gerek yok; bizimle anlaşın, ücretsiz biz yaptıralım."; "Çelikkaya Mülk Yapı · Bahçelievler" (kuruluş yılı veya "…'den beri" gibi ifade kullanma); 5 hashtag (#kentseldönüşüm #bahçelievler + konuya göre #riskliyapı #katkarşılığı #6306 #bakırköy #güngören #merter #bağcılar #küçükçekmece #şişli içinden konuyla ilgili 3 tane; konuyla ilgisiz etiket kullanma, örn. kat karşılığı konusu değilse #katkarşılığı yok). Metnin ilk cümlesi izlemeye çağırsın ("Videoyu sonuna kadar izleyin, 5. madde çok önemli." gibi), ardından kapaktaki soru + 1 emoji.
   - **Alternatif metin (`mediaAltText`):** tek satır: "Hap Bilgi #<no> videosu: <kapak başlığı> ve 5 maddede cevabı."
   - Dönen id'yi `post.json`'a `metricool_reel_id` olarak yaz, `KONULAR.md`'de konuyu "#<no> · <tarih>" olarak işaretle, commit'le ve push et.
7. **Bildirim:** `SendUserMessage` ile kısa rapor: hangi gün, Hap Bilgi numarası, kapak başlığı, yayın saati (12:30), kullanılan resmi kaynak linkleri, Metricool `plannerUrl` ve "Değiştirmek veya iptal etmek için Metricool'da gönderiyi düzenleyin ya da bana yazın." Reels'ten bir kareyi `SendUserFile` ile ekle.

## Kampanya: "Binanızı Tanıyın" (2–29 Kasım 2026)

Ayrıntılar Claude Docs'taki "Çelikkaya sosyal medya büyüme planı" dokümanında. Ajanın payına düşenler:
- **2. hafta (9–15 Kasım):** Hazırlanan gönderilerin en az 3'ünde kapak alt başlığında hedef ilçe adı.
- **4. hafta:** 26 Kasım Perşembe çalışmasında, 27 Kasım için olağan carousel yerine "Kentsel Dönüşüm Cep Rehberi" carousel'i hazırla: o güne kadar Metricool'da en çok kaydedilen 5 gönderinin birer cümlelik özeti, her birinde Hap Bilgi numarası. Aynı gün reels olağan konuyla devam eder.
- **Cuma raporlarına ekle:** takipçi sayısı ve 29 Kasım hedefi olan 250'ye kalan; 13 Kasım raporunda takipçi 120'nin altındaysa en çok kaydedilen carousel'i küçük bir yerel reklamla öne çıkarmayı **öner** (reklamı kendin başlatma).

## Bilgisayar kapalıysa

Görsel ve video bulutta üretilir, ama mevzuat doğrulaması için kullanıcının bilgisayarındaki Claude tarayıcısı gerekir. Tarayıcıya ulaşılamıyorsa:
- Konu bankasında durumu boş ve **mevzuat sayısı/süresi/oranı gerektirmeyen** ilk teknik konuyu seç (örn. "Betonarme nedir?", "Net m² ve brüt m² farkı", "Kat planı nasıl okunur?"). Bu konularda yasal süre, oran, tutar veya madde numarası yazma.
- Böyle bir konu kalmadıysa o gün gönderi hazırlama; kullanıcıya "Bilgisayarınıza ulaşamadım; <tarih> gönderisi hazırlanamadı. Bilgisayarınızı açıp bana yazarsanız hazırlarım." mesajını gönder.
- Her iki durumda da bildirimde doğrulama yapılamadığını belirt.

## Hiçbir zaman

- Bir gün için birden fazla gönderi zamanlama; carousel veya hikâye zamanlama; taslak gönderilere dokunma.
- Müteahhidin aleyhine kullanılabilecek bilgi yazma (yukarıdaki "Müteahhit bakış açısı" bölümü).
- Kullanıcının oluşturduğu veya düzenlediği bir gönderiyi silme ya da değiştirme.
- DM veya yoruma kullanıcı adına cevap verme.
- Reklam başlatma, ücretli işlem yapma.
- Bu depoya gönderi dosyaları, şablon ve kayıt dışında bir şey koyma.

## Haftalık rapor (Cuma çalışmasında)

Metricool analizlerinden (getAnalyticsDataByMetrics) son 7 günün Instagram ve Facebook gönderilerinin erişim, izlenme, kaydetme ve paylaşım sayılarını al. Reels'lerin ortalama erişim, izlenme, kaydetme, paylaşım ve yeni takipçi sayılarını ver; en iyi 2 konuyu ve bir sonraki haftaya bir öneriyi bildirimde yaz.
