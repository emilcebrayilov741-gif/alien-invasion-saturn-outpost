# Ssenari Sənədi: Alien Invasion — Saturn Outpost (2P Defense)

## I. Ssenari Təsviri

### 1. Məqsəd (Goal)
İki oyunçu (Attacker və Tank) birlikdə Saturn bazasındakı qülləni düşmən dalğalarından qorumalı, **10 000 xala** çataraq Boss döyüşünü aktivləşdirməli və mümkün qədər uzun müddət sağ qalmalıdır.

### 2. Qaydalar (Rules)
- **Rollara görə mexanika (`ship.py`, `bullet.py`):**
  - **Attacker:** Yüksək hücum gücünə malikdir, `E` düyməsi ilə güclü **Qırmızı Zoltraak** (Ultimate) atır.
  - **Tank:** Qülləni və komanda yoldaşını qorumaq üçün `Enter` düyməsi ilə can bərpası və **Frieren qalxanı** aktivləşdirir.
- **Düşmən və Boss (`alien.py`):** Düşmən dalğaları səviyyə artdıqca güclənir; 10 000 xalda Boss meydana çıxır.
- **Cərimə və dirilmə (`game_stats.py`):** Oyunçulardan biri məğlub olduqda 3 saniyəlik dirilmə vaxtı tətbiq olunur; qüllənin canı sıfırlandıqda oyun bitir.

### 3. Qərar Nöqtələri (Decision Points)
- **Ultimate vaxtı:** `E` (hücum) və `Enter` (qalxan/bərpa) qabiliyyətlərini adi dalğada sərf etmək, yoxsa Boss və sıx dalğaya saxlamaq.
- **Hədəf seçimi:** Sürətli təhlükəli düşmənləri əvvəl vurmaq, yoxsa qülləyə yaxınlaşan qrupu təmizləmək.
- **Mövqe seçimi:** Tankın önə çıxıb zərbəni öz üzərinə götürməsi ilə Attacker-in sərbəst atəş açması arasında koordinasiya.

### 4. Çətinlik Səviyyəsi (Difficulty Scaling)
Hər yeni dalğada `Settings.increase_speed()` və düşmən HP hesablaması vasitəsilə sürət, xal dəyəri və düşmənlərin dözümlülüyü mərhələli şəkildə artır, lakin 3 saniyəlik dirilmə və Tank-ın bərpa mexanikası balansı qoruyur.

### Texniki İnteqrasiya (Fəsil 12–14)
- `settings.py`, `alien_invasion.py` — oyun dövrəsi, sürət artımı, səs sintezi və qüllə parametrləri.
- `ship.py`, `game_stats.py`, `scoreboard.py` — 2 oyunçu sistemi, can/ultimate barları, dirilmə sayğacı və HUD.
- `alien.py`, `bullet.py` — dalğalar, Boss məntiqi, 4 tərəfli atəş və Zoltraak.

## II. Oyunçular Üçün Təlimat (1 Dəqiqəlik Bələdçi)
1. **Attacker:** Atəş üçün `Space`, Ultimate (Qırmızı Zoltraak) üçün `E`.
2. **Tank:** Atəş üçün `Shift`, Ultimate (Can bərpası + Frieren qalxanı) üçün `Enter`.
3. **Tam ekran:** `F11`.
4. **Qazanmaq / Yaşamaq:** Qülləni qoruyun, dalğaları təmizləyin, 10 000 xalda gələn Boss-u birlikdə məğlub edin.

## III. Koqnitiv Əsaslandırma (Bloom Taksonomiyası)
- **Təhlil (Analyze):** Oyunçular ekrandakı düşmən sıxlığını, qüllənin canını və Boss-un 4 tərəfli atəş trayektoriyasını analiz edib ilk hansı hədəfi vurmalı olduqlarını seçirlər.
- **Qiymətləndirmə (Evaluate):** Hər iki oyunçu risk və qazanc arasında qərar verir (məsələn: canı qorumaq üçün Tank-ın qalxanını indi işlətmək, yoxsa kritik dalğaya saxlamaq).
- **Yaratma (Create):** Sabit bir klikləmə şablonu işləmir; komanda hər dalğada öz hücum-müdafiə strategiyasını və Ultimate sinxronizasiyasını yenidən qurur.
