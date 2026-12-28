# Tarocchi Winx

Un mazzo fan-made di **78 carte** che reinterpreta gli archetipi dei Tarocchi
attraverso personaggi, trasformazioni e luoghi della Dimensione Magica di Winx
Club. I prompt e le immagini uniscono la simbologia tradizionale a un universo
fantastico fatto di fate, magia ed elementi naturali.

## Ispirazione e stile

Le illustrazioni seguono una direzione comune: **Art Nouveau ispirato ad
Alphonse Mucha**, combinato con l'estetica dell'anime Winx dei primi anni 2000.
La linea è delicata, i colori luminosi e gli sfondi ricchi di motivi floreali,
vetrate, stelle e dettagli magici. Ogni carta ha formato verticale 2:3, una
cornice ornamentale dorata, un margine blu notte e un cartiglio color pergamena
con il nome.

I prompt descrivono soggetti, simboli e palette di ogni carta:

- [Prompt degli Arcani Maggiori](./prompt_arcani_maggiori.md): una scena
  narrativa per ciascuno dei 22 archetipi.
- [Prompt degli Arcani Minori](./prompt_arcani_minori.md): i 40 simboli
  numerati, dall'asso al dieci, illustrati senza personaggi e disposti secondo
  la quantità indicata.
- [Prompt delle Carte di Corte](./prompt_carte_corte.md): personaggi, pose e
  simboli per i 16 Fanti, Cavalieri, Regine e Re.

I prompt sono riferimenti per creare o ripensare le illustrazioni; il generatore
del PDF usa i file immagine nelle cartelle del progetto, non legge direttamente
i prompt.

## I 22 Arcani Maggiori

Ogni arcano associa un archetipo dei Tarocchi a un personaggio, una
trasformazione o un luogo di Winx Club.

| Numero | Arcano | Ispirazione e dettaglio visivo |
| --- | --- | --- |
| 0 | Il Matto | Bloom, Kiko e l'inizio dell'avventura a Gardenia |
| I | Il Mago | Tecna, energia digitale e i quattro simboli dei semi |
| II | La Papessa | Faragonda nella biblioteca di Alfea |
| III | L'Imperatrice | Flora Enchantix su un trono fiorito |
| IV | L'Imperatore | Re Erendor in armatura regale |
| V | Il Papa | Griffin sul trono d'ossidiana di Torrenuvola |
| VI | Gli Amanti | Bloom e Sky nei loro abiti regali |
| VII | Il Carro | Aisha sul carro-conchiglia tra le onde |
| VIII | La Forza | Musa che placa un drago con la musica |
| IX | L'Eremita | Eldora con una lanterna stellare |
| X | La Ruota della Fortuna | Roxy e Artù davanti al Cerchio Bianco |
| XI | La Giustizia | Daphne con spada, bilancia e maschera d'oro |
| XII | L'Appeso | Valtor sospeso tra luce e ombra |
| XIII | La Morte | Le Streghe Antenate sulle rovine di Domino |
| XIV | La Temperanza | Flora e Miele tra alchimia e acqua curativa |
| XV | Il Diavolo | Lord Darkar e la Fenice d'Ombra |
| XVI | La Torre | Torrenuvola colpita da un fulmine |
| XVII | La Stella | Stella Enchantix versa luce stellare |
| XVIII | La Luna | Darcy e le sue illusioni al chiaro di luna |
| XIX | Il Sole | Bloom davanti al sole della Fiamma del Drago |
| XX | Il Giudizio | Le sei Winx riunite nella Convergenza Enchantix |
| XXI | Il Mondo | Il Cerchio di Magix e i simboli dei sei reami |

## I 56 Arcani Minori

I semi sviluppano quattro elementi e temi. Le carte dall'asso al dieci usano un
simbolo magico ripetuto e disposto in composizioni ispirate alla quantità.

| Seme | Elemento e tema | Ispirazione | Simbolo e palette |
| --- | --- | --- | --- |
| **Bastoni** | Fuoco e azione | Bloom e la Fiamma del Drago di Domino | Scettro dorato con scaglie e fiamme; oro, arancio, ambra e cremisi |
| **Coppe** | Acqua ed emozioni | Aisha, Morphix, e Musa, Melody | Calice cristallino con onde e motivi musicali; turchese, acquamarina, rosa perla e argento |
| **Spade** | Aria e mente | Tecna, Zenith, e le Trix | Lama d'argento e ghiaccio con cristallo viola; argento, blu ghiaccio, viola e indaco |
| **Denari** | Terra e luce | Flora, Linphea, e Stella, Solaria | Medaglione solare con rose ed edera; oro brunito, ambra, smeraldo e rosa |

Le 16 carte di corte completano i semi:

| Seme | Fante | Cavaliere | Regina | Re |
| --- | --- | --- | --- | --- |
| Bastoni | Mirta | Brandon | Marion | Oritel |
| Coppe | Amore | Nabu | Niobe | Terador |
| Spade | Stormy | Riven | Icy | Valtor |
| Denari | Chatta | Helia | Luna | Radius |

Le ispirazioni e le descrizioni visive complete delle carte di corte sono
raccolte nel [relativo prompt](./prompt_carte_corte.md).

## Modificare o rigenerare le carte

La [repository pubblica](https://github.com/jstringara/carte-winx) contiene lo
script, i prompt e le immagini sorgente. Le cartelle sono organizzate così:

- [`arcani_maggiori/`](./arcani_maggiori/): 22 carte, da `0` a `XXI`.
- [`bastoni/`](./bastoni/), [`coppe/`](./coppe/), [`spade/`](./spade/) e
  [`denari/`](./denari/): 14 carte per seme, numerate da `1` a `10`, più
  `fante`, `cavaliere`, `regina` e `re`.
- [`retro.jpeg`](./retro.jpeg): retro comune a tutte le carte.

Per sostituire un'illustrazione, aggiorna il relativo file immagine mantenendo
la cartella e il nome della carta. Sono supportate le estensioni `.jpg`,
`.jpeg`, `.png` e `.webp`, anche con maiuscole. Per creare una nuova versione,
usa i prompt come riferimento e salva l'immagine risultante con il nome
corrispondente.

Lo script [genera_tarocchi.py](./genera_tarocchi.py) impagina le immagini nel
PDF; non crea le illustrazioni. Per cambiare dimensioni, margini, abbondanza o
segni di taglio, modifica i parametri di impaginazione nello script.

## Preparare il PDF per la stampa

1. Installa [uv](https://docs.astral.sh/uv/).
2. Apri un terminale nella cartella del progetto ed esegui:

   ```powershell
   uv run genera_tarocchi.py
   ```

   Le dipendenze (`pillow` e `reportlab`) sono dichiarate nello script e uv le
   gestisce automaticamente.
3. Il PDF viene creato in `output/tarocchi_winx_A4_landscape.pdf`. La cartella `output/`
   viene creata se manca ed è esclusa da Git.
4. Stampa su fogli **A4 orizzontali**, in fronte-retro con rilegatura sul
   **lato lungo**, alla dimensione effettiva (**100%**, senza adattare o
   ridimensionare la pagina).

Il PDF ha **20 pagine A4 orizzontali**: 10 pagine fronte e 10 pagine retro.
Ogni pagina dispone otto carte su una griglia 4×2; le carte misurano 49,6 × 74,4
mm. La griglia usa meglio la larghezza del foglio senza superare i margini di
sicurezza; lo spazio tra le carte mantiene separati i segni di taglio. Sono
inclusi 2 mm di abbondanza e il colore di fondo del retro campionato dal bordo
di `retro.jpeg`.

## Repository

Per consultare i sorgenti, le immagini e i prompt, visita:
https://github.com/jstringara/carte-winx
