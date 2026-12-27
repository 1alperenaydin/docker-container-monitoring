# Docker Container Monitoring

Üsküdar Üniversitesi Dağıtık Sistemler, Bulut Bilişimi ve Mimarisi dersi yüksek lisans final projesidir.

Docker üzerinde çalışan bir uygulama konteynerinin CPU ve bellek kullanımını gerçek zamanlı olarak izlemek, kaynak kullanım metriklerini PostgreSQL veritabanına kaydetmek ve elde edilen verileri grafiklerle analiz etmek amacıyla geliştirilmiştir.

## Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Docker | Konteynerleştirme |
| Docker Compose | Konteyner yönetimi |
| Python | Uygulama geliştirme ve metrik toplama |
| cAdvisor | Konteyner kaynak kullanımının izlenmesi |
| PostgreSQL | Metriklerin saklanması |
| Matplotlib | Verilerin görselleştirilmesi |
| Ubuntu | İşletim sistemi |
| VirtualBox | Sanallaştırma |

## Sistem Mimarisi

Sistem dört temel konteynerden oluşmaktadır.

- **app-container:** Belirli aralıklarla CPU ve bellek tüketimi oluşturan Python uygulaması.
- **cadvisor:** Uygulama konteynerinin kaynak kullanımını gerçek zamanlı olarak izleyen servis.
- **collector-container:** cAdvisor API üzerinden metrikleri toplayarak PostgreSQL veritabanına kaydeden Python uygulaması.
- **postgres-container:** Toplanan metriklerin saklandığı PostgreSQL veritabanı.

## Metrik Toplama

Uygulama konteynerine ait CPU ve bellek metrikleri yaklaşık 5 saniyelik aralıklarla cAdvisor API üzerinden alınarak PostgreSQL veritabanındaki `metrics` tablosuna kaydedilmektedir.

Her kayıt aşağıdaki bilgileri içermektedir.

- Zaman bilgisi
- Konteyner adı
- CPU kullanımı
- Bellek kullanımı

## Sistem Ekran Görüntüleri

### Docker Konteynerleri

![Docker Konteynerleri](images/docker_ps.png)

### Metrik Toplama Günlükleri

![Metrik Toplama Günlükleri](images/collector_logs.png)

## cAdvisor ile Kaynak İzleme

### CPU Kullanımı

![cAdvisor CPU](images/cadvisor_cpu.png)

### Bellek Kullanımı

![cAdvisor Memory](images/cadvisor_memory.png)

## Grafikler ve Analiz

PostgreSQL veritabanında saklanan metrikler Python ve Matplotlib kullanılarak görselleştirilmiştir.

### CPU Kullanımının Zamana Göre Değişimi

![CPU Kullanımı](images/cpu_usage.png)

Uygulamanın yoğun hesaplama yaptığı dönemlerde CPU tüketimi artarken bekleme dönemlerinde azalmaktadır. Grafik, ardışık ölçümler arasındaki CPU süresi farkını göstermektedir.

### Bellek Kullanımının Zamana Göre Değişimi

![Bellek Kullanımı](images/memory_usage.png)

Uygulamanın büyük veri listeleri oluşturmasıyla bellek kullanımı artmakta, bu listelerin silinmesiyle birlikte azalmaktadır.

## Sonuç

Bu proje kapsamında Docker konteynerlerinin kaynak kullanımları cAdvisor ile izlenmiş, elde edilen metrikler PostgreSQL veritabanında saklanmış ve Python ile görselleştirilmiştir.

Uygulamanın yoğun çalışma ve bekleme dönemlerinin CPU ve bellek tüketimi üzerindeki etkileri gözlemlenmiştir.
