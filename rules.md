# ARIAC Dark Factory - Geliştirme Kuralları ve Adımlar

## Genel Kurallar
- ✅ Her adım tamamlandıktan sonra işaretlenecek
- ⏳ Şu anki adım işaretlenecek
- ❌ Atlanacak adım yok
- 🔄 Aynı anda birden fazla adım yapılmayacak
- 📝 Her adım tamamlandığında test edilecek ve doğrulanacak

---

## Adım 1: Sistem Kurulumu ✅
**Durum:** Tamamlandı

**Yapılanlar:**
- ✅ ARIAC repository'si klonlandı
- ✅ ROS 2 Jazzy environment kuruldu
- ✅ Tüm bağımlılıklar yüklendi
- ✅ Simülasyon ortamı çalışıyor
- ✅ Robot kollar (inspection_robot_1, inspection_robot_2, assembly_robot_1, assembly_robot_2, gantry_welder) görünüyor
- ✅ AGV'ler (agv1, agv2, agv3) görünüyor
- ✅ Conveyor sistemleri görünüyor
- ✅ Tüm fabrika bileşenleri spawn oluyor

**Test:** Simülasyon başarıyla çalışıyor, tüm robotlar görünüyor.

---

## Adım 2: Robot Kol Hareket Kontrolü ⏳
**Durum:** Başlanacak

**Alt Adımlar:**
- [x] 2.1. Her robot kol için ROS 2 controller yapılandırması kontrolü ✅
- [x] 2.2. Joint state publisher ve joint trajectory controller kurulumu ✅
- [x] 2.3. Her robot kol için workspace (çalışma alanı) sınırlarının belirlenmesi ✅
- [ ] 2.3. Her robot kol için workspace (çalışma alanı) sınırlarının belirlenmesi
  - [ ] inspection_robot_1 için maksimum/minimum joint limitleri
  - [ ] inspection_robot_2 için maksimum/minimum joint limitleri
  - [ ] assembly_robot_1 için maksimum/minimum joint limitleri
  - [ ] assembly_robot_2 için maksimum/minimum joint limitleri
  - [ ] gantry_welder için maksimum/minimum joint limitleri
- [ ] 2.4. Her robot kol için basit hareket testleri (tek joint hareketi)
- [ ] 2.5. Her robot kol için koordinat bazlı hareket (forward/inverse kinematics testi)
- [ ] 2.6. Gazebo'da her robot kolun hareketini görsel olarak doğrulama
- [ ] 2.7. Robot kolların birbirinden bağımsız çalıştığını doğrulama

**Beklenen Sonuç:** Her robot kol bağımsız olarak hareket edebilmeli, joint limitleri içinde kalmalı ve Gazebo'da görsel olarak hareketleri görülebilmeli.

**Test Komutları:**
- Joint state kontrolü: `ros2 topic echo /<robot_name>/joint_states`
- Controller durumu: `ros2 control list_controllers`
- Manuel hareket: `ros2 run <package> <controller_node>`

---

## Adım 3: AGV Kontrolü
**Durum:** Beklemede

**Alt Adımlar:**
- [ ] 3.1. AGV modellerinin ve mevcut controller'larının incelenmesi
- [ ] 3.2. Renkli şerit algılama sistemi tasarımı
  - [ ] Gazebo'da renkli şeritlerin (yeşil, kırmızı, sarı) konumlarının belirlenmesi
  - [ ] AGV'lerin altına kamera veya renk sensörü eklenmesi
- [ ] 3.3. Şerit takip algoritması geliştirme
  - [ ] Görüntü işleme veya sensör verisi işleme
  - [ ] PID controller veya benzeri kontrol algoritması
- [ ] 3.4. AGV hareket controller'ı oluşturma
  - [ ] Hız kontrolü
  - [ ] Yön kontrolü (şerit takibi)
  - [ ] Durma mekanizması (hedefe ulaşınca)
- [ ] 3.5. Her AGV için test (agv1, agv2, agv3)
- [ ] 3.6. AGV'lerin birbirinden bağımsız çalıştığını doğrulama
- [ ] 3.7. AGV'lerin çarpışma önleme mekanizması (opsiyonel)

**Beklenen Sonuç:** AGV'ler renkli şeritleri takip ederek istenen konumlara gidebilmeli.

**Test Senaryoları:**
- AGV1 yeşil şeridi takip ederek assembly area'ya gitmeli
- AGV2 kırmızı şeridi takip ederek inspection area'ya gitmeli
- AGV3 sarı şeridi takip ederek belirlenen konuma gitmeli

---

## Adım 4: Conveyor Kontrolü
**Durum:** Beklemede

**Alt Adımlar:**
- [ ] 4.1. Conveyor sistemlerinin incelenmesi
  - [ ] Inspection conveyor
  - [ ] Assembly conveyor
- [ ] 4.2. Conveyor hız kontrolü
  - [ ] ROS 2 topic/service ile hız ayarlama
  - [ ] Sürekli hareket sağlama
- [ ] 4.3. Break Beam (Işın Kesici) Sensörleri
  - [ ] Robot kol çalışma alanlarına RaySensor (Lidar tek ışınlı) yerleştirme
  - [ ] Conveyor sonuna RaySensor yerleştirme
  - [ ] Sensör verilerini ROS 2 topic olarak yayınlama
- [ ] 4.4. Break Beam Subscriber ve Conveyor Kontrolü
  - [ ] Nesne ışını kestiğinde conveyor'ı durduran subscriber yazma
  - [ ] Robot kol işlemi tamamlandığında conveyor'ı tekrar başlatma
- [ ] 4.5. Robot kol için hedef konumların belirlenmesi
  - [ ] Her robot kol için conveyor üzerindeki erişim noktaları
  - [ ] Açı değerlerinin hesaplanması (inverse kinematics)
- [ ] 4.6. Işık sensörleri ekleme
  - [ ] Robot kol çalışma alanlarına ışık sensörleri
  - [ ] Sensör verilerini ROS 2 topic olarak yayınlama
- [ ] 4.7. Otomatik yükleme sistemi
  - [ ] Conveyor'dan gelen nesneyi algılama
  - [ ] Robot kolun nesneyi alması
  - [ ] AGV'ye yükleme

**Beklenen Sonuç:** Conveyor sürekli çalışmalı, nesne algılandığında durmalı, robot kol nesneyi almalı ve AGV'ye yüklemeli.

**Test Senaryoları:**
- Conveyor sürekli hareket etmeli
- Nesne break beam'ı kestiğinde conveyor durmalı
- Robot kol nesneyi almalı
- Robot kol işlemi bitince conveyor tekrar başlamalı

---

## Adım 5: Fabrika Özelleştirmeleri
**Durum:** Beklemede

**Alt Adımlar:**
- [ ] 5.1. Mevcut fabrika yapısının analizi
- [ ] 5.2. Yeni bileşenler ekleme (gerekirse)
  - [ ] Yeni sensörler
  - [ ] Yeni robot standları
  - [ ] Yeni çalışma alanları
- [ ] 5.3. Konfigürasyon dosyalarının özelleştirilmesi
- [ ] 5.4. Performans optimizasyonu
- [ ] 5.5. Dokümantasyon güncellemesi

**Beklenen Sonuç:** Özelleştirilmiş, optimize edilmiş fabrika sistemi.

---

## Ek Önemli Adımlar

### Adım 6: Güvenlik ve Hata Yönetimi
**Durum:** Beklemede

**Alt Adımlar:**
- [ ] 6.1. Robot kol çarpışma önleme
- [ ] 6.2. AGV çarpışma önleme
- [ ] 6.3. Acil durdurma mekanizması
- [ ] 6.4. Hata durumlarında sistemin güvenli şekilde durması
- [ ] 6.5. Loglama ve hata raporlama

### Adım 7: Entegrasyon ve Test
**Durum:** Beklemede

**Alt Adımlar:**
- [ ] 7.1. Tüm sistemlerin birlikte çalışması
- [ ] 7.2. End-to-end test senaryoları
- [ ] 7.3. Performans testleri
- [ ] 7.4. Stres testleri (çoklu nesne, hızlı conveyor)
- [ ] 7.5. Sistem kararlılık testleri

### Adım 8: Dokümantasyon
**Durum:** Beklemede

**Alt Adımlar:**
- [ ] 8.1. Kod dokümantasyonu
- [ ] 8.2. Kullanım kılavuzu
- [ ] 8.3. API dokümantasyonu
- [ ] 8.4. Troubleshooting rehberi

---

## Notlar

### Önemli Dosyalar
- Launch dosyası: `ariac_gz/launch/ariac.launch.py`
- Robot URDF: `ariac_description/urdf/`
- Controller config: `ariac_description/config/`
- World dosyası: `ariac_gz/worlds/`

### Faydalı Komutlar
```bash
# Simülasyonu başlat
cd /home/omer/dark_factory_workspace/ariac
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 launch ariac_gz ariac.launch.py trial_config:=$(pwd)/example_trial.yaml user_config:=$(pwd)/example_user_config.yaml

# Topic listesi
ros2 topic list

# Node listesi
ros2 node list

# Service listesi
ros2 service list

# Controller durumu
ros2 control list_controllers
```

---

## İlerleme Takibi

**Tamamlanan Adımlar:** 1/8
**Şu Anki Adım:** 2 - Robot Kol Hareket Kontrolü
**Sonraki Adım:** 3 - AGV Kontrolü

**Son Güncelleme:** 2026-01-24
