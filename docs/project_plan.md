# Layihə İdarəetmə Planı — Alien Invasion: Saturn Outpost

## 1. Vəzifə Bölgüsü və Komanda Rolları

| Komanda Üzvü | Rol | Cavabdeh Fayllar | Əsas İşlər |
| --- | --- | --- | --- |
| **Emil Cəbrayılov** | Sistem Memarı və Layihə Lideri | `alien_invasion.py`, `settings.py`, `game_functions.py`, `button.py`, `docs/project_plan.md` | Əsas oyun dövrəsi, səs sintezi, Boss musiqisi, Qüllə, GitHub Projects lövhəsi və koordinasiya |
| **Nihat Kərimli** | UI, Statistika və Ssenari Dizayneri | `ship.py`, `game_stats.py`, `scoreboard.py`, `docs/scenario_document.md` | 2 oyunçu sistemi, can/ulti barları, 3 san dirilmə, Frieren qalxanı və ssenari sənədi |
| **Harun Mikayılov** | Donanma və Toqquşma Mühəndisi | `alien.py`, `bullet.py` | Düşmən dalğaları, Boss (10 000 xal), 4 tərəfli atəş, qırmızı Zoltraak |
| **Hafis Babayev** | QA, Test və Resurs Mühəndisi | `tests/test_alien_invasion.py`, `docs/chapter11_summary.md`, `README.md`, qrafik/audio resurslar | İdarəetmə balansı, resursların toplanması, unit testlər və PR yoxlanışı |

## 2. Resurs Planı
- **İnsan resursları:** Hər komanda üzvü həftədə orta hesabla **4–6 saat** vaxt ayırıb (kodlaşdırma, test, sənədləşmə və komanda yoxlanışı).
- **Texniki resurslar:** Python 3.10+, Pygame, GitHub (repositoriya, budaqlar, Pull Request), GitHub Projects (`Alien Invasion Board`), Visual Studio Code / PyCharm.

## 3. Ara Mərhələlər və İş Qrafiki (Son Tarix: 20 Dekabr 2026)

| Ara Mərhələ | Daxili Tarix | Məsul Üzv(lər) | Təxmini Vaxt | Nəticə |
| --- | --- | --- | --- | --- |
| 1. Fəsil 11 oxu və test planı | 10 Dekabr 2026 | Hafis, Emil | 4 saat / nəfər | `chapter11_summary.md` və ilkin test strukturu |
| 2. Əsas mexanika və 2P sistemi | 14 Dekabr 2026 | Emil, Nihat | 6 saat / nəfər | Oyun dövrəsi, 2 oyunçu, can/ulti barları, qüllə |
| 3. Düşmən dalğaları, Boss və ssenari | 17 Dekabr 2026 | Harun, Nihat | 6 saat / nəfər | Boss (10 000 xal), Zoltraak, Frieren qalxanı, `scenario_document.md` |
| 4. Yekun QA, GitHub və lövhə auditi | 20 Dekabr 2026 | Bütün komanda | 3 saat / nəfər | Unit testlər, `.gitignore`, `requirements.txt`, Project Board və Blackboard təhvili |

## 4. Layihə İzləmə
- **Project Board:** https://github.com/users/emilcebrayilov741-gif/projects/1
- **İş axını:** Budaqlar (branches), Pull Request-lər və commit tarixçəsi ilə izlənir.
