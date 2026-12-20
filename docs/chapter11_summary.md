# Fəsil 11: Kodun Test Edilməsi (Python Crash Course)

## 1. Məqsəd
Avtomatlaşdırılmış testləşdirmə layihə böyüdükcə yeni funksiyalar əlavə edərkən köhnə kodun təsadüfən pozulmadığını (regression) dərhal yoxlamağa imkan verir. Hər dəyişiklikdən sonra oyunu əllə oynayıb yoxlamaq əvəzinə, testlər saniyələr içində nəticə verir.

## 2. Əsas Terminlər
- **Unit test (Vahid testi):** Bir funksiyanın və ya metodun tək bir davranışını yoxlayan test.
- **Test case (Test dəsti):** Müəyyən bir obyektin bütün əsas hallarını yoxlayan unit testlər qrupu.
- **Full coverage (Tam əhatə):** Kodun bütün mümkün istifadə hallarını və sərhəd vəziyyətlərini əhatə edən test dəsti.
- **unittest.TestCase:** Python-un standart test sinfi; öz test siniflərimiz bu sinifdən miras alır.
- **Assert metodları:**
  - `assertEqual(a, b)` — `a == b` olduğunu yoxlayır.
  - `assertNotEqual(a, b)` — `a != b` olduğunu yoxlayır.
  - `assertTrue(x)` / `assertFalse(x)` — ifadənin `True` və ya `False` olduğunu yoxlayır.
  - `assertIn(item, list)` / `assertNotIn(item, list)` — elementin siyahıda olub-olmadığını yoxlayır.
- **setUp():** Hər test metodundan əvvəl avtomatik işləyən və ortaq obyektləri (məsələn: `Settings`, `GameStats`) hazırlayan metod.

## 3. Kitabdakı Nümunələr
- **Funksiyanın testi (`get_formatted_name`):** Müxtəlif arqumentlərlə (2 və ya 3 sözlü ad) çağırılaraq qaytarılan nəticənin gözlənilən mətnə bərabərliyi yoxlanılır.
- **Sinfin testi (`AnonymousSurvey`):** `setUp()` ilə obyekt yaradılır, cavablar əlavə olunur və `assertIn()` ilə cavabların saxlandığı təsdiqlənir.
- **Uğursuz test (Failing test):** Test `FAIL` verəndə xəta mesajı məhz hansı sətirdə və niyə problem çıxdığını göstərir; bu da kodu düzəltməyə birbaşa istiqamət verir.

## 4. Layihədə Tətbiq Planı
- **`Settings.increase_speed()`:** Səviyyə artdıqda sürət əmsallarının və xal dəyərinin böyüdüyünü yoxlamaq.
- **`GameStats.reset_stats()`:** Oyun sıfırlandıqda `ships_left`, `score` və `level` dəyərlərinin başlanğıc qiymətlərə qayıtdığını yoxlamaq.
- **`Alien.check_edges()`:** Yadplanetli ekranın sağ/sol kənarına çatdıqda `True`, mərkəzdə `False` qaytardığını yoxlamaq.
- **Xüsusi ssenari məntiqi:** Dalğa artdıqca düşmən canının (HP) düzgün miqyaslandığını yoxlamaq.
