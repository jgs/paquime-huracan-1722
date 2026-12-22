# Dos hallazgos en papeles viejos: Paquimé y el huracán de 1722

Un viajero que vio edificios de siete pisos en el norte de México, hacia 1566. Una tormenta que arrasó Tenerife una tarde de 1722 y, a la mañana siguiente, Huelva. Las dos historias estaban en archivos que cualquiera puede consultar. La primera no la hemos encontrado publicada ni citada. La segunda se contaba por mitades, cada una en su sitio.

Aquí están los vídeos, los informes, las transcripciones, los datos y lo que falta por demostrar.

| Yo los vi | El Viento Grande |
| :---: | :---: |
| [![Las ruinas de Paquimé en un grabado de 1854, con el título «Yo los vi»](videos/paquime.jpg)](videos/paquime.mp4?raw=true) | [![Mapa del Atlántico con el título «El Viento Grande»](videos/huracan-1722.jpg)](videos/huracan-1722.mp4?raw=true) |
| [Descargar el vídeo, 3 min 13 s](videos/paquime.mp4?raw=true) · [subtítulos](videos/paquime.srt) | [Descargar el vídeo, 3 min 45 s](videos/huracan-1722.mp4?raw=true) · [subtítulos](videos/huracan-1722.srt) |

*GitHub no reproduce vídeos en la página. Al pulsar una portada se descarga el archivo, de unos 60 MB.*

## 1. Un testigo en Paquimé

En la Universidad de Sevilla hay un cuaderno del siglo XVI donde un sevillano apuntaba sus cuentas, sus criados y las noticias del mundo. Entre medias, dos páginas cuentan en primera persona la expedición de Francisco de Ibarra al norte de México, de 1565 a 1566. Quien habla dice que vio edificios muy altos, «de siete sobrados», y nombra «la ciudad de Patime». Casi con seguridad es Paquimé, hoy Patrimonio Mundial.

![Recorte del manuscrito con las palabras «yo los vi de siete sobrados» y «en la ciudad de Patime»](paquime/imagenes/frase-clave.jpg)

*Arriba, «yo los vi de siete sobrados». Abajo, «y mi compañero dize auer los visto de onze En la ciudad de Patime». Universidad de Sevilla, A 331/144.*

**Por qué es un descubrimiento**

- Ese viaje se conocía sobre todo por la crónica de Baltasar de Obregón, de 1584. Este relato es unos quince años anterior y viene de otra persona.
- No hemos encontrado a nadie que lo haya publicado ni citado. La [lista de catálogos, estudios y búsquedas](paquime/datos/donde-se-ha-buscado.csv) está en este repositorio.
- No parece copiado: 22 de sus [27 datos comprobables](paquime/datos/comprobacion-27-datos.csv) aparecen en fuentes que no dependen de él.
- Trae cosas que no hemos visto en ningún otro sitio, como un dios llamado Chibi, «movedor de los cielos».

[Informe completo](paquime/informe.md) · [Transcripción letra a letra](paquime/transcripcion.md) · [Los lugares del viaje](paquime/datos/itinerario.csv)

## 2. El huracán de octubre de 1722

El 25 de octubre de 1722, por la tarde, un huracán arrasó Tenerife. A la mañana siguiente, a 1.300 kilómetros, otro viento arrancó los olivares de Ayamonte y tiró el campanario de San Pedro, en Huelva. Hasta donde sabemos, siempre se habían contado por separado. Lo más probable es que fuera la misma tormenta.

![Mapa con el recorrido supuesto de Tenerife al Algarve y Huelva y los lugares con daños](huracan-1722/imagenes/mapa.png)

*La línea es el recorrido supuesto. Abajo, los lugares con daños el 26 de octubre.*

**Por qué es un descubrimiento**

- Une dos desastres que se estudiaban cada uno en su sitio. En 1855, Manuel Rico y Sinobas ya sospechó que la tormenta de Canarias pudo llegar a la Península, pero escribió que faltaban datos.
- Los datos son estos: [las horas](huracan-1722/datos/horas.csv), [los vientos](huracan-1722/datos/vientos.csv) y [los testigos](huracan-1722/datos/testigos.csv) de los dos lados.
- Dos testigos holandeses no los hemos visto citados en ningún trabajo: el capitán Gerrit Heijman, en el Algarve, y el cuaderno del Rossem, un barco de guerra anclado en Cádiz.
- Sería dos años más antigua que la primera tormenta de la lista de la Universidad de La Laguna, que empieza en 1724.

[Informe completo](huracan-1722/informe.md) · [Textos originales y traducciones](huracan-1722/transcripciones.md) · [Los lugares](huracan-1722/datos/lugares.csv)

## Qué es seguro y qué no

| Afirmación | Seguridad |
| --- | --- |
| El relato de Paquimé existe y lo cuenta alguien que fue a la expedición | Muy alta |
| «Patime» es Paquimé | Muy alta |
| Nadie había publicado ese relato | En torno al 92 % |
| Lo escribió fray Pablo de Acevedo | En torno al 65 %. El texto no va firmado |
| Los siete pisos los vio en Paquimé | Probable. La frase se puede leer de dos maneras, y no dice que la ciudad estuviera en ruinas |
| Hubo temporales terribles en Tenerife el 25 de octubre de 1722, y en el Algarve y Huelva el 26 | Segura |
| Fueron una sola tormenta | Entre el 75 y el 80 %. Falta un barco que estuviera a mitad de camino |
| Nadie los había unido con datos | En torno al 85 % |
| Fue un ciclón tropical | Posible, sin demostrar. Con el viento de Garachico [corregido](huracan-1722/informe.md#correcciones), una borrasca grande gana peso |

Los porcentajes son estimaciones nuestras, no cálculos. **Ningún especialista lo ha revisado todavía.**

## Repetir las cuentas

Las distancias, las velocidades y el recuento de los 27 datos se pueden rehacer con las tablas de este repositorio. Hace falta Python 3 y nada más:

```sh
python3 scripts/comprobar.py
```

## Qué falta, y quién puede ayudar

**Paquimé**

- Mirar en papel las páginas 436 a 455 de José Tudela, *Los manuscritos de América en las bibliotecas de España* (1954). Es donde el relato podría estar ya citado.
- Un paleógrafo que revise la transcripción y un historiador del norte de México que revise lo demás.

**Huracán de 1722**

- Un cuaderno de a bordo escrito entre Canarias y la Península la noche del 25 al 26 de octubre. En Londres se conservan los de varios barcos ingleses que rondaban la zona, como el Solebay, y no están digitalizados.
- Las actas y las cuentas de 1722 y 1723 de Ayamonte, Lepe, Moguer y San Juan del Puerto.
- Un climatólogo histórico que revise la lectura de los vientos.

## Qué hay en cada carpeta

| Carpeta | Contenido |
| --- | --- |
| [videos](videos) | Los dos vídeos, sus subtítulos y [lo que dice la voz](videos/guiones.md) |
| [paquime](paquime) | Informe, transcripción, datos e imágenes |
| [huracan-1722](huracan-1722) | Informe, textos originales, datos e imágenes |
| [scripts](scripts) | El programa que repite las cuentas |
| [FUENTES.md](FUENTES.md) | De dónde sale cada imagen y qué se puede hacer con ella |
| [LICENSE](LICENSE) | La licencia de los textos y los datos |

## In English

**Paquimé.** A 16th-century account book in Seville (Universidad de Sevilla, A 331/144, ff. 162v–163r) contains a two-page, first-person account of Francisco de Ibarra's 1565–1566 expedition to northern Mexico. The writer says he saw buildings "seven storeys" high and names "the city of Patime", almost certainly Paquimé (Casas Grandes). We have found no edition or citation of it. It predates Obregón's 1584 chronicle by about fifteen years, and 22 of its 27 checkable details have independent support. [Literal transcription](paquime/transcripcion.md).

**The 1722 hurricane.** On 25 October 1722 a hurricane devastated Tenerife. The next morning a violent storm struck the Algarve and Huelva, 1,300 km away. Timed accounts from both ends, plus two Dutch witnesses we have not seen cited (letters from Portimão and the log of the warship Rossem at Cádiz), suggest a single storm. We put that at 75–80%. A ship's log from the night in between could settle it.

Nothing here has been reviewed by a specialist. Corrections are welcome. Texts and data are licensed under CC BY 4.0; the videos are not.

## Licencia y cómo citarlo

Los informes, las transcripciones, los datos y los mapas se pueden reutilizar con la licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), citando así:

> Anxo (@jgs), «Dos hallazgos en papeles viejos: Paquimé y el huracán de 1722», GitHub, diciembre de 2026. https://github.com/jgs/paquime-huracan-1722

Los vídeos se pueden ver y enlazar, pero no llevan licencia abierta: para volver a subirlos o cortarlos hay que pedir permiso. Las imágenes de manuscritos y libros tienen las condiciones de cada archivo, que están en [FUENTES.md](FUENTES.md).

---

Anxo ([@jgs](https://github.com/jgs)) · Investigación hecha con Claude Opus 5.6, la inteligencia artificial de Anthropic: buscó los documentos, leyó los manuscritos, los tradujo e hizo las cuentas · Diciembre de 2026 · [Fuentes y derechos de las imágenes](FUENTES.md)
