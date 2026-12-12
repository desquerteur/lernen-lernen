# Hilfsmittel: Apps und Werkzeuge {#hilfsmittel}

Es gibt tausende Apps, die versprechen, dass du damit besser lernst, besser schläfst oder produktiver wirst. Die meisten machen vor allem eines: Sie kosten Zeit beim Einrichten und fühlen sich nach Fortschritt an. Man kann ganze Abende damit verbringen, To-do-Apps zu vergleichen, statt die To-dos zu erledigen.

Deshalb gilt in diesem Kapitel eine einfache Regel:

> **Ein Werkzeug ist nur so gut wie die Methode, die es dir leichter macht.**

Anki ist nicht gut, weil es eine App ist, sondern weil es dir zwei Methoden abnimmt, die nachweislich wirken: Abfragen und verteiltes Wiederholen (siehe [Kapitel 2](#lernmethoden)). Ein App-Blocker ist nicht gut, weil er schick aussieht, sondern weil er eine Entscheidung vorwegnimmt, die du in einem schwachen Moment sonst falsch treffen würdest.

Bevor du etwas installierst, stell dir drei Fragen:

1. **Welche Methode aus diesem Buch macht das Werkzeug leichter?** Wenn dir keine einfällt, brauchst du es wahrscheinlich nicht.
2. **Kostet es mehr Zeit, als es spart?** Einrichtung, Pflege, Herumspielen mit Einstellungen.
3. **Was kostet es wirklich?** Geld, aber auch Daten und Aufmerksamkeit. Viele Gratis-Apps verdienen daran, dass du *länger* in ihnen bleibst.

Alle Preise und Plattformen in diesem Kapitel habe ich am 4. Dezember 2026 auf den offiziellen Seiten nachgeschaut. Apps ändern sich schnell, schau also vor dem Kauf selbst nach.

## Warden+: Ablenkungen am Handy sperren {#warden}

Ich fange mit einem Werkzeug an, das mir besonders am Herzen liegt, weil ich selbst daran arbeite: **Warden+**.

Warden+ ist ein kostenloser, quelloffener **App- und Website-Blocker für Android** [@desquerteur2026wardenplus]. Er ist eine inoffizielle Weiterentwicklung (ein „Fork“) der App *Warden* von Christopher Laughlin [@laughlin2026warden]. Der Großteil der Grundlage, also die Architektur und der Sperr-Mechanismus, stammt vom ursprünglichen Projekt. Warden+ ergänzt Funktionen und Fehlerbehebungen. Die Idee dahinter steht schon im Untertitel des Projekts: *schwer abzuschalten, aber angenehm im Alltag.*

### Was Warden+ macht {#warden-funktionen}

- **Apps sperren:** Warden+ merkt über die Android-Bedienungshilfen (*Accessibility*), wenn eine gesperrte App im Vordergrund geöffnet wird, und zeigt stattdessen einen Sperrbildschirm. Statt einer harten Sperre geht auch eine **„achtsame Pause“**: Erst durchatmen, dann entscheiden, ob du die App wirklich öffnen willst. Auch einzelne Feeds wie Reels oder Shorts lassen sich sperren.
- **Websites sperren:** Ein lokaler Filter direkt auf dem Handy blockiert Websites in *allen* Browsern und Apps. Technisch läuft das über ein VPN auf dem Gerät, das nur die Adressanfragen (DNS) gesperrter Seiten abfängt. Laut Projekt verlässt dabei kein Datenverkehr das Handy über Warden+.
- **Sperrlisten importieren:** Fertige Listen, zum Beispiel StevenBlack/hosts mit rund 78.000 Domains, lassen sich aus einer Datei oder per Link laden und werden wöchentlich aktualisiert.
- **Zeitpläne:** wöchentliche Sperrzeiten (z. B. Montag bis Freitag 16–18 Uhr Lernzeit), Fokus-Sitzungen, „Sperren bis“ zu einem Zeitpunkt, einmalige Sperren über mehrere Tage.
- **„Nur erlauben“ und Kategorien:** alles sperren außer den Apps, die du wirklich brauchst, oder ganze Kategorien wie *alle Spiele*, auch neu installierte.
- **Schutz vor dir selbst:** Eine Sperre *lockern* (abschalten, löschen, Zeit verkürzen, Fokus früher beenden) geht nur mit PIN, nach einer Wartezeit von 15 Minuten, 1 Stunde oder 24 Stunden, oder erst ab einem bestimmten Datum. Eine Sperre *verschärfen* geht immer sofort. Strenge Fokus-Sitzungen lassen sich nicht vorzeitig beenden.
- **Statistik:** Nutzungszeit pro Tag, Woche und Monat mit Diagrammen und einem Zähler, wie oft eine Sperre gegriffen hat.
- **Datenschutz:** kein Konto, kein Abo, keine Werbung, keine Analyse-Daten. Statistiken bleiben auf dem Handy.

### Warum gerade diese Art von Werkzeug? {#warden-warum}

Der Trick an Warden+ ist nicht das Sperren an sich, sondern die **Verzögerung**. Du entscheidest in einem ruhigen Moment, was gesperrt wird, zum Beispiel am Sonntag beim Wochenplan. Dein müdes Ich am Dienstagabend kann diese Entscheidung nicht einfach mit zwei Fingertipps rückgängig machen.

Dass genau das wirkt, zeigt ein großes Feldexperiment von drei Ökonomen aus den USA [@allcott2022digital]. Sie gaben Erwachsenen eine App, mit der man sich selbst Limits für die zukünftige Bildschirmzeit setzen konnte. Ergebnis: Die Möglichkeit, sich selbst Limits zu setzen, **senkte die Nutzung deutlich**. Die Forscher deuten das als Zeichen für ein echtes Selbstkontrollproblem: Viele nutzen ihr Handy mehr, als sie es selbst eigentlich wollen, und unterschätzen, wie stark sich Gewohnheiten aufbauen.

Und es geht nicht nur um die Zeit, die man am Handy verbringt. Schon eine einzelne Benachrichtigung, auf die man *nicht* reagiert, verschlechtert die Konzentration bei einer Aufgabe messbar [@stothart2015notification]. Mehr dazu in [Kapitel 2](#musik-handy).

::: studie
**Benachrichtigungen bündeln** [@fitz2019batching]

- **Wer:** 237 Erwachsene in Indien, zwei Wochen lang, mit einer eigens programmierten App.
- **Was:** Die Teilnehmenden bekamen ihre Benachrichtigungen entweder wie gewohnt, gesammelt einmal pro Stunde, gesammelt **dreimal am Tag** (9, 15 und 21 Uhr) oder gar nicht als Hinweis.
- **Ergebnis:** Die Gruppe mit drei Bündeln pro Tag fühlte sich glücklicher, produktiver, aufmerksamer und weniger gestresst als die Kontrollgruppe und entsperrte das Handy seltener. Stündliches Bündeln brachte dagegen kaum etwas.
- **Grenzen:** Erwachsene, nicht Schüler. Gemessen wurde vor allem, wie es den Leuten ging, nicht wie viel sie gelernt haben.
:::

### Installation {#warden-installation}

Warden+ gibt es nicht im Google Play Store. Man installiert es direkt aus dem GitHub-Projekt [@desquerteur2026wardenplus]:

1. Auf dem Handy die Seite **github.com/desquerteur/warden-plus** öffnen, unter *Releases* die neueste Datei `warden-plus-<version>.apk` herunterladen (Stand 4. Dezember 2026: Version 0.4.3) und öffnen.
2. Android fragt, ob die App, mit der du die Datei geöffnet hast (meist der Browser), **unbekannte Apps installieren** darf. Das einmal erlauben.
3. Falls die ursprüngliche Warden-App installiert ist, diese vorher deinstallieren. Beide haben denselben Paketnamen, aber unterschiedliche Signaturen.
4. Beim ersten Start führt ein **Einrichtungsassistent** durch alle Berechtigungen: Benachrichtigungen, Bedienungshilfe für das App-Sperren, VPN für das Website-Sperren, Nutzungszugriff für die Statistik, Akku-Ausnahme.
5. **Ab Android 13:** Wenn der Schalter für die Bedienungshilfe ausgegraut ist („eingeschränkte Einstellung“), einmal antippen, dann unter *Einstellungen → Apps → Warden+ → ⋮ → Eingeschränkte Einstellungen zulassen* freigeben und den Schalter erneut einschalten. Der Assistent zeigt das mit einer Animation.

Updates kommen später direkt in der App unter *Einstellungen → Updates*, geprüft mit derselben Signatur.

::: achtung
**Grenzen von Warden+, ehrlich gesagt**

- **Nur Android.** Für iPhones gibt es Warden+ nicht. Dort helfen die eingebaute Bildschirmzeit und Fokus-Modi (siehe unten).
- **Android erlaubt nur ein VPN gleichzeitig.** Wenn du schon ein anderes VPN benutzt, kann der Website-Filter nicht gleichzeitig laufen. Warden+ sagt dir das und hat dafür eigene Einstellungen.
- **Du kannst es immer abschalten.** Android lässt den Besitzer des Handys Bedienungshilfen, VPN oder Apps jederzeit in den Systemeinstellungen ausschalten. Warden+ macht das schwerer und merkt und zählt es, aber verhindern kann es das nur im Expertenmodus („Geräteinhaber“), den man einmalig über USB einrichtet. Für die meisten ist das übertrieben.
- **Ein Werkzeug von einem Schüler.** Warden+ wird ausführlich getestet (laut Projekt über 400 automatische Tests und Testläufe im Emulator), aber noch nicht auf vielen echten Handys. Wenn etwas nicht klappt, melde es im GitHub-Projekt.
:::

::: kurz
**Auf einen Blick: App-Blocker (z. B. Warden+)**

- **Evidenz:** mittel. Selbst gesetzte Limits senken die Handynutzung nachweislich [@allcott2022digital]. Studien speziell zu Lernleistung fehlen.
- **Aufwand:** niedrig nach der Einrichtung (ca. 15 Minuten).
- **Ideal für:** alle, die beim Lernen „nur kurz“ aufs Handy schauen und dann 40 Minuten weg sind.
:::

## Lernkarten-Apps {#lernkarten-apps}

Wenn du nur *eine* App aus diesem Kapitel ausprobierst, dann eine Lernkarten-App. Sie verbindet die zwei am besten belegten Lernmethoden überhaupt: **Abfragen** (Active Recall) und **verteiltes Wiederholen** (Spaced Repetition) [@dunlosky2013improving; @roediger2006testenhanced; @cepeda2006distributed]. Was diese Methoden genau sind und warum sie wirken, steht in [Kapitel 2](#active-recall). Hier geht es um die Werkzeuge.

### Anki {#anki}

**Anki** ist das Werkzeug, das ich empfehle. Du schreibst Karten mit Frage und Antwort, und Anki rechnet für jede Karte einzeln aus, wann du sie wiedersehen solltest: Karten, die du gut kannst, immer seltener, schwierige öfter.

**Kosten und Plattformen** (Stand 4. Dezember 2026) [@ankiweb2026apps]:

| Version | Plattform | Kosten |
|---|---|---|
| Anki (Desktop) | Windows, macOS, Linux | kostenlos |
| AnkiDroid | Android | kostenlos |
| AnkiMobile | iPhone, iPad | einmalig (US-Store: 24,99 $) |
| AnkiWeb | Browser + Synchronisation | kostenlos |

Laut Anbieter finanziert der Kaufpreis der iPhone-Version die Entwicklung, die die Desktop-Version gratis hält. AnkiDroid wird von Freiwilligen entwickelt und ist ebenfalls gratis [@ankimobile2026appstore; @ankiweb2026apps]. Mit einem kostenlosen AnkiWeb-Konto synchronisierst du deine Karten zwischen Computer und Handy. Das ist praktisch: Karten am PC schreiben, im Bus am Handy wiederholen.

**FSRS: der neue Planer.** Seit Version 23.10 (November 2023) hat Anki einen neuen Algorithmus eingebaut, der berechnet, wann eine Karte fällig ist: **FSRS** (*Free Spaced Repetition Scheduler*) [@anki2023fsrs]. Er ersetzt den alten Algorithmus SM-2 aus den 1980er-Jahren. FSRS lernt aus deinen eigenen Antworten, wie schnell *du* vergisst, und plant die Wiederholungen danach. Die Grundlage ist eine Forschungsarbeit, die auf einer großen Informatik-Konferenz (KDD 2022) vorgestellt wurde und das Planen von Wiederholungen als Optimierungsproblem löst [@ye2022stochastic]. Du kannst einstellen, wie viel Prozent der Karten du beim Wiederholen noch können willst („gewünschte Merkquote“).

Ehrlicher Hinweis: Dass Abfragen und verteiltes Wiederholen wirken, ist sehr gut belegt. Dass FSRS deine Noten stärker verbessert als der alte Algorithmus, ist *nicht* in Studien mit Schülern untersucht. Der Vorteil ist vor allem, dass du für dieselbe Merkquote weniger Wiederholungen brauchst. Einschalten schadet nicht, es ist ein Schalter in den Stapel-Optionen.

**So nutzt du Anki richtig:**

- **Eine Karte, eine Sache.** „Was ist die Einheit der elektrischen Ladung?“ ist eine gute Karte. „Erkläre die Elektrostatik“ ist keine.
- **Schreib die Karten selbst.** Fertige Stapel aus dem Internet sind verlockend, aber beim Formulieren lernst du schon (siehe [Kapitel 1](#gehirn)). Und du verstehst deine eigenen Karten.
- **Erst antworten, dann umdrehen.** Wer nach zwei Sekunden „ah ja, weiß ich eh“ denkt und umdreht, übt Wiedererkennen statt Abrufen.
- **Ehrlich bewerten.** Wenn du es nicht wusstest, drück *Nochmal*. Anki kann nur so gut planen, wie du ehrlich bist.
- **Jeden Tag ein bisschen.** 10 bis 15 Minuten täglich sind besser als zwei Stunden am Sonntag. Die Bus-Fahrt ist dafür perfekt ([Kapitel 4](#bus)).
- **Neue Karten begrenzen.** Jede neue Karte bringt in den nächsten Wochen mehrere Wiederholungen mit. Starte mit höchstens 10 bis 20 neuen Karten pro Tag, sonst wächst dir der Stapel über den Kopf.

::: probieren
**Zwei Wochen Anki für ein Fach**

1. Installiere Anki am PC und AnkiDroid oder AnkiMobile am Handy, verbinde beide mit einem AnkiWeb-Konto.
2. Leg *einen* Stapel für das Fach an, in dem du am meisten auswendig lernen musst (Vokabeln, Formeln, Definitionen).
3. Schreib jeden Tag nach der Schule 5 bis 10 Karten zum Stoff vom Tag.
4. Wiederhole jeden Tag die fälligen Karten, zum Beispiel im Bus.
5. Nach zwei Wochen: Wie viele Karten kannst du noch? Wie hat sich die nächste Wiederholung im Unterricht angefühlt? Trag es im Technik-Tester ([Kapitel 10](#vorlagen)) ein.
:::

### Quizlet {#quizlet}

**Quizlet** ist die bekanntere Alternative, vor allem weil viele Lehrkräfte damit Lernsets verteilen. Die Grundfunktionen sind gratis, einige Lernmodi sind im Gratis-Tarif aber begrenzt, und für mehr gibt es ein Abo („Quizlet Plus“). Weil sich die Grenzen und Preise oft ändern, nenne ich hier keine Zahlen: Schau auf der Quizlet-Seite nach.

Für das Lernen gilt bei Quizlet dasselbe wie bei Anki, nur dass du mehr selbst darauf achten musst:

- **Nimm die Modi, bei denen du die Antwort selbst schreiben oder sagen musst.** Das ist Abrufen.
- **Spiele, bei denen man nur Paare zuordnet**, machen Spaß, sind aber näher am Wiedererkennen als am Abrufen. Als Aufwärmen okay, als Hauptmethode schwach.
- Quizlet plant Wiederholungen weniger konsequent über Wochen als Anki. Wenn du etwas *langfristig* behalten musst, ist Anki das bessere Werkzeug. Wenn deine Lehrkraft ein Set teilt und du für den Test nächste Woche lernst, ist Quizlet völlig in Ordnung.

::: kurz
**Auf einen Blick: Lernkarten-Apps (Anki, Quizlet)**

- **Evidenz:** stark für die Methoden dahinter, also Abfragen und verteiltes Wiederholen [@dunlosky2013improving]. Für die Apps selbst gibt es weniger direkte Studien.
- **Aufwand:** mittel. Karten schreiben kostet Zeit, das Wiederholen geht schnell.
- **Ideal für:** Vokabeln, Formeln, Definitionen, Fakten. Weniger für Verständnisfragen und Rechenwege.
:::

## Fokus: Benachrichtigungen, Blocker und Timer {#fokus-werkzeuge}

Warden+ ist nicht die einzige Möglichkeit, Ablenkungen loszuwerden. Je nach Gerät gibt es andere Wege. Wichtig ist bei allen dasselbe: **Die Entscheidung muss vorher fallen, nicht im Moment der Versuchung.**

### Fokus-Modi am Handy {#fokus-modi}

Jedes aktuelle Handy hat das schon eingebaut, kostenlos:

- **iPhone:** *Fokus* (z. B. „Lernen“, „Schlafen“) und *Bildschirmzeit* mit App-Limits und Auszeit.
- **Android:** *Digital Wellbeing* bzw. *Digitales Wohlbefinden* mit Konzentrationsmodus, App-Timern und Schlafenszeitmodus. Die genauen Namen unterscheiden sich je nach Hersteller.

Mein Tipp: Leg einen **Fokus „Lernen“** an, der nur Anrufe von Eltern durchlässt, und lass ihn automatisch zu deinen Lernzeiten starten. Und schalte für die meisten Apps die Benachrichtigungen ganz ab oder bündle sie (*Benachrichtigungszusammenfassung* am iPhone), so wie in der Studie oben [@fitz2019batching].

Der Haken an den eingebauten Modi: Man kann sie mit einem Wisch wieder ausschalten. Deshalb wirken sie gut gegen *Unterbrechungen*, aber schlecht gegen *Versuchung*. Gegen Versuchung hilft nur ein Werkzeug mit Verzögerung, oder das Handy in einem anderen Zimmer.

### Forest {#forest}

**Forest** (iPhone und Android, kostenlos zum Starten, Extras kosten) macht aus Fokuszeit ein Spiel: Während du dich konzentrierst, wächst ein virtueller Baum. Öffnest du eine andere App, stirbt er [@forest2026app]. Mit der Zeit entsteht ein Wald aus deinen Lernstunden.

Das ist kein Blocker im engeren Sinn, du *kannst* ja eine andere App öffnen. Forest arbeitet mit einem kleinen Preis (der tote Baum) und einer sichtbaren Bilanz. Für manche ist das genau richtig, für andere ist ein toter Baum egal. Studien zu Forest selbst habe ich keine gefunden, die einen Lerneffekt zeigen. Probier es aus und trag ein, ob es bei dir wirkt.

### Cold Turkey (für den Computer) {#cold-turkey}

Am PC ist die Ablenkung nur einen neuen Tab entfernt. **Cold Turkey Blocker** sperrt Websites und Programme unter **Windows und macOS** [@coldturkey2026pricing]:

- **Blocker Free:** kostenlos. Websites für eine bestimmte Zeit sperren, Ausnahmen, Statistik.
- **Blocker Pro:** einmaliger Kauf (kein Abo) für alle eigenen Computer. Dazu kommen das Sperren von Programmen, Zeitpläne und Sperren, die sich nicht vorzeitig beenden lassen. Schüler und Studierende bekommen laut Anbieter 20 % Rabatt.
- Linux, Chromebooks, Android und iPhone werden nicht unterstützt.

Die Gratis-Version reicht für den Anfang. Das Wichtigste ist eine Sperre für YouTube, soziale Netzwerke und Spieleseiten während der Lernblöcke.

### Ein einfacher Timer {#timer}

Für die Pomodoro-Technik oder feste Lernblöcke brauchst du keine App, sondern einen Timer. Feste, vorher geplante Pausen haben in einer Studie mit 87 Studierenden die Stimmung und Konzentration verbessert, verglichen mit Pausen nach Gefühl [@biwer2023effort]. Mehr dazu in [Kapitel 2](#pomodoro).

Ein **Küchenwecker** oder eine einfache Uhr hat einen großen Vorteil gegenüber dem Handy-Timer: Du musst das Handy nicht in die Hand nehmen, um ihn zu stellen. Und jedes Mal, wenn du das Handy in die Hand nimmst, ist die nächste Benachrichtigung nur einen Blick entfernt.

::: kurz
**Auf einen Blick: Fokus-Werkzeuge**

- **Evidenz:** mittel. Selbst gesetzte Limits und gebündelte Benachrichtigungen helfen [@allcott2022digital; @fitz2019batching], Benachrichtigungen stören messbar [@stothart2015notification]. Zu einzelnen Apps wie Forest gibt es kaum Studien.
- **Aufwand:** niedrig.
- **Ideal für:** jeden Lernblock. Am einfachsten: Fokus-Modus an, Handy in ein anderes Zimmer, Küchenwecker stellen.
:::

## Kalender und To-do-Listen {#kalender-todo}

Für die Planung brauchst du kein besonderes Programm. Der Kalender, der auf deinem Handy schon drauf ist, reicht. Wichtig ist, *wie* du ihn benutzt:

- **Trag Lernblöcke wie Termine ein**, mit Uhrzeit und Ort und mit dem, was du konkret machst: „Di 16:30–17:15, Schreibtisch: Mathe, 10 Aufgaben gemischt“. Das ist ein Wenn-dann-Plan in Kalenderform. Solche konkreten Pläne erhöhen in einer Meta-Analyse über 94 unabhängige Tests deutlich die Chance, dass man etwas wirklich umsetzt [@gollwitzer2006implementation]. Mehr dazu in [Kapitel 5](#zeit).
- **Wiederkehrende Termine** für alles, was jede Woche gleich ist: Training, Bus-Lernzeit, Wochenrückblick am Sonntag.
- **Schularbeiten und Tests sofort eintragen**, wenn sie angekündigt werden, und gleich die Wiederholungsblöcke in den Wochen davor mit.

Für To-dos gilt: Eine einfache Liste schlägt jedes komplizierte System. Ob in einer App, in der Notizen-App oder auf Papier ist egal. Eine besondere Liste empfehle ich trotzdem: die **To-do-Liste vor dem Schlafen**. In einer Laborstudie schliefen junge Erwachsene, die vor dem Zubettgehen fünf Minuten lang ihre To-dos für die nächsten Tage aufschrieben, schneller ein als die, die über bereits erledigte Dinge schrieben [@scullin2018effects]. Mehr dazu in [Kapitel 3](#schlaf).

Wenn dir Papier lieber ist: Die Wochenplan-Vorlage in [Kapitel 10](#vorlagen) ist genau dafür gemacht.

## Notizen: Obsidian und Co. {#notizen}

Irgendwann hast du so viele Mitschriften, Zusammenfassungen und Ideen, dass ein System hilft. Ein beliebtes und kostenloses Werkzeug dafür ist **Obsidian**:

- **Kosten:** kostenlos, ohne Anmeldung, auch für die Arbeit. Bezahlen muss man nur optionale Zusatzdienste wie die Synchronisation (*Sync*, ab 4 US-Dollar pro Monat bei jährlicher Zahlung) oder das Veröffentlichen im Internet (*Publish*) [@obsidian2026pricing].
- **Plattformen:** Windows, macOS, Linux, Android, iPhone.
- **Prinzip:** Deine Notizen sind normale Textdateien (Markdown) in einem Ordner auf deinem Gerät. Du kannst Notizen miteinander verlinken und so dein eigenes „Wiki“ bauen. Laut Anbieter bleiben die Daten auf deinem Gerät, und die Apps sammeln keine Nutzungsdaten.

Statt Obsidian geht genauso gut die Notizen-App deines Handys, OneNote oder ein Heft. Und jetzt der wichtigste Satz dieses Abschnitts:

> **Notizen ordnen ist nicht lernen.**

Ein schönes Notizsystem fühlt sich produktiv an. Aber das Gedächtnis profitiert nicht davon, dass etwas ordentlich abgelegt ist, sondern davon, dass du es *abrufst* [@roediger2006testenhanced]. Zusammenfassen und Markieren gehören laut der großen Übersicht von Dunlosky und Kolleg:innen zu den Methoden mit geringem Nutzen [@dunlosky2013improving].

Was du deshalb tun kannst:

- **Schreib Notizen als Fragen.** Statt „Ohmsches Gesetz: U = R · I“ lieber „Wie hängen Spannung, Widerstand und Stromstärke zusammen?“ und die Antwort darunter. Dann kannst du dich mit deinen eigenen Notizen abfragen.
- **Zum Lernen Notizen zu, Blatt leer.** Schreib auf, was du noch weißt, und vergleich erst dann (siehe [Kapitel 2](#active-recall)).
- **Faktenwissen wandert nach Anki.** Notizen sind fürs Verstehen und Nachschlagen da, Karten fürs Behalten.

## Schlaf-Tracker und Schlaf-Apps {#schlaf-tracker}

Smartwatches, Fitnessarmbänder und Apps unter dem Kopfkissen versprechen, deinen Schlaf genau zu vermessen: Tiefschlaf, REM-Schlaf, ein „Schlaf-Score“ am Morgen. Wie genau sind sie wirklich?

::: studie
**Sieben Schlaf-Tracker im Schlaflabor** [@chinoy2021performance]

- **Wer:** 34 gesunde junge Erwachsene (im Schnitt 28 Jahre), drei Nächte im Schlaflabor.
- **Was:** Vier tragbare Geräte (u. a. Fitbit und Garmin) und drei Geräte neben dem Bett wurden mit der Polysomnografie verglichen, der Standardmessung im Schlaflabor mit Hirnströmen.
- **Ergebnis:** Ob jemand schläft, erkannten die Geräte sehr zuverlässig (Sensitivität bei allen mindestens 0,93). Ob jemand *wach* im Bett liegt, erkannten sie viel schlechter (Spezifität nur 0,18 bis 0,54). Die Angaben zu Schlafphasen waren uneinheitlich. In Nächten mit gestörtem Schlaf waren die Geräte schlechter.
- **Grenzen:** Erwachsene, Labor, Gerätemodelle von damals. Neuere Geräte können besser sein.
:::

Übersetzt heißt das: Ein Tracker sagt dir einigermaßen gut, **wann** und **wie lange** du ungefähr geschlafen hast. Er zählt aber oft Wachzeit im Bett als Schlaf mit, und was er über deinen Tiefschlaf oder REM-Schlaf sagt, solltest du nicht zu ernst nehmen.

Es gibt sogar einen Namen für das Problem, wenn man es zu ernst nimmt: **Orthosomnie**. Schlafmediziner aus Chicago beschrieben 2017 Patienten, die wegen ihrer Tracker-Daten in Behandlung kamen [@baron2017orthosomnia]. Sie hatten sich wegen „zu wenig Tiefschlaf“ oder „unruhiger Phasen“ in der App selbst Schlafstörungen diagnostiziert und jagten dem perfekten Schlaf-Score hinterher. Das Paradoxe daran: Wer sich Sorgen um seinen Schlaf macht, schläft schlechter. Die Tracker-Daten fühlten sich für die Patienten sogar „richtiger“ an als die Messung im Schlaflabor. Wichtig: Das war ein Fallbericht über einzelne Patienten, keine Studie darüber, wie häufig das vorkommt.

**Meine Empfehlung:**

- Du brauchst keinen Tracker. Ein **Schlaftagebuch** auf Papier ist für den Alltag genauso hilfreich und kostet nichts. Die Vorlage für zwei Wochen ist in [Kapitel 10](#vorlagen), die Erklärung in [Kapitel 3](#schlaftagebuch).
- Wenn du schon einen Tracker hast: Schau dir **Schlafenszeit, Aufwachzeit und Regelmäßigkeit** an. Gerade regelmäßiger Schlaf hing in einer Studie mit Tracker-Daten von Studierenden mit besseren Noten zusammen [@okano2019sleep].
- Ignorier Schlafphasen und Schlaf-Scores. Wenn du dich ausgeschlafen fühlst, ist das wichtiger als jede Zahl.
- Leg das Handy für den Tracker nicht ins Bett. Was das Handy im Bett anrichtet, steht in [Kapitel 3](#schlaf).

## Weißes Rauschen und Einschlaf-Geräusche {#rauschen}

Apps und Geräte mit Rauschen, Regen oder Meeresgeräuschen sollen Störgeräusche überdecken und beim Einschlafen helfen. Die Forschung dazu ist überraschend dünn. Eine systematische Übersichtsarbeit hat 38 Studien zu Dauerrauschen und Schlaf ausgewertet [@riedy2021noise]. Die Ergebnisse gingen in alle Richtungen: In manchen Studien verbesserte Rauschen den Schlaf, in anderen störte es ihn. Die Qualität der Belege, dass Rauschen den Schlaf verbessert, bewerteten die Autoren als **sehr niedrig**. Sie warnen außerdem, dass Dauerbeschallung in der Nacht dem Schlaf und dem Gehör auch schaden könnte.

Was ich daraus mitnehme:

- **Wenn es draußen laut ist** (Straße, Geschwister, Bus) und Rauschen dir hilft, spricht nichts gegen einen Versuch, aber **leise** und am besten mit Timer, der sich nach dem Einschlafen abschaltet.
- **Keine Kopfhörer mit Rauschen die ganze Nacht.** Für sicheres Hören zählt die Lautstärke *und* die Dauer [@who2019safelistening].
- **Ohrstöpsel** sind oft die bessere Lösung gegen Lärm, im Bett und im Bus ([Kapitel 4](#bus)).
- Wenn es ruhig ist, brauchst du nichts davon.

## KI als Lernhilfe {#ki-tutor}

Ich habe im Vorwort geschrieben, dass dieses Buch mit KI-Hilfe entstanden ist. Deshalb will ich hier besonders ehrlich sein: KI-Chatbots wie ChatGPT, Claude oder Gemini können dir beim Lernen enorm helfen oder dir massiv schaden. Es kommt komplett darauf an, wie du sie benutzt.

::: studie
**KI ohne Leitplanken** [@bastani2025generative]

- **Wer:** fast 1.000 Schülerinnen und Schüler im Mathematikunterricht an weiterführenden Schulen (High School) in der Türkei, Feldexperiment.
- **Was:** Beim Üben bekamen manche Klassen Zugang zu GPT-4 in einer normalen Chat-Oberfläche („GPT Base“), andere zu einer Version mit Leitplanken, die wie ein Tutor nur Hinweise gibt und nicht einfach die Lösung verrät („GPT Tutor“), und andere zu gar keiner KI.
- **Während des Übens:** Mit KI lösten die Schüler deutlich mehr Aufgaben richtig: **+48 %** mit GPT Base, **+127 %** mit GPT Tutor.
- **Danach, bei der Prüfung ohne KI:** Die GPT-Base-Gruppe schnitt **17 % schlechter** ab als die Gruppe, die *nie* KI hatte. Die Forscher erklären das so: Die Schüler benutzten die KI beim Üben als Krücke und lernten dabei selbst zu wenig. Bei der Tutor-Version verschwand dieser Schaden größtenteils.
- **Grenzen:** ein Land, ein Fach, ein älteres KI-Modell (GPT-4). Aber das Muster ist eindeutig.
:::

Das ist genau das, was in [Kapitel 1](#erwuenschte-schwierigkeiten) über „erwünschte Schwierigkeiten“ steht: Lernen passiert, wenn *du* dich anstrengst. Wenn die KI die Anstrengung übernimmt, sieht die Hausübung gut aus, aber im Kopf bleibt nichts.

Es geht aber auch anders. In einem randomisierten Experiment an der Harvard University lernten 194 Studierende in einem Physik-Einführungskurs ein Thema entweder in einer guten, aktiven Unterrichtsstunde oder mit einem eigens gebauten KI-Tutor, der nach denselben bewährten Lehrprinzipien aufgebaut war wie der Unterricht [@kestin2025tutoring]. Mit dem KI-Tutor lernten die Studierenden **in kürzerer Zeit signifikant mehr**, der mittlere Lernzuwachs war mehr als doppelt so hoch. Auch hier gilt: Studierende einer Elite-Uni, ein Kurs, ein speziell gebauter Tutor. Aber die zwei Studien zusammen zeigen klar: **Nicht die KI entscheidet, sondern wie sie eingesetzt wird.**

### Meine Regeln für KI beim Lernen {#ki-regeln}

1. **Erst selbst probieren, dann fragen.** Mindestens 10 Minuten an einer Aufgabe hängen, bevor die KI ins Spiel kommt. Das Hängen *ist* das Lernen.
2. **Nach Hinweisen fragen, nicht nach Lösungen.** Zum Beispiel: „Gib mir nur einen Hinweis für den nächsten Schritt, nicht die Lösung.“
3. **Lass dich abfragen.** „Stell mir 10 Fragen zum Thema Zellatmung, eine nach der anderen, und warte auf meine Antwort.“ So wird die KI zur Abfrage-Maschine, und Abfragen ist eine der besten Lernmethoden überhaupt.
4. **Lass dir erklären, aber erklär es dann zurück.** „Erklär mir den Unterschied zwischen Reihen- und Parallelschaltung so, als wäre ich 12.“ Danach erklärst du es der KI in eigenen Worten und lässt dich korrigieren (die Feynman-Methode aus [Kapitel 2](#feynman)).
5. **Lösung prüfen lassen, nachdem du fertig bist.** „Hier ist mein Rechenweg. Wo ist der Fehler? Sag mir nur die Stelle.“
6. **Nie blind glauben.** Chatbots erfinden manchmal Fakten, Formeln oder Quellen, und zwar mit voller Überzeugung. Alles, was du lernst, mit dem Schulbuch oder der Mitschrift abgleichen.
7. **Hausübungen nicht von der KI machen lassen.** Nicht nur, weil es gegen die Regeln ist, sondern weil du dir damit genau den Schaden aus der Studie oben holst: Die Hausübung ist gut, die Schularbeit nicht.

::: probieren
**Die KI als Abfrage-Partner**

Nimm das Thema, das du diese Woche lernen musst. Schreib der KI: *„Du bist mein Tutor. Stell mir 10 Fragen zu [Thema], eine nach der anderen. Warte immer auf meine Antwort. Sag mir dann, ob sie richtig ist, und erklär kurz, was fehlt. Verrate keine Antwort, bevor ich es versucht habe.“* Notiere am Ende, wie viele du ohne Hilfe wusstest. Mach dasselbe zwei Tage später noch einmal.
:::

::: kurz
**Auf einen Blick: KI als Lernhilfe**

- **Evidenz:** mittel, und in beide Richtungen. Als Tutor mit Leitplanken hilft KI deutlich [@kestin2025tutoring], als Lösungsmaschine schadet sie dem Lernen [@bastani2025generative].
- **Aufwand:** niedrig.
- **Ideal für:** Erklären, Abfragen, Fehler finden. Nicht für: Aufgaben lösen lassen.
:::

## Mein Werkzeugkasten {#werkzeugkasten}

Zum Schluss alles auf einen Blick. Du brauchst nicht alles. Wenn du nur mit zwei Dingen anfängst, dann mit einer **Lernkarten-App** und einem **Fokus-Modus mit Handy im anderen Zimmer**.

| Werkzeug | Wofür | Kosten (Dez. 2026) | Evidenz |
|---|---|---|---|
| Anki / AnkiDroid | Abfragen + verteiltes Wiederholen | gratis (iPhone einmalig) | stark (Methode) |
| Quizlet | Lernsets der Klasse | gratis mit Grenzen, Abo | stark (Methode) |
| Warden+ | Apps und Websites sperren (Android) | gratis, Open Source | mittel |
| Fokus-Modus / Digital Wellbeing | Benachrichtigungen bündeln, Limits | eingebaut | mittel |
| Forest | Fokuszeit als Spiel | gratis zum Starten | schwach |
| Cold Turkey | Websites/Programme am PC sperren | gratis, Pro einmalig | mittel |
| Küchenwecker | feste Lernblöcke und Pausen | ein paar Euro | mittel |
| Kalender | Lernblöcke als Wenn-dann-Pläne | eingebaut | stark (Methode) |
| Obsidian / Notizen-App | Wissen ordnen und nachschlagen | gratis | – (ordnen ≠ lernen) |
| Schlaftagebuch (Papier) | Schlafmuster erkennen | gratis | mittel |
| Schlaf-Tracker | Schlafdauer und Regelmäßigkeit | teuer | schwach für Schlafphasen |
| Weißes Rauschen | Lärm überdecken | gratis | sehr schwach |
| KI-Tutor | erklären und abfragen lassen | gratis bis Abo | mittel |

::: kurz
**Auf einen Blick: Hilfsmittel**

- Ein Werkzeug ist nur so gut wie die Methode dahinter. Erst die Methode, dann die App.
- **Am meisten bringen:** Lernkarten-Apps (Abfragen + verteiltes Wiederholen) und alles, was Ablenkung *vorher* ausschaltet.
- **Mit Vorsicht:** Schlaf-Tracker (Schlafphasen ungenau), weißes Rauschen (kaum belegt) und KI (nur als Tutor, nie als Lösungsmaschine).
:::
