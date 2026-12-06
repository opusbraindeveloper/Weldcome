![Weldcome · Familiar skin for Welder](Weldcome.png)

# Weldcome Manager · Familiar

Weldcome configura el perfil **Familiar** en **Welder**. Desde un mismo asistente puedes elegir el aspecto, añadir herramientas de composición, activar la integración de **Corridor Key** y reparar o revertir la instalación.

[Descargas y fuentes de la versión 1.0.0](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.0) · [Kit de desarrollo y pruebas](Weldcome-repositorio.zip)

## Instalación en Linux x86-64

1. Descarga el instalador Linux y el fichero de huellas desde la release. Compara el SHA-256 del ZIP antes de extraerlo.
2. Prepara una copia de Welder 0.2.9 oficial. El asistente requiere una sesión gráfica, Python 3, PyGObject, GTK 3 y un destino con permisos POSIX.
3. Extrae el ZIP completo y abre `install.sh`. Selecciona la carpeta de Welder, el idioma y los componentes. Revisa el resumen y confirma.
4. Abre Welder para comprobar el perfil y las herramientas. Vuelve al asistente para modificar, reparar o desinstalar. La descarga opcional de modelos se ofrece por separado.

### Guías del instalador

[de](Guide-de.txt) · [en](Guide-en.txt) · [es](Guide-es.txt) · [fr](Guide-fr.txt) · [it](Guide-it.txt) · [ja](Guide-ja.txt) · [ko](Guide-ko.txt) · [pt](Guide-pt.txt) · [ru](Guide-ru.txt) · [zh](Guide-zh.txt)

## El asistente

| Instalación limpia | Componentes instalados |
| --- | --- |
| ![Selección inicial en inglés](clean-en.png) | ![Componentes detectados en español](installed-es.png) |

[Reparación en inglés](installed-en.png) · [Aviso de compatibilidad](untested-en.png)

## Objetivos y estado

| Objetivo | Estado en 1.0.0 |
| --- | --- |
| Instalador gráfico Linux, diez idiomas y cinco opciones de componentes | Cumplido sobre Welder 0.2.9 oficial x86-64 |
| Partial Survival Toolkit y Familiar tools | 82 gizmos y ocho accesos nativos verificados |
| Instalar, modificar, reparar, reinstalar, revertir y desinstalar | Verificado en réplicas Linux |
| Corridor Key con recursos locales | Integración y reutilización verificadas. Descarga completa e inferencia GPU pendientes de validación |
| Regresión de imagen y motor | Diez comparaciones EXR sin error de muestra. CTest 10/10 en CPU, Vulkan por software y Vulkan por hardware |
| Windows x64 | Pendiente de port con MinGW-w64 y pruebas de instalación, reparación, render y rollback en Windows |
| macOS | Pendiente de compilación con SDK nativo, empaquetado y pruebas por arquitectura. Firma y notarización por verificar |

## Para desarrolladores y testers

La release contiene el instalador completo, el árbol de fuentes nativas y el handover de QA. El kit del repositorio contiene la envoltura editable, documentación del catálogo, criterios de aceptación y plantilla de incidencias. Verifica los archivos con `SHA256SUMS`. Empieza por `HANDOVER.md` dentro del archivo de QA y `src/BUILD.md` dentro del archivo de fuentes. En Windows y macOS, registra sistema, arquitectura, versión del host, huella del paquete y resultado de cada prueba.

## Créditos y licencias

**Welder** es el compositor anfitrión y el origen del código nativo de referencia. **Corridor Key** es el proyecto de keying integrado como componente opcional. **OPUS BRAIN DEVELOPER** publica Weldcome Manager y el perfil Familiar. Cada componente conserva su licencia y sus atribuciones. Consulta `src/LICENSE`, `src/THIRD_PARTY_NOTICES.md` y los avisos incluidos con el instalador para conocer los términos de los componentes distribuidos.

[Welder · proyecto original](https://github.com/weldereffects/welder) · [Corridor Key · Niko Pueringer / Corridor](https://github.com/nikopueringer/CorridorKey2.0)
