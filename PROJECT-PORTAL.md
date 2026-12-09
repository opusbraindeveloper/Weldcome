![Weldcome · Feels like home](Weldcome.png)

# Weldcome project portal

[English](#en) · [Español](#es) · [Français](#fr) · [Deutsch](#de) · [Italiano](#it) · [Português](#pt) · [Русский](#ru) · [简体中文](#zh) · [日本語](#ja) · [한국어](#ko)

[**Weldcome · downloads**](https://github.com/opusbraindeveloper/Weldcome/releases/latest) · [Compatibility](COMPATIBILITY.md) · [Interactive portal (download the HTML)](Weldcome-Portal.html) · [Verification and licenses](SOURCE-AND-VERIFICATION.md) · [Mac setup](MACOS.md) · [Windows preview](WINDOWS-PREVIEW.md)

The status tables report evidence and limits, not blanket feature parity. The Linux catalog is the reference; platform builds can omit capabilities.

<a name="en"></a>
## English · Project overview

**1.0.2 · [Compatibility](COMPATIBILITY.md).** 20 exact official Linux x86-64 packages, from Welder 0.1.2 through 0.3.2. The complete list is in the compatibility guide.

**[Modular panes](WORKSPACE-PANES.md).** Right-click anywhere on the tab strip. Drag one named tab or the whole pane by its handle. Drop in the center to attach it, or at an edge to split the target. Save a startup layout from Workspace.

Familiar runs Weldcome’s binaries. Original runs stock Welder without managed Weldcome tools. Studio is another Weldcome interface.

Viewer: left channel/display controls, A/B centered in the available space, actions on the right. Only the gaps between the three compact groups change with width.

**Linux 1.0.1.** Floating Panels is included with Familiar and off by default. The installer also bundles Linux dependencies, improves error reporting and provides a Corridor Key model-only retry.

**Familiar.** Arrow keys edit at the caret and preserve the wheel. New filters extend image edges without replacing explicit black. The Viewer uses more toolbar space; Read opens folders with one click.

Supported .nk filters preserve their stored edge policy; full format round-trip parity is not claimed.

Full feature parity is not claimed. A tool can ship with open cases; a good render is not proof of every control or save cycle.

**82 / 292** Gizmo catalog · **43** Familiar tools · **5 / 42** Verified cases / total cases

Start with one reproducible case: name the tool, package version, OS and GPU, and attach a minimal non-sensitive scene with expected and actual output. Propose a focused patch and confirm controls, render, save and reopen. Follow the license and third-party notices.

### What ships

| What ships | Installer 1.0.0 | Linux 1.0.1 | Status |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Ported; more checks needed |
| Familiar · Compatibility mapping | 31 → 29 | 29 | More validation needed |
| Familiar · Not yet ported or blocked | 9 | 9 | Not in installer |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Available now |
| Survival Toolkit | 45 + 6 | 45 + 6 | Blocked / Documented failure |
| Survival Toolkit | 159 | 159 | Awaiting validation |

[Familiar tools · Status](#familiar-inventory) · [Gizmo catalog · Status](#toolkit-index)

Five optional components: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · installation, repair, rollback, return and removal.

10 EXR comparisons; CTest 10/10 per CPU, Vulkan software and Vulkan hardware.

### Platform builds

| Platform | Status |
| --- | --- |
| Linux x86-64 | [Compatibility: 20](COMPATIBILITY.md) |
| macOS | Standalone for Apple Silicon, macOS 26+. Ad hoc signed, not notarized. See the exact asset for native test status. [macOS](MACOS.md). |
| Windows x64 | Standalone x64 CPU preview. See the asset for Wine results; native Windows validation is separate. [Windows](WINDOWS-PREVIEW.md). |

Local integration and model reuse verified; full fresh download and GPU inference are outside the installer acceptance tests.

Linux x86-64 on Welder 0.2.9 is the reference build. The optional model workflow needs a separate hardware test.
Fresh host · no components selected

42 product cases · 5 closed in original scope · 37 open or deferred.

### Familiar tools

**The original eight shortcuts:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

A native identifier or a successful import is not proof of parity. This list tracks evidenced ports and named equivalents, not all engine identifiers.

[Gizmo catalog](#toolkit-index) · [Project progress](#case-index) · [Screenshots](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Install guide](Guide-en.txt)

### Contribute


[Report an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="es"></a>
## Español · El proyecto

**1.0.2 · [Compatibilidad](COMPATIBILITY.md).** 20 paquetes oficiales exactos de Linux x86-64, desde Welder 0.1.2 hasta 0.3.2. La guía recoge la lista completa.

**[Paneles modulares](WORKSPACE-PANES.md).** Haz clic derecho en toda la barra de pestañas, incluso en los huecos. Arrastra una pestaña por su nombre o el panel entero por su tirador. Suelta en el centro para acoplar o en un borde para dividir. Guarda el diseño de inicio desde Workspace.

Familiar ejecuta los binarios de Weldcome. Original abre Welder sin las herramientas gestionadas por Weldcome. Studio es otra interfaz de Weldcome.

Viewer: canales y visualización a la izquierda, A/B centrado en el hueco y acciones a la derecha. Solo cambia el espacio entre los tres grupos compactos.

**Linux 1.0.1.** Familiar incluye Floating Panels, desactivado por defecto. El instalador también incluye las bibliotecas de Linux, muestra errores detallados y permite reintentar solo los modelos de Corridor Key.

**Familiar.** Las flechas editan el dígito del cursor sin quitar la rueda. Los filtros nuevos prolongan los bordes sin sustituir el negro explícito. La barra del Viewer gana espacio; en Read un clic abre carpetas.

Los filtros compatibles conservan su política de bordes en .nk; no se garantiza la compatibilidad completa de ida y vuelta.

No hay paridad completa. Una herramienta puede venir incluida y tener casos abiertos; un buen render no demuestra que funcionen todos los controles ni la reapertura.

**82 / 292** Catálogo de gizmos · **43** Herramientas Familiar · **5 / 42** Casos cerrados / casos totales

Empieza por un caso reproducible: indica herramienta, versión, sistema y GPU, y adjunta una escena mínima sin datos privados con el resultado esperado y el real. Propón un parche acotado y prueba controles, render, guardado y reapertura. Respeta las licencias y avisos de terceros.

### Qué incluye

| Qué incluye | Instalador 1.0.0 | Linux 1.0.1 | Estado |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Portado; faltan pruebas |
| Familiar · Equivalencia importable | 31 → 29 | 29 | Faltan pruebas |
| Familiar · Sin portar o bloqueado | 9 | 9 | No viene en el instalador |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Disponible ahora |
| Survival Toolkit | 45 + 6 | 45 + 6 | Bloqueado / Fallo documentado |
| Survival Toolkit | 159 | 159 | Pendiente de validación |

[Herramientas Familiar · Estado](#familiar-inventory) · [Catálogo de gizmos · Estado](#toolkit-index)

Cinco componentes opcionales: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · instalación, reparación, rollback, retorno y desinstalación.

10 comparaciones EXR; CTest 10/10 en CPU, Vulkan software y Vulkan hardware.

### Versiones por plataforma

| Plataforma | Estado |
| --- | --- |
| Linux x86-64 | [Compatibilidad: 20](COMPATIBILITY.md) |
| macOS | Aplicación independiente para Apple Silicon, macOS 26+. Firma ad hoc, sin notarización. Consulta las pruebas nativas del paquete exacto. [macOS](MACOS.md). |
| Windows x64 | Versión preliminar independiente para CPU x64. Consulta las pruebas en Wine de cada paquete; la validación en Windows nativo es aparte. [Windows](WINDOWS-PREVIEW.md). |

Integración local y reutilización del modelo verificadas. No se validaron la descarga completa desde cero ni la inferencia GPU en la aceptación del instalador.

La versión de referencia es Linux x86-64 con Welder 0.2.9. Los modelos opcionales requieren una prueba de hardware aparte.
Instalación limpia · sin componentes

42 casos de producto: 5 cerrados en su alcance original y 37 abiertos o aplazados.

### Herramientas Familiar

**Los ocho accesos directos originales:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

Un identificador nativo o una importación correcta no demuestran paridad. Aquí se recogen ports con evidencia y equivalencias identificadas, no todos los identificadores del motor.

[Catálogo de gizmos](#toolkit-index) · [Progreso del proyecto](#case-index) · [Capturas](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Guía de instalación](Guide-es.txt)

### Contribuir


[Notificar un problema](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="fr"></a>
## Français · Le projet

**1.0.2 · [Compatibilité](COMPATIBILITY.md).** 20 paquets Linux x86-64 officiels testés, de Welder 0.1.2 à 0.3.2. Le guide de compatibilité contient la liste exacte.

**[Volets modulaires](WORKSPACE-PANES.md).** Faites un clic droit sur la barre des onglets, même dans une zone vide. Faites glisser un onglet par son nom ou le volet entier par sa poignée. Déposez au centre pour regrouper les onglets, ou sur un bord pour scinder le volet cible. Enregistrez la disposition de démarrage depuis Workspace.

Familiar exécute les binaires Weldcome. Original ouvre Welder sans les outils gérés par Weldcome. Studio est une autre interface Weldcome.

Viewer : canaux et affichage à gauche, comparaison A/B centrée dans l’espace disponible, actions à droite. Seul l’espace entre les trois groupes compacts s’adapte.

**Linux 1.0.1.** Familiar inclut les panneaux flottants, désactivés par défaut. L’installateur fournit aussi les bibliothèques Linux, des erreurs détaillées et une relance des seuls modèles Corridor Key.

**Familiar.** Les flèches modifient le chiffre au curseur; la molette reste active. Les nouveaux filtres prolongent les bords sans remplacer le noir explicite. La barre du Viewer gagne de la place; un clic ouvre un dossier dans Read.

Les filtres pris en charge conservent leur réglage de bord en .nk ; la compatibilité complète aller-retour n’est pas garantie.

La parité complète n’est pas acquise. Un outil livré peut avoir des cas ouverts ; un bon rendu ne valide pas tous les réglages ni la réouverture.

**82 / 292** Catalogue de gizmos · **43** Outils Familiar · **5 / 42** Cas clos / total

Partez d’un cas reproductible : indiquez outil, version, système et GPU, puis joignez une scène minimale sans données privées et les résultats attendu et réel. Proposez un correctif ciblé et testez réglages, rendu, enregistrement et réouverture. Respectez les licences et mentions tierces.

### Contenu livré

| Contenu livré | Installateur 1.0.0 | Linux 1.0.1 | État |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Porté; tests à compléter |
| Familiar · Correspondance à l’import | 31 → 29 | 29 | Validation à compléter |
| Familiar · Non porté ou bloqué | 9 | 9 | Absent de l’installateur |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Disponible |
| Survival Toolkit | 45 + 6 | 45 + 6 | Bloqué / Échec documenté |
| Survival Toolkit | 159 | 159 | À valider |

[Outils Familiar · État](#familiar-inventory) · [Catalogue de gizmos · État](#toolkit-index)

Cinq composants facultatifs: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · installation, réparation, retour arrière, rétablissement et désinstallation.

10 comparaisons EXR ; CTest 10/10 en CPU, Vulkan logiciel et Vulkan matériel.

### Versions par plateforme

| Plateforme | État |
| --- | --- |
| Linux x86-64 | [Compatibilité: 20](COMPATIBILITY.md) |
| macOS | Application autonome pour Apple Silicon, macOS 26+. Signature ad hoc, sans notarisation. Consultez les tests natifs du paquet exact. [macOS](MACOS.md). |
| Windows x64 | Préversion CPU x64 autonome. Consultez les résultats Wine du paquet ; les tests sous Windows natif sont distincts. [Windows](WINDOWS-PREVIEW.md). |

Intégration locale et réemploi du modèle vérifiés. Le téléchargement complet et l’inférence GPU ne font pas partie de la validation de l’installateur.

La version de référence est Linux x86-64 avec Welder 0.2.9. Les modèles facultatifs nécessitent un test matériel séparé.
Installation vierge · aucun composant

42 cas produit : 5 clos dans leur périmètre initial, 37 ouverts ou reportés.

### Outils Familiar

**Les huit raccourcis d’origine:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

Un identifiant natif ou un import réussi ne garantit pas la parité. La liste présente les portages documentés et les correspondances identifiées.

[Catalogue de gizmos](#toolkit-index) · [Avancement du projet](#case-index) · [Captures](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Guide d’installation](Guide-fr.txt)

### Contribuer


[Signaler un problème](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="de"></a>
## Deutsch · Projektübersicht

**1.0.2 · [Kompatibilität](COMPATIBILITY.md).** 20 exakt geprüfte offizielle Linux-x86-64-Pakete von Welder 0.1.2 bis 0.3.2. Die vollständige Liste steht im Kompatibilitätsleitfaden.

**[Modulare Bereiche](WORKSPACE-PANES.md).** Ein Rechtsklick funktioniert überall auf der Tableiste, auch im leeren Bereich. Ziehe einen benannten Tab oder den ganzen Bereich am Griff. Lege ihn mittig ab, um ihn anzudocken, oder am Rand, um das Ziel zu teilen. Das Startlayout lässt sich unter Workspace speichern.

Familiar startet die Weldcome-Binärdateien. Original startet Welder ohne von Weldcome verwaltete Werkzeuge. Studio ist eine weitere Weldcome-Oberfläche.

Viewer: Kanäle und Anzeige links, A/B im freien Bereich mittig, Aktionen rechts. Nur die Abstände zwischen den drei kompakten Gruppen passen sich an.

**Linux 1.0.1.** Familiar enthält schwebende Bedienfelder, standardmäßig deaktiviert. Der Installer bringt Linux-Bibliotheken, detaillierte Fehler und einen separaten Modell-Download für Corridor Key.

**Familiar.** Pfeiltasten ändern die Stelle am Cursor; das Mausrad bleibt aktiv. Neue Filter setzen Bildränder fort, ohne explizites Schwarz zu ersetzen. Die Viewer-Leiste nutzt mehr Platz; Read öffnet Ordner mit einem Klick.

Unterstützte Filter behalten ihre Kanteneinstellung in .nk bei. Eine vollständige Hin- und Rückkonvertierung wird nicht zugesichert.

Vollständige Funktionsgleichheit ist nicht erreicht. Enthaltene Werkzeuge können offene Fälle haben; ein korrekter Render belegt nicht alle Regler oder das erneute Öffnen.

**82 / 292** Gizmo-Katalog · **43** Familiar-Werkzeuge · **5 / 42** Abgeschlossene Fälle / alle Fälle

Beginne mit einem reproduzierbaren Fall: Werkzeug, Version, System und GPU sowie eine minimale Szene ohne private Daten mit Soll- und Ist-Ergebnis. Schlage einen kleinen Patch vor und prüfe Regler, Render, Speichern und erneutes Öffnen. Lizenzen und Hinweise Dritter bleiben erhalten.

### Lieferumfang

| Lieferumfang | Installer 1.0.0 | Linux 1.0.1 | Status |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Portiert; weitere Tests nötig |
| Familiar · Import-Entsprechung | 31 → 29 | 29 | Weitere Tests nötig |
| Familiar · Nicht portiert oder blockiert | 9 | 9 | Nicht im Installer |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Verfügbar |
| Survival Toolkit | 45 + 6 | 45 + 6 | Blockiert / Fehler dokumentiert |
| Survival Toolkit | 159 | 159 | Prüfung ausstehend |

[Familiar-Werkzeuge · Status](#familiar-inventory) · [Gizmo-Katalog · Status](#toolkit-index)

Fünf optionale Komponenten: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · Installation, Reparatur, Rollback, Rückkehr und Deinstallation.

10 EXR-Vergleiche; CTest 10/10 auf CPU, Software-Vulkan und Hardware-Vulkan.

### Plattformvarianten

| Plattform | Status |
| --- | --- |
| Linux x86-64 | [Kompatibilität: 20](COMPATIBILITY.md) |
| macOS | Eigenständige App für Apple Silicon ab macOS 26. Ad-hoc-signiert, nicht notarisiert. Native Tests stehen beim jeweiligen Paket. [macOS](MACOS.md). |
| Windows x64 | Eigenständige x64-CPU-Vorschau. Wine-Tests stehen beim Paket; natives Windows wird separat geprüft. [Windows](WINDOWS-PREVIEW.md). |

Lokale Integration und Wiederverwendung des Modells geprüft. Vollständiger Download und GPU-Inferenz waren nicht Teil der Installer-Abnahme.

Referenz ist Linux x86-64 mit Welder 0.2.9. Die optionalen Modelle erfordern einen gesonderten Hardwaretest.
Saubere Installation · keine Komponenten

42 Produktfälle: 5 im ursprünglichen Umfang abgeschlossen, 37 offen oder zurückgestellt.

### Familiar-Werkzeuge

**Die acht ursprünglichen Kurzbefehle:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

Ein nativer Name oder erfolgreicher Import beweist keine Funktionsgleichheit. Erfasst sind belegte Portierungen und bekannte Entsprechungen.

[Gizmo-Katalog](#toolkit-index) · [Projektfortschritt](#case-index) · [Screenshots](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Installationsanleitung](Guide-de.txt)

### Mitwirken

Das Repository ist öffentlich. Codebeiträge sind unter den geltenden Lizenzen willkommen.

[Problem melden](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="it"></a>
## Italiano · Il progetto

**1.0.2 · [Compatibilità](COMPATIBILITY.md).** 20 pacchetti ufficiali Linux x86-64 verificati, da Welder 0.1.2 a 0.3.2. La guida di compatibilità contiene l’elenco esatto.

**[Pannelli modulari](WORKSPACE-PANES.md).** Fai clic destro in qualsiasi punto della barra delle schede, anche in uno spazio vuoto. Trascina una scheda per nome o l’intero pannello dalla maniglia. Rilascia al centro per raggruppare le schede, o sul bordo per dividere il pannello di destinazione. Salva il layout di avvio in Workspace.

Familiar esegue i binari di Weldcome. Original apre Welder senza gli strumenti gestiti da Weldcome. Studio è un’altra interfaccia di Weldcome.

Viewer: canali e visualizzazione a sinistra, confronto A/B al centro dello spazio disponibile e azioni a destra. Cambiano solo gli spazi fra i tre gruppi compatti.

**Linux 1.0.1.** Familiar include pannelli flottanti, disattivati per impostazione predefinita. L’installatore include anche le librerie Linux, errori dettagliati e il nuovo tentativo per i soli modelli Corridor Key.

**Familiar.** Le frecce modificano la cifra al cursore; la rotella resta attiva. I nuovi filtri estendono i bordi senza sostituire il nero esplicito. La barra del Viewer usa più spazio; in Read basta un clic per aprire una cartella.

I filtri supportati mantengono le impostazioni del bordo in .nk. Non è garantita la piena compatibilità di andata e ritorno.

La parità completa non è garantita. Uno strumento incluso può avere casi aperti; un buon render non dimostra tutti i controlli o la riapertura.

**82 / 292** Catalogo dei gizmo · **43** Strumenti Familiar · **5 / 42** Casi chiusi / casi totali

Parti da un caso riproducibile: indica strumento, versione, sistema e GPU e allega una scena minima senza dati privati con risultato atteso e reale. Proponi una modifica mirata e verifica controlli, render, salvataggio e riapertura. Rispetta licenze e avvisi di terze parti.

### Cosa include

| Cosa include | Installer 1.0.0 | Linux 1.0.1 | Stato |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Portato; servono altri test |
| Familiar · Equivalenza di importazione | 31 → 29 | 29 | Da verificare ulteriormente |
| Familiar · Non portato o bloccato | 9 | 9 | Non presente nell’installer |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Disponibile |
| Survival Toolkit | 45 + 6 | 45 + 6 | Bloccato / Errore documentato |
| Survival Toolkit | 159 | 159 | Da verificare |

[Strumenti Familiar · Stato](#familiar-inventory) · [Catalogo dei gizmo · Stato](#toolkit-index)

Cinque componenti facoltativi: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · installazione, riparazione, rollback, ripristino e disinstallazione.

10 confronti EXR; CTest 10/10 su CPU, Vulkan software e Vulkan hardware.

### Versioni per piattaforma

| Piattaforma | Stato |
| --- | --- |
| Linux x86-64 | [Compatibilità: 20](COMPATIBILITY.md) |
| macOS | Applicazione autonoma per Apple Silicon, macOS 26+. Firma ad hoc, senza notarizzazione. Consulta i test nativi del pacchetto esatto. [macOS](MACOS.md). |
| Windows x64 | Anteprima CPU x64 autonoma. Consulta i risultati Wine del pacchetto; i test su Windows nativo sono distinti. [Windows](WINDOWS-PREVIEW.md). |

Integrazione locale e riutilizzo del modello verificati. Il download completo e l’inferenza GPU non rientrano nei test dell’installer.

Il riferimento è Linux x86-64 con Welder 0.2.9. I modelli opzionali richiedono un test hardware separato.
Installazione pulita · nessun componente

42 casi di prodotto: 5 chiusi nel loro ambito iniziale, 37 aperti o rinviati.

### Strumenti Familiar

**Le otto scorciatoie originali:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

Un nome nativo o un’importazione riuscita non dimostra parità. L’elenco riguarda port documentati ed equivalenze identificate.

[Catalogo dei gizmo](#toolkit-index) · [Avanzamento del progetto](#case-index) · [Schermate](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Guida all’installazione](Guide-it.txt)

### Contribuisci

Il repository è pubblico. I contributi al codice sono benvenuti secondo le licenze applicabili.

[Segnala un problema](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="pt"></a>
## Português · O projeto

**1.0.2 · [Compatibilidade](COMPATIBILITY.md).** 20 pacotes oficiais exatos para Linux x86-64, de Welder 0.1.2 a 0.3.2. O guia de compatibilidade contém a lista completa.

**[Painéis modulares](WORKSPACE-PANES.md).** Clica com o botão direito na barra de separadores, mesmo num espaço vazio. Arrasta um separador pelo nome ou o painel inteiro pela pega. Larga no centro para agrupar ou numa margem para dividir o painel de destino. Guarda a disposição de arranque em Workspace.

Familiar executa os binários do Weldcome. Original abre o Welder sem as ferramentas geridas pelo Weldcome. Studio é outra interface do Weldcome.

Viewer: canais e visualização à esquerda, A/B centrado no espaço disponível e ações à direita. Só variam os espaços entre os três grupos compactos.

**Linux 1.0.1.** O Familiar inclui painéis flutuantes, desativados por padrão. O instalador inclui bibliotecas Linux, erros detalhados e a opção de repetir apenas a instalação dos modelos Corridor Key.

**Familiar.** As setas ajustam o dígito no cursor sem desativar a roda. Os novos filtros estendem as bordas sem substituir o preto explícito. O Viewer aproveita mais espaço; um clique abre pastas em Read.

Os filtros suportados mantêm a configuração de bordas em .nk. Não há garantia de compatibilidade completa de ida e volta.

Não se afirma paridade total. Uma ferramenta incluída pode ter casos em aberto; um bom render não comprova todos os controlos nem a reabertura.

**82 / 292** Catálogo de gizmos · **43** Ferramentas Familiar · **5 / 42** Casos fechados / total de casos

Começa por um caso reproduzível: indica ferramenta, versão, sistema e GPU, e anexa uma cena mínima sem dados privados com o resultado esperado e o real. Propõe uma correção focada e testa controlos, render, gravação e reabertura. Respeita as licenças e avisos de terceiros.

### O que inclui

| O que inclui | Instalador 1.0.0 | Linux 1.0.1 | Estado |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Portado; faltam testes |
| Familiar · Equivalência na importação | 31 → 29 | 29 | Faltam testes |
| Familiar · Não portado ou bloqueado | 9 | 9 | Fora do instalador |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Disponível |
| Survival Toolkit | 45 + 6 | 45 + 6 | Bloqueado / Falha documentada |
| Survival Toolkit | 159 | 159 | A aguardar validação |

[Ferramentas Familiar · Estado](#familiar-inventory) · [Catálogo de gizmos · Estado](#toolkit-index)

Cinco componentes opcionais: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · instalação, reparação, reversão, retorno e desinstalação.

10 comparações EXR; CTest 10/10 em CPU, Vulkan por software e Vulkan por hardware.

### Versões por plataforma

| Plataforma | Estado |
| --- | --- |
| Linux x86-64 | [Compatibilidade: 20](COMPATIBILITY.md) |
| macOS | Aplicação autónoma para Apple Silicon, macOS 26+. Assinatura ad hoc, sem notarização. Consulte os testes nativos do pacote exato. [macOS](MACOS.md). |
| Windows x64 | Prévia para CPU x64 autónoma. Consulte os resultados em Wine do pacote; os testes em Windows nativo são separados. [Windows](WINDOWS-PREVIEW.md). |

Integração local e reutilização do modelo verificadas. A transferência integral e a inferência GPU não foram validadas na aceitação do instalador.

A referência é Linux x86-64 com Welder 0.2.9. Os modelos opcionais requerem um teste de hardware separado.
Instalação limpa · sem componentes

42 casos de produto: 5 fechados no âmbito original e 37 abertos ou adiados.

### Ferramentas Familiar

**Os oito atalhos originais:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

Um nome nativo ou uma importação bem-sucedida não prova paridade. A lista abrange ports documentados e equivalências identificadas.

[Catálogo de gizmos](#toolkit-index) · [Progresso do projeto](#case-index) · [Capturas](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Guia de instalação](Guide-pt.txt)

### Contribuir


[Comunicar um problema](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="ru"></a>
## Русский · О проекте

**1.0.2 · [Совместимость](COMPATIBILITY.md).** Проверены 20 официальных пакетов Linux x86-64 от Welder 0.1.2 до 0.3.2. Точный список есть в руководстве по совместимости.

**[Модульные панели](WORKSPACE-PANES.md).** Щёлкните правой кнопкой в любом месте полосы вкладок, включая пустую область. Перетащите вкладку за её название или всю панель за ручку. Отпустите в центре, чтобы объединить вкладки, или у края, чтобы разделить целевую панель. Начальную раскладку можно сохранить в меню Workspace.

Familiar запускает программы Weldcome. Original открывает Welder без инструментов, управляемых Weldcome. Studio — другой интерфейс Weldcome.

Viewer: каналы и отображение слева, сравнение A/B по центру свободного места, действия справа. Меняются только промежутки между тремя компактными группами.

**Linux 1.0.1.** Плавающие панели Familiar по умолчанию выключены. В установщик включены библиотеки Linux, подробные сообщения об ошибках и отдельный повтор загрузки моделей Corridor Key.

**Familiar.** Стрелки изменяют разряд у курсора; колесо мыши работает как раньше. Новые фильтры продолжают края, сохраняя явный чёрный цвет. Панель Viewer использует больше места; папки в Read открываются одним щелчком.

Поддерживаемые фильтры сохраняют настройки границ в .nk. Полная совместимость при обмене файлами не гарантируется.

Полное соответствие не достигнуто. Даже у включённого инструмента могут быть открытые задачи; удачный рендер не подтверждает работу всех параметров и повторное открытие.

**82 / 292** Каталог gizmo · **43** Инструменты Familiar · **5 / 42** Закрытые случаи / всего

Начните с воспроизводимого случая: укажите инструмент, версию, систему и GPU, приложите минимальную сцену без личных данных и опишите ожидаемый и фактический результат. Предложите узкое исправление и проверьте параметры, рендер, сохранение и повторное открытие. Соблюдайте лицензии и сторонние уведомления.

### Что входит

| Что входит | Установщик 1.0.0 | Linux 1.0.1 | Статус |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | Портировано; нужны тесты |
| Familiar · Соответствие при импорте | 31 → 29 | 29 | Нужны дополнительные тесты |
| Familiar · Не портировано или заблокировано | 9 | 9 | Нет в установщике |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | Доступно |
| Survival Toolkit | 45 + 6 | 45 + 6 | Заблокировано / Ошибка задокументирована |
| Survival Toolkit | 159 | 159 | Ожидает проверки |

[Инструменты Familiar · Статус](#familiar-inventory) · [Каталог gizmo · Статус](#toolkit-index)

Пять дополнительных компонентов: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · установка, исправление, откат, возврат и удаление.

10 сравнений EXR; CTest 10/10 на CPU, программном и аппаратном Vulkan.

### Сборки по платформам

| Платформа | Статус |
| --- | --- |
| Linux x86-64 | [Совместимость: 20](COMPATIBILITY.md) |
| macOS | Автономное приложение для Apple Silicon, macOS 26+. Подпись ad hoc, без нотариального удостоверения. Результаты нативных тестов указаны для каждого пакета. [macOS](MACOS.md). |
| Windows x64 | Автономная предварительная версия для CPU x64. Результаты Wine указаны для пакета; проверка в Windows проводится отдельно. [Windows](WINDOWS-PREVIEW.md). |

Локальная интеграция и повторное использование модели проверены. Полная загрузка и GPU-инференс не входили в приёмку установщика.

Эталонная сборка — Linux x86-64 с Welder 0.2.9. Для дополнительных моделей нужна отдельная проверка оборудования.
Чистая установка · без компонентов

42 случая: 5 закрыты в исходном объёме, 37 открыты или отложены.

### Инструменты Familiar

**Восемь исходных ярлыков:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

Имя класса или успешный импорт не доказывают полного соответствия. Список охватывает подтверждённые порты и найденные аналоги.

[Каталог gizmo](#toolkit-index) · [Ход проекта](#case-index) · [Снимки экрана](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [Руководство по установке](Guide-ru.txt)

### Участие


[Сообщить о проблеме](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="zh"></a>
## 简体中文 · 项目概览

**1.0.2 · [兼容性](COMPATIBILITY.md).** 测试覆盖从 Welder 0.1.2 到 0.3.2 的 20 个指定官方 Linux x86-64 软件包，完整清单见兼容性指南。

**[模块化窗格](WORKSPACE-PANES.md).** 在标签栏任意位置（包括空白处）单击右键。拖动标签名称可移动单个标签，拖动窗格手柄可移动整个窗格。拖到中央可合并标签，拖到边缘可拆分目标窗格。可在 Workspace 菜单中保存启动布局。

Familiar 运行 Weldcome 的程序。Original 启动原版 Welder，不加载 Weldcome 管理的工具。Studio 是 Weldcome 的另一套界面。

Viewer：通道和显示控件靠左，A/B 对比在可用空间内居中，操作按钮靠右。调整宽度时只改变三个紧凑分组之间的间距。

**Linux 1.0.1.** Familiar 自带浮动面板，默认关闭。安装器还包含 Linux 库、详细错误提示和仅重试 Corridor Key 模型的选项。

**Familiar.** 方向键调整光标处的数位，滚轮功能保留。新增的滤镜节点延伸图像边缘，不替换显式黑色。Viewer 工具栏利用更多空间；在 Read 中单击可进入文件夹。

受支持的滤镜在 .nk 交换时保留边缘设置，不保证完整的往返兼容性。

暂不宣称全面兼容。已提供的工具也可能有未解决的情况；一次正确渲染不能证明所有控件和重新打开流程都正常。

**82 / 292** Gizmo 目录 · **43** Familiar 工具 · **5 / 42** 已关闭 / 全部用例

从可复现的问题入手：注明工具、版本、系统和 GPU，附上不含隐私信息的最小场景以及预期和实际结果。提交范围明确的补丁，并测试控件、渲染、保存和重新打开。请遵守相关许可证和第三方声明。

### 已包含内容

| 已包含内容 | 安装器 1.0.0 | Linux 1.0.1 | 状态 |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | 已移植；仍需测试 |
| Familiar · 导入对应功能 | 31 → 29 | 29 | 需进一步验证 |
| Familiar · 未移植或受阻 | 9 | 9 | 安装器未包含 |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | 已提供 |
| Survival Toolkit | 45 + 6 | 45 + 6 | 受阻 / 已记录失败 |
| Survival Toolkit | 159 | 159 | 待验证 |

[Familiar 工具 · 状态](#familiar-inventory) · [Gizmo 目录 · 状态](#toolkit-index)

五项可选组件: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · 安装、修复、回滚、恢复与卸载。

10 项 EXR 对比；CPU、软件 Vulkan、硬件 Vulkan 的 CTest 均为 10/10。

### 各平台版本

| 平台 | 状态 |
| --- | --- |
| Linux x86-64 | [兼容性: 20](COMPATIBILITY.md) |
| macOS | 适用于 Apple Silicon、macOS 26+ 的独立应用。采用临时签名，未经公证。原生测试以对应软件包的说明为准。 [macOS](MACOS.md). |
| Windows x64 | 独立的 x64 CPU 预览版。Wine 测试结果以对应软件包为准，原生 Windows 验证单独进行。 [Windows](WINDOWS-PREVIEW.md). |

已验证本地集成与模型复用。安装器验收未包含首次完整下载及 GPU 推理。

参考版本为使用 Welder 0.2.9 的 Linux x86-64。可选模型需要单独进行硬件测试。
全新安装 · 未选组件

42 个产品用例：5 个在原范围内关闭，37 个未完成或延期。

### Familiar 工具

**最初的 8 个快捷工具:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

原生标识或成功导入不代表功能完全一致。此处列出有证据的移植和已确认的对应项。

[Gizmo 目录](#toolkit-index) · [项目进度](#case-index) · [截图](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [安装指南](Guide-zh.txt)

### 参与贡献

仓库已公开。欢迎按适用许可贡献代码。

[报告问题](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="ja"></a>
## 日本語 · プロジェクト概要

**1.0.2 · [互換性](COMPATIBILITY.md).** Welder 0.1.2 から 0.3.2 までの公式 Linux x86-64 パッケージ20件を検証しました。正確な一覧は互換性ガイドをご覧ください。

**[モジュール式ペイン](WORKSPACE-PANES.md).** タブバーは空白部分も含めて右クリックできます。タブ名をドラッグするとタブだけ、ハンドルをドラッグするとペイン全体が移動します。中央にドロップするとタブがまとまり、端にドロップすると移動先が分割されます。起動時のレイアウトは Workspace メニューから保存できます。

Familiar は Weldcome の実行ファイルを使用します。Original は Weldcome 管理のツールなしで公式 Welder を起動します。Studio は Weldcome の別の画面構成です。

Viewer はチャンネル・表示を左、A/B 比較を空き領域の中央、操作を右に配置します。幅を変えても変化するのは三つのグループ間の間隔だけです。

**Linux 1.0.1.** Familiar のフローティングパネルは既定で無効です。Linux 1.0.1 は Linux ライブラリと詳細なエラー表示を備え、Corridor Key のモデルだけを再試行できます。

**Familiar.** 矢印キーでカーソル位置の桁を調整し、マウスホイールも引き続き使えます。新規フィルターは明示的な黒を維持したまま画像端を延長します。Viewer のツールバーが広くなり、Read ではフォルダーをクリック一回で開けます。

対応フィルターは .nk 形式で境界設定を保持します。完全な往復互換性を保証するものではありません。

完全な機能一致を保証するものではありません。収録済みでも未解決のケースがあり、レンダーの成功だけでは全コントロールや再読み込みを確認したことにはなりません。

**82 / 292** Gizmo カタログ · **43** Familiar ツール · **5 / 42** 完了 / 全ケース

再現可能なケースから始めてください。ツール、バージョン、OS、GPU、期待結果と実際の結果を記し、個人情報のない最小シーンを添付します。修正は範囲を絞り、操作・レンダー・保存・再読み込みを確認してください。ライセンスと第三者の通知を維持してください。

### 収録内容

| 収録内容 | インストーラー 1.0.0 | Linux 1.0.1 | 状態 |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | 移植済み・要追加テスト |
| Familiar · 読み込み時の対応 | 31 → 29 | 29 | 要追加検証 |
| Familiar · 未移植または保留 | 9 | 9 | インストーラー未収録 |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | 利用可能 |
| Survival Toolkit | 45 + 6 | 45 + 6 | 対応が保留 / 不具合を記録済み |
| Survival Toolkit | 159 | 159 | 検証待ち |

[Familiar ツール · 状態](#familiar-inventory) · [Gizmo カタログ · 状態](#toolkit-index)

5 つの追加コンポーネント: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · インストール、修復、ロールバック、復帰、削除。

EXR 比較 10 件。CTest は CPU、ソフトウェア Vulkan、ハードウェア Vulkan で各 10/10。

### プラットフォーム別ビルド

| プラットフォーム | 状態 |
| --- | --- |
| Linux x86-64 | [互換性: 20](COMPATIBILITY.md) |
| macOS | Apple Silicon、macOS 26 以降向けの独立アプリです。アドホック署名のみで公証なし。実機テストの状況は各パッケージの説明をご確認ください。 [macOS](MACOS.md). |
| Windows x64 | 独立した x64 CPU プレビュー版です。Wine のテスト結果は各パッケージの説明をご確認ください。実機 Windows の検証は別途行います。 [Windows](WINDOWS-PREVIEW.md). |

ローカル統合とモデルの再利用を検証済みです。完全な新規ダウンロードと GPU 推論はインストーラーの検証対象外です。

基準は Welder 0.2.9 を使う Linux x86-64 です。オプションのモデルは別途実機での確認が必要です。
新規インストール · 未選択

全 42 件。5 件が当初の範囲で完了、37 件は未完了または延期。

### Familiar ツール

**当初の8つのショートカット:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

ネイティブ名やインポートの成功だけでは完全な一致は確認できません。ここでは実績のある移植と判明した対応項目を掲載します。

[Gizmo カタログ](#toolkit-index) · [進捗](#case-index) · [スクリーンショット](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [インストールガイド](Guide-ja.txt)

### 貢献する


[問題を報告](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="ko"></a>
## 한국어 · 프로젝트 개요

**1.0.2 · [호환성](COMPATIBILITY.md).** Welder 0.1.2부터 0.3.2까지 공식 Linux x86-64 패키지 20개를 검증했습니다. 정확한 목록은 호환성 안내에 있습니다.

**[모듈식 패널](WORKSPACE-PANES.md).** 탭 표시줄의 빈 곳을 포함해 어디서든 마우스 오른쪽 버튼을 클릭하세요. 탭 이름을 끌면 해당 탭만, 손잡이를 끌면 패널 전체가 이동합니다. 가운데에 놓으면 탭이 합쳐지고 가장자리에 놓으면 대상 패널이 나뉩니다. Workspace 메뉴에서 시작 레이아웃을 저장할 수 있습니다.

Familiar는 Weldcome 실행 파일을 사용합니다. Original은 Weldcome에서 관리하는 도구 없이 기본 Welder를 엽니다. Studio는 Weldcome의 다른 인터페이스입니다.

Viewer는 채널과 표시를 왼쪽, A/B 비교를 빈 공간의 가운데, 작업 버튼을 오른쪽에 둡니다. 창 너비에 따라 세 그룹 사이의 간격만 바뀝니다.

**Linux 1.0.1.** Familiar의 플로팅 패널은 기본적으로 꺼져 있습니다. Linux 1.0.1은 Linux 라이브러리, 상세 오류 메시지, Corridor Key 모델만 다시 시도하는 기능을 제공합니다.

**Familiar.** 화살표 키로 커서 위치의 자릿값을 조정하고 마우스 휠은 그대로 사용합니다. 새 필터는 지정한 검은 영역을 유지하면서 이미지 가장자리를 확장합니다. Viewer 도구 모음은 공간을 더 활용하며 Read에서 한 번 클릭해 폴더를 열 수 있습니다.

지원되는 필터는 .nk 교환 시 경계 설정을 보존합니다. 전체 왕복 호환성을 보장하지는 않습니다.

완전한 기능 일치는 검증되지 않았습니다. 포함된 도구에도 미해결 사례가 있을 수 있으며 렌더 성공만으로 모든 제어와 다시 열기가 검증되지는 않습니다.

**82 / 292** Gizmo 카탈로그 · **43** Familiar 도구 · **5 / 42** 완료 사례 / 전체 사례

재현 가능한 사례 하나부터 시작하세요. 도구, 버전, OS, GPU와 예상 결과 및 실제 결과를 적고 개인정보가 없는 최소 장면을 첨부하세요. 범위가 작은 수정안을 제안하고 제어, 렌더, 저장 및 다시 열기를 검증하세요. 라이선스와 제3자 고지 사항을 지켜 주세요.

### 포함 항목

| 포함 항목 | 설치 프로그램 1.0.0 | Linux 1.0.1 | 상태 |
| --- | --- | --- | --- |
| Familiar Tools | 8 | 43 | 포팅됨 · 추가 테스트 필요 |
| Familiar · 가져오기 대응 항목 | 31 → 29 | 29 | 추가 검증 필요 |
| Familiar · 미포팅 또는 차단 | 9 | 9 | 설치 프로그램에 없음 |
| Partial Survival Toolkit | 82 / 292 | 82 / 292 | 사용 가능 |
| Survival Toolkit | 45 + 6 | 45 + 6 | 진행 차단 / 실패 기록됨 |
| Survival Toolkit | 159 | 159 | 검증 대기 |

[Familiar 도구 · 상태](#familiar-inventory) · [Gizmo 카탈로그 · 상태](#toolkit-index)

선택 구성 요소 5개: **Partial Survival Toolkit**, **Corridor Key**, **Corridor Key — including model installation**, **Familiar skin**, **Familiar tools**.

Familiar / Studio / Original · 설치, 복구, 롤백, 복원, 제거.

EXR 비교 10건. CPU, 소프트웨어 Vulkan, 하드웨어 Vulkan에서 CTest 각각 10/10.

### 플랫폼별 빌드

| 플랫폼 | 상태 |
| --- | --- |
| Linux x86-64 | [호환성: 20](COMPATIBILITY.md) |
| macOS | Apple Silicon, macOS 26 이상용 독립 앱입니다. 임시 서명만 적용되었으며 공증되지 않았습니다. 네이티브 테스트 범위는 해당 패키지 설명을 확인하세요. [macOS](MACOS.md). |
| Windows x64 | 독립형 x64 CPU 프리뷰입니다. Wine 결과는 해당 패키지 설명을 확인하세요. 실제 Windows 검증은 별도로 진행합니다. [Windows](WINDOWS-PREVIEW.md). |

로컬 통합과 기존 모델 재사용을 검증했습니다. 전체 신규 다운로드와 GPU 추론은 설치 프로그램 검증 범위에 포함되지 않았습니다.

기준은 Welder 0.2.9를 사용하는 Linux x86-64입니다. 선택 모델은 별도의 하드웨어 테스트가 필요합니다.
새 설치 · 구성 요소 없음

제품 사례 42개: 원래 범위에서 5개 완료, 37개 미완료 또는 보류.

### Familiar 도구

**기존 단축 도구 8개:** `BlinkScript`, `PointCloudGenerator`, `RadialDistort`, `Reconcile3D`, `SmartVector`, `SplineWarp3`, `VectorCornerPin`, `VectorDistort`.

네이티브 이름이나 가져오기 성공만으로 완전한 동등성이 입증되지는 않습니다. 근거가 있는 포트와 확인된 대응 항목을 정리했습니다.

[Gizmo 카탈로그](#toolkit-index) · [프로젝트 진행 상황](#case-index) · [스크린샷](#screenshots) · [1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1) · [설치 가이드](Guide-ko.txt)

### 기여하기

저장소는 공개되어 있습니다. 적용되는 라이선스에 따른 코드 기여를 환영합니다.

[문제 신고](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [LICENSE](LICENSE)

<a name="screenshots"></a>
## Screenshots

[![Current Familiar workspace on Linux](feature-workspace.webp)](SHOWCASE.md)

See the [visual walkthrough](SHOWCASE.md) for nodes, Floating Panels, the 3D Viewer and installation, with full-size originals and [downloadable demo scenes](Weldcome-Demo-Scenes.zip).

<a name="familiar-inventory"></a>
## Familiar · native ports and compatibility mappings

These rows distinguish the shortcut pack from the underlying engine. The audited reference engine listed 544 identifiers (316 in the official host); these are not counts of ports or of tested functionality. 1.0.0 ships eight shortcuts; the 1.0.1 Linux installer ships 43. A tick refers to a shortcut in the selected component, not to the underlying class being absent without the optional pack.

| Native class | 1.0.0 shortcut | 1.0.1 shortcut | Basis |
| --- | --- | --- | --- |
| `BlinkScript` | ✓ | ✓ | Original shortcut |
| `PointCloudGenerator` | ✓ | ✓ | Original shortcut |
| `RadialDistort` | ✓ | ✓ | Original shortcut |
| `Reconcile3D` | ✓ | ✓ | Original shortcut |
| `SmartVector` | ✓ | ✓ | Original shortcut |
| `SplineWarp3` | ✓ | ✓ | Original shortcut |
| `VectorCornerPin` | ✓ | ✓ | Original shortcut |
| `VectorDistort` | ✓ | ✓ | Original shortcut |
| `Keylight` | — | ✓ | Native work with evidence; tests scoped |
| `IBKColour` | — | ✓ | Native work with evidence; tests scoped |
| `IBKGimme` | — | ✓ | Native work with evidence; tests scoped |
| `Primatte3` | — | ✓ | Native work with evidence; tests scoped |
| `IDistort` | — | ✓ | Native work with evidence; tests scoped |
| `Grade` | — | ✓ | Native work with evidence; tests scoped |
| `Add32Pulldown` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `AdjustBBox` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Axis` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Bilateral` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Camera` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `CameraShake` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Card` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `CheckerBoard` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Convolve` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Defocus` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `DirBlur` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Dot` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Glow` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Grain` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `GridWarp` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Inpaint` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `KeyMix` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Light` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Merge` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Mirror` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Project3D` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `ReadGeo` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Remove32Pulldown` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Shuffle` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `SphericalTransform` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Text` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `Tracker` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `VectorBlur` | — | ✓ | Registered implementation via a mapped class; broader tests pending |
| `ZDefocus` | — | ✓ | Registered implementation via a mapped class; broader tests pending |

### Familiar · compatibility coverage

| Requested class | Native destination | Status |
| --- | --- | --- |
| `AdjBBox` | `AdjustBBox` | Registered; tests pending |
| `Axis3` | `Axis` | Registered; tests pending |
| `Axis4` | `Axis` | Registered; tests pending |
| `Bilateral2` | `Bilateral` | Registered; tests pending |
| `Bokeh` | `Defocus` | Registered; tests pending |
| `Camera3` | `Camera` | Registered; tests pending |
| `Camera4` | `Camera` | Registered; tests pending |
| `CameraShake3` | `CameraShake` | Registered; tests pending |
| `Card2` | `Card` | Registered; tests pending |
| `CheckerBoard2` | `CheckerBoard` | Registered; tests pending |
| `Convolve2` | `Convolve` | Registered; tests pending |
| `DirBlurWrapper` | `DirBlur` | Registered; tests pending |
| `Glow2` | `Glow` | Registered; tests pending |
| `Grain2` | `Grain` | Registered; tests pending |
| `GridWarp3` | `GridWarp` | Registered; tests pending |
| `Inpaint2` | `Inpaint` | Registered; tests pending |
| `Keymix` | `KeyMix` | Registered; tests pending |
| `Light3` | `Light` | Registered; tests pending |
| `Merge2` | `Merge` | Registered; tests pending |
| `Mirror2` | `Mirror` | Registered; tests pending |
| `PostageStamp` | `Dot` | Registered; tests pending |
| `Project3D2` | `Project3D` | Registered; tests pending |
| `ReadGeo2` | `ReadGeo` | Registered; tests pending |
| `Shuffle2` | `Shuffle` | Registered; tests pending |
| `SphericalTransform2` | `SphericalTransform` | Registered; tests pending |
| `Text2` | `Text` | Registered; tests pending |
| `Tracker4` | `Tracker` | Registered; tests pending |
| `VectorBlur2` | `VectorBlur` | Registered; tests pending |
| `ZDefocus2` | `ZDefocus` | Registered; tests pending |
| `add32p` | `Add32Pulldown` | Registered; tests pending |
| `remove32p` | `Remove32Pulldown` | Registered; tests pending |
| `Deblur` | — | No verified direct equivalent |
| `GeoFieldSet` | — | No verified direct equivalent |
| `GeoPointsToMesh` | — | No verified direct equivalent |
| `GridWarpTracker` | — | No verified direct equivalent |
| `LensDistortion2` | — | No verified direct equivalent |
| `ModifyRIB` | — | No verified direct equivalent |
| `Stabilize2D` | — | No verified direct equivalent |
| `UnrealReader` | — | No verified direct equivalent |
| `Upscale` | — | No verified direct equivalent |

### Toolkit · why a current build may not ship a gizmo

- **DeepSer:** installed in both builds. Advanced panel actions and exchange still have open tests.
- **HexColor:** a prototype importer correction passed five rendered controls; it is not in the sealed build and does not qualify as a current port.
- **ChromaSmear / Erode_Fine / MirrorBorder:** partial progress, but open functional defects. They are tracked, not passed off as complete ports.
- **159 awaiting validation:** a historical import or diagnostic is not enough to mark the whole gizmo as ported. This group needs case-level evidence.
- **Rule:** include genuinely working ports with remaining coverage marked as such. Known functional failures and unresolved redistributability stay out of an installer until resolved.

<a name="toolkit-index"></a>
## Partial Survival Toolkit · 292 entries

82 ship in the Linux reference catalog: 81 included plus DeepSer with follow-up. Of the 159 entries awaiting validation, one intentionally uses its SHA-256 reference as its identifier. It is not a missing or additional row.

### Included (81)

`NST_AntiAliasingFilter` · `NST_apChromaBlurNew` · `NST_apChromaMergeNew` · `NST_apChromaPremult` · `NST_apChromaUnpremult` · `NST_apDirLight` · `NST_apeScreenClean` · `NST_apFresnel` · `NST_BiasedSaturation` · `NST_BinaryAlpha` · `NST_ChannelCombiner` · `NST_ChannelControl` · `NST_ColorCopy` · `NST_ColorSmear` · `NST_Contrast` · `NST_ConvolutionMatrix` · `NST_CrossProductVector2` · `NST_CrossProductVector3` · `NST_Deep2VPosition` · `NST_DeepCopyBBox` · `NST_DeepCropSoft` · `NST_DeepFromDepth` · `NST_DeepFromPosition` · `NST_DeepHoldoutSmoother` · `NST_DeepKeyMix` · `NST_DeepMerge_Advanced` · `NST_DeepRecolorMatte` · `NST_DeepSampleCount` · `NST_DespillToColor` · `NST_Diffusion` · `NST_Distance3D` · `NST_DistanceBetween_CS` · `NST_DotProductVector2` · `NST_DotProductVector3` · `NST_DVPColorCorrect` · `NST_DVPsetLight` · `NST_DVPToImage` · `NST_Edge_Expand` · `NST_Edge_RimLight` · `NST_EdgeDetectAlias` · `NST_EdgeDetectPRO` · `NST_EdgeFromAlpha` · `NST_ErodeSmooth` · `NST_FrameHoldSpecial` · `NST_GammaPlus` · `NST_GenerateMatrix4` · `NST_GenerateSTMap` · `NST_GradeLayerPass` · `NST_HighPass` · `NST_iErode` · `NST_InvertMatrix4` · `NST_KeymixBBox` · `NST_LumaKeyer` · `NST_LumaToVector3` · `NST_MagnitudeVector2` · `NST_MagnitudeVector3` · `NST_MergeAll` · `NST_MergeBlend` · `NST_MonochromePlus` · `NST_MultiplyVector3Matrix3` · `NST_NAN_INF_Killer` · `NST_NormalizeVector2` · `NST_NormalizeVector3` · `NST_ProductMatrix4` · `NST_RotateMatrix4` · `NST_RotateVector2` · `NST_RotateVector3` · `NST_ScaleMatrix4` · `NST_ShadowMult` · `NST_Spill_Correct` · `NST_STMapToVector2` · `NST_Suppress_RGBCMY` · `NST_TransformVector3` · `NST_TranslateMatrix4` · `NST_TransposeMatrix4` · `NST_Vector2ToSTMap` · `NST_Vector3ToMatrix4` · `NST_Vectors_Direction` · `NST_Vectors_to_Degrees` · `NST_waveCustom` · `NST_WhiteBalance`

### Included with follow-up (1)

`NST_DeepSer`

### Blocked (45)

`NST_AdditiveKeyerPro` · `NST_aeRefracTHOR` · `NST_aeRelight2D` · `NST_aeShadows` · `NST_AnimationCurve` · `NST_apChroma` · `NST_apChromaTransformNew` · `NST_apDespill` · `NST_apEdgeCrush` · `NST_apEdgePush` · `NST_apeScreenGrow` · `NST_apLoop` · `NST_aPMatte_v2` · `NST_apViewerBlocker` · `NST_apVignette` · `NST_AutoCropTool` · `NST_BBoxToFormat` · `NST_BeautifulSkin` · `NST_BlacksExpon` · `NST_BlacksMatch` · `NST_bm_CurveRemapper` · `NST_bm_MatteCheck` · `NST_bm_NoiseGen` · `NST_bm_OpticalGlow` · `NST_bm_OpticalLightwrap` · `NST_C44Kernel` · `NST_CellNoise` · `NST_ChannelCreator` · `NST_ChromaSmear` · `NST_Chromatik` · `NST_ColorSampler` · `NST_ConstantPro` · `NST_ContactSheetAuto` · `NST_DasGrain` · `NST_DeflickerVelocity` · `NST_deHaze` · `NST_DirectionalBlur` · `NST_Edge` · `NST_Erode_Fine` · `NST_ExponBlurSimple` · `NST_FastComplexityDistort` · `NST_FillSampler` · `NST_FractalBlur` · `NST_FrameFiller` · `NST_FrameMedian`

### Documented failure (6)

`NST_Halation` · `NST_HexColor` · `NST_HighlightSuppress` · `NST_MirrorBorder` · `NST_VoronoiGradient` · `NST_WhiteSoftClip`

### Awaiting validation (159)

`SHA-256 e46b769c2273…` · `NST_aPCard` · `NST_apeGlow` · `NST_AutoFlare2` · `NST_bm_CameraShake` · `NST_BokehBuilder` · `NST_CameraNormals` · `NST_CardToTrack` · `NST_CardToTrack2` · `NST_CatsEyeDefocus` · `NST_ConvertPNZ` · `NST_CornerPin2D_Matrix` · `NST_CProject` · `NST_CProject2` · `NST_Deep2VP` · `NST_DeepBoolean` · `NST_DefocusSwirlyBokeh` · `NST_DummyCam` · `NST_DVP_Shader` · `NST_DVP_ToonShader` · `NST_DVPattern` · `NST_DVPfresnel` · `NST_DVPmatte` · `NST_DVPortal` · `NST_DVPrelight` · `NST_DVPrelightPT` · `NST_DVProjection` · `NST_DVPscene` · `NST_Emission` · `NST_EnvReflect_BB` · `NST_ExponGlow` · `NST_F_P_Project` · `NST_F_P_Ramp` · `NST_FlareSuperStar` · `NST_fxT_ChromaticAberration` · `NST_GeoToPoints` · `NST_Glass` · `NST_Glow_Exponential` · `NST_GlueP` · `NST_GodRaysProjector` · `NST_GradMagic` · `NST_Grain_Advanced` · `NST_GUI_Switch` · `NST_GuidedBlur` · `NST_h_gradienteditor` · `NST_h_silk` · `NST_h_stickit` · `NST_HeatWave` · `NST_HSL_Tool` · `NST_iBlurU` · `NST_iConvolve` · `NST_ID_Extractor` · `NST_IIDistort` · `NST_ImagePlane3D` · `NST_iMorph` · `NST_iMorph_v2` · `NST_InjectMatteChannel` · `NST_InverseMatrix33` · `NST_InverseMatrix44` · `NST_InvertAxis` · `NST_iTransform_ae` · `NST_ITransformU` · `NST_KeyChew` · `NST_KillOutline` · `NST_LabelFromRead` · `NST_LensEngine` · `NST_Lightning3D` · `NST_LightSwitch` · `NST_LightWrapPro` · `NST_LineTool` · `NST_Looper` · `NST_LumaGrain` · `NST_Matrix4x4_Inverse` · `NST_Matrix4x4Math` · `NST_MECfiller` · `NST_MergeAtmos` · `NST_MirrorDimension` · `NST_MorphDissolve` · `NST_MotionBlurPaint` · `NST_mScatterGeo` · `NST_N_Reflection` · `NST_Noise3D_spin` · `NST_Noise3DTexture` · `NST_NoiseAdvanced` · `NST_NormalsRotate` · `NST_origami` · `NST_P2N` · `NST_P2Z` · `NST_P_Noise_Advanced` · `NST_ParticleKiller` · `NST_ParticleLights` · `NST_PerspectiveGuide` · `NST_PlanarProjection` · `NST_PlotScanline` · `NST_PointCloudKeyer` · `NST_PosMatte_MJ` · `NST_PosPattern_MJ` · `NST_PosProjection_MJ` · `NST_Pyclopedia` · `NST_Python_and_TCL` · `NST_RadialAdvanced` · `NST_RadialDilate` · `NST_RainMaker` · `NST_Randomizer` · `NST_RankFilter` · `NST_RayDeepAO` · `NST_Reconcile3DFast` · `NST_Relight_bb` · `NST_Relight_Simple` · `NST_renameChannels` · `NST_ReProject_3D` · `NST_Rings_of_Power` · `NST_RotoCentroid` · `NST_RotoPaintTransform` · `NST_RotoQC` · `NST_RP_Reformat` · `NST_SceneDepthCalculator` · `NST_SimpleSSS` · `NST_SkyMatte` · `NST_SliceTool` · `NST_Sparky` · `NST_SpotFlare` · `NST_SpotLight` · `NST_SSMesh` · `NST_STmapInverse` · `NST_streamCart` · `NST_Symmetry` · `NST_TimeMachine` · `NST_TProject` · `NST_TProject2` · `NST_TransformCutOut` · `NST_TransformMatrix` · `NST_TransformMatrix4` · `NST_TransformMix` · `NST_TransformVector2` · `NST_Unify3DCoordinate` · `NST_UV_Map` · `NST_UV_Mapper` · `NST_UVEditor` · `NST_vector3DMathExpression` · `NST_VectorExtendEdge` · `NST_VectorTracker` · `NST_viewer_render` · `NST_WaterLens` · `NST_waterSchmutz` · `NST_waveGrade` · `NST_WaveletBlur` · `NST_waveMaker` · `NST_waveMerge` · `NST_waveRetime` · `NST_X_Aton_Volumetrics` · `NST_X_Denoise` · `NST_X_Distort` · `NST_X_Sharpen` · `NST_X_Soften` · `NST_X_Tesla` · `NST_Z2N` · `NST_Z2P` · `NST_ZeroAxis`

<a name="case-index"></a>
## Progress index · 42 cases

| ID | Scope | Status |
| --- | --- | --- |
| G01 | MirrorBorder · AutoCrop | Open |
| G02 | Multiply · mask | Open |
| G03 | MirrorBorder · Crop | Open |
| G04 | Edge_Expand · Edge Matte | Verified within original scope |
| G05 | Edge_Expand · panel | Verified within original scope |
| G06 | Edge_Expand · catalog | Verified within original scope |
| G07 | ChromaSmear · VectorBlur | Open |
| G08 | HexColor | Open |
| G09 | VoronoiGradient | Open |
| G10 | DeepSer · buttons | Open |
| G11 | DeepSer · separators | Open |
| G12 | DeepSer · sample discard | Open |
| G13 | Glass · depth / IDistort | Open |
| V01 | VectorDistort · inverse | Open |
| V02 | VectorDistort · producer/sampler | Open |
| V03 | VectorCornerPin | Open |
| V04 | SmartVector · occlusion | Open |
| V05 | EXR vector cache | Open |
| D01 | PointCloudGenerator | Open |
| D02 | Reconcile3D | Open |
| P01 | Historical patches | Open |
| P02 | ParticleGrid | Open |
| P03 | ParticleSettings | Open |
| P04 | MotionAlign / LookAt | Open |
| P05 | Cache invalidation | Open |
| P06 | ParticleGrid / ParticleShockWave | Open |
| P07 | Output window | Open |
| P08 | ParticleEmitter | Open |
| P09 | ParticleBounce / LookAt / ParticleFuse / ParticleFieldForce | Open |
| P10 | Attributes and evaluation order | Open |
| F01 | Operator coverage | Open |
| F02 | History and render queues | Open |
| F03 | Ultimatte | Deferred |
| F04 | 31 Familiar equivalences | Open |
| F05 | Node graph | Open |
| F06 | Mixed display scaling | Open |
| F07 | Drawing tablet | Open |
| F08 | 3D navigation | Open |
| F09 | OpenFX extensions | Open |
| F10 | 3D viewport | Verified within original scope |
| F11 | Corridor Key workflow | Verified within original scope |
| L01 | Rights and notices | Open |

## Particle coverage

36 classes · 642 observations · 627 matches · 13 differences · 2 without reference geometry.

| Class | Observations | Matches | Differences | No reference geometry |
| --- | ---: | ---: | ---: | ---: |
| ParticleSettings | 28 | 20 | 6 | 2 |
| ParticleEmitter | 14 | 14 | 0 | 0 |
| ParticleGrid | 28 | 21 | 7 | 0 |
| ParticleMerge | 14 | 14 | 0 | 0 |
| ParticleInfo | 14 | 14 | 0 | 0 |
| ParticleToGeo | 14 | 14 | 0 | 0 |
| ParticleDirection | 14 | 14 | 0 | 0 |
| ParticleDirectionalForce | 14 | 14 | 0 | 0 |
| ParticleGravity | 14 | 14 | 0 | 0 |
| ParticleDrag2 | 14 | 14 | 0 | 0 |
| ParticlePointForce | 14 | 14 | 0 | 0 |
| ParticleSpeedLimit | 14 | 14 | 0 | 0 |
| ParticleWind | 14 | 14 | 0 | 0 |
| ParticleTurbulence | 14 | 14 | 0 | 0 |
| ParticleAttractToSphere | 14 | 14 | 0 | 0 |
| ParticleConstrainToSphere | 14 | 14 | 0 | 0 |
| ParticleBounce | 28 | 28 | 0 | 0 |
| ParticleCylinderFlow | 14 | 14 | 0 | 0 |
| ParticleDistributeSphere | 14 | 14 | 0 | 0 |
| ParticleHelixFlow | 14 | 14 | 0 | 0 |
| ParticleShockWave | 14 | 14 | 0 | 0 |
| ParticleVortex | 14 | 14 | 0 | 0 |
| ParticleColorByAge | 14 | 14 | 0 | 0 |
| ParticleCurve | 14 | 14 | 0 | 0 |
| ParticleLookAt | 28 | 28 | 0 | 0 |
| ParticleMotionAlign | 28 | 28 | 0 | 0 |
| ParticleProjectDisplace | 14 | 14 | 0 | 0 |
| ParticleProjectImage | 14 | 14 | 0 | 0 |
| ParticleKill | 14 | 14 | 0 | 0 |
| ParticleSpawn | 14 | 14 | 0 | 0 |
| ParticleFuse | 28 | 28 | 0 | 0 |
| ParticleFlock | 14 | 14 | 0 | 0 |
| ParticleCache | 12 | 12 | 0 | 0 |
| ParticleFieldForce | 70 | 70 | 0 | 0 |
| ParticleExpression | 14 | 14 | 0 | 0 |
| ParticleBlinkScript | 14 | 14 | 0 | 0 |

**OPUS BRAIN DEV** · Credits and licensing follow the [project’s terms](LICENSE) and the component notices included in the release.
