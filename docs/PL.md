[← GF75 Afterglow](../README.md) · [Specyfikacja](HARDWARE.md) · [OpenCore](OPENCORE.md) · [Testy](TESTS.md)

# macOS Tahoe na MSI GF75 Thin 10UEK-038XPL

Na tym laptopie pracują dwa układy graficzne. **Intel UHD 630 obsługuje matrycę 144 Hz**, a **RTX 3060 Laptop przekazuje obraz do telewizora przez HDMI**. Najpewniejszy sposób na obraz zewnętrzny to włączenie telewizora, wybranie wejścia HDMI i podłączenie kabla przed uruchomieniem MSI.

![Pulpit macOS Tahoe 26.6.2 na MSI, z usuniętymi danymi prywatnymi](images/tahoe.png)

## Mój egzemplarz

| Podzespół | Konfiguracja |
| --- | --- |
| Procesor | Intel Core i7-10750H, 6 rdzeni, 12 wątków, 2,6–5,0 GHz |
| Pamięć | 16 GB DDR4 2933 MHz w macOS. Katalogowo 8 GB DDR4-3200 |
| Dysk | 512 GB, GPT, Windows i macOS na jednym dysku. Partycja EFI ma 121,6 MB |
| Grafika | Intel UHD 630 oraz GeForce RTX 3060 Laptop z 6 GB GDDR6 |
| Matryca | AUO B173HAN04.9, 17,3″, Full HD, 144 Hz |
| Łączność | Intel AX201, Bluetooth, LAN ze sterownikiem RealtekRTL8111 |
| Porty | 3 × USB-A, USB-C, HDMI, RJ45, wejście mikrofonowe i wyjście słuchawkowe |
| Audio | Realtek ALC235, układ 29 w raporcie Codec-Info, HDAUniversal 1.0.18 |
| Urządzenia | Gładzik ELAN I²C, klawiatura z podświetleniem, kamera HD, dwa głośniki 2 W |
| Zasilanie | Fabrycznie 51 Wh oraz zasilacz 180 W. Akumulator w tym egzemplarzu nie trzyma ładunku |

## Co udało się uruchomić

- **System** — cichy start macOS, restart, uśpienie, wybudzenie i zachowany rozruch Windows.
- **Matryca** — suwak jasności wrócił po dodaniu `applbkl=1`.
- **Gładzik** — do działającego zestawu VoodooI2C dołączył VoodooInput.
- **USB i kamera** — własna mapa 12 portów logicznych obejmuje także obie orientacje USB-C. FaceTime wyświetla obraz.
- **Sieć** — działa Wi-Fi, Bluetooth i Ethernet. Na routerze TL-WR841N sprawdzono 100 Mb/s w pełnym dupleksie.
- **Współpraca z M1** — działa Handoff w Brave, kopiowanie tekstu z M1 na MSI i odbieranie obrazu z M1.
- **Dźwięk** — HDAUniversal obsługuje odtwarzanie i nagranie głosu w QuickTime.

## Co wymaga dopracowania

Podłączenie HDMI po zalogowaniu może skończyć się czarnym ekranem lub wylogowaniem. Przy klonowaniu widać było zbyt jasne kolory i nierówny ruch okien. Hub Baseus UCN3276 przesyła dane USB, ale nie udało się uzyskać obrazu na jego HDMI.

ChatGPT i Brave nie wyświetlają skutecznej prośby o dostęp do mikrofonu. [Zrzut ustawień i przebieg testów](TESTS.md) pokazują stan systemu. Przyczyna pozostaje otwarta. AirDrop jest poza zakresem obsługi używanego sterownika Wi-Fi, a Uniwersalne sterowanie czeka na potwierdzenie.

**Wydanie 1.0.1 zawiera dokumentację i zrzuty ekranu.** Sterowniki grafiki i audio są zainstalowane również w macOS. Sama kopia EFI nie odtworzyłaby tej konfiguracji. Eksperymentalna instalacja ma obniżony poziom ochrony systemu. Przed zmianami zachowaj prywatną kopię całej partycji EFI i sprawdzony nośnik ratunkowy.
