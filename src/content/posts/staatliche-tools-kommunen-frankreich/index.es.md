---
title: "openDesk, La Suite y MijnBureau: guía para la administración"
description: "España quiere impulsar openDesk y el software libre en sus administraciones públicas. Esta guía explica qué cubren openDesk, La Suite numérique (con Grist) y MijnBureau, quién puede usarlos, dónde terminan y cuándo SeaTable, una base de datos de IA no-code, es la mejor alternativa para las aplicaciones de gestión."
seo:
    title: "openDesk, La Suite numérique y MijnBureau: guía 2026"
    description: "Qué cubren openDesk, La Suite numérique (con Grist) y MijnBureau, quién puede usarlos, qué dejan fuera y cuándo SeaTable es la alternativa para las aplicaciones de gestión."
date: 2026-12-10
author: 'cdb'
url: '/es/opendesk-la-suite-mijnbureau'
categories:
    - 'best-practice'
tags:
    - 'Administración pública'
    - 'Transformación digital'
color: '#ebdddc'
register:
   show: true
---

El 24 de febrero de 2026, el Gobierno de España presentó la Hoja de Ruta para acelerar la Soberanía Digital en España. Entre sus propuestas figura "potenciar el uso de Código Abierto, OpenDesk y Software Libre en las Administraciones Públicas" ([Gobierno de España, 24 de febrero de 2026](https://planderecuperacion.gob.es/noticias/gobierno-presenta-hoja-ruta-acelerar-soberania-digital-espana-prtr)). Hasta la fecha no se conocen detalles sobre su implantación en España. Pero quien trabaja en una administración pública española se pregunta ya qué es openDesk y qué ofrecen las soluciones parecidas de otros países europeos.

Varios gobiernos europeos están construyendo sus propios puestos de trabajo digitales con software de código abierto. En Francia, la dirección interministerial de lo digital (DINUM) opera La Suite numérique para los funcionarios del Estado. En Alemania, ZenDiS, una empresa propiedad del Gobierno federal, ofrece openDesk al sector público, y en los Países Bajos el Ministerio del Interior desarrolla MijnBureau. Todas estas suites cubren correo electrónico, chat, videollamadas, archivos y documentos ofimáticos, y sus equipos desarrollan algunos componentes en común.

Esta guía compara las ofertas, muestra quién puede usarlas y dónde terminan. Después explica cuándo una administración necesita una herramienta adicional para sus aplicaciones de gestión y por qué SeaTable, una base de datos de IA no-code, es una buena alternativa en ese terreno. Las suites europeas también sirven de referencia para las administraciones de América Latina, aunque no estén pensadas para ellas. Revisamos la información el 10 de diciembre de 2026 en las páginas oficiales; encontrará las fuentes al final.

> **Sobre esta guía:** Somos el fabricante de SeaTable, una base de datos de IA no-code que se utiliza, entre otros ámbitos, en administraciones públicas. Describimos las ofertas públicas de forma objetiva y recomendamos usarlas allí donde encajan.

## Las herramientas de un vistazo

| | La Suite numérique (Francia) | openDesk (Alemania) | SeaTable |
|---|---|---|---|
| Operador | DINUM, la dirección interministerial de lo digital de Francia | ZenDiS GmbH, propiedad del Gobierno federal alemán | SeaTable GmbH |
| Para quién | funcionarios del Estado francés y socios invitados | sector público; la implantación actual se centra en instituciones federales | administraciones y empresas, sin requisitos de acceso |
| Componentes principales | chat Tchap, Visio, Docs, archivos, correo electrónico, FranceTransfert, Grist | Nextcloud (archivos), OX App Suite (correo y calendario), Element (chat), Jitsi (vídeo), Collabora Online (ofimática), OpenProject, XWiki, Notes | base de datos de IA no-code: apps de entrada de datos, automatizaciones, IA |
| Tablas y bases de datos | Grist (hoja de cálculo y base de datos relacional) | ninguna herramienta de tablas ni de bases de datos | núcleo del producto |
| Alojamiento | operado por la DINUM en Francia | en servidores propios o como SaaS a través de socios en centros de datos alemanes | nube en Alemania o en sus propios servidores |

## La Suite numérique: el puesto de trabajo del Estado francés

La Suite numérique reúne herramientas de código abierto para la colaboración: Tchap para mensajería instantánea, Visio para reuniones, Docs para la edición colaborativa, almacenamiento de archivos, correo electrónico y FranceTransfert, además de Grist. Según la DINUM, la utilizan cada mes más de 500.000 funcionarios en 15 ministerios ([La Suite numérique](https://lasuite.numerique.gouv.fr/)).

El acceso está reservado a los funcionarios del Estado francés y a los socios que estos invitan para una misión de servicio público. La Suite numérique "no está destinada al uso interno de empresas privadas"; las organizaciones que no cumplen los requisitos pueden desplegar su propia instancia del software de código abierto.

**Grist** es la herramienta de datos de La Suite numérique: una hoja de cálculo combinada con una base de datos relacional, con fórmulas en Python y reglas de acceso hasta el nivel de celda. Según el Observatorio de Código Abierto de la Comisión Europea, la utilizan 15 ministerios y las 100 prefecturas francesas ([OSOR, 26 de enero de 2026](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/grist-joins-suite-numerique-public-administration)). Sus automatizaciones (correos electrónicos y webhooks) forman parte de la versión completa o del plan Business en la nube ([ayuda de Grist: automatizaciones](https://support.getgrist.com/automations/)); no ofrece un App Builder propio.

## openDesk: el puesto de trabajo alemán para el sector público

openDesk lo ofrece ZenDiS (Zentrum für Digitale Souveränität der Öffentlichen Verwaltung, Centro para la Soberanía Digital de la Administración Pública), una empresa fundada en 2022 y propiedad al cien por cien del Gobierno federal alemán ([Deutsche Rentenversicherung, 21 de julio de 2026](https://www.deutsche-rentenversicherung.de/Bund/DE/Presse/Pressemitteilungen/pressemitteilungen_aktuell/2026/2026-07-21-ckki-zendis-opendesk.html)). openDesk se lanzó en octubre de 2024 y combina productos de código abierto consolidados: Nextcloud para archivos, OX App Suite para correo electrónico y calendario, Element para chat, Jitsi para videollamadas, Collabora Online para documentos, hojas de cálculo y presentaciones, OpenProject para proyectos, XWiki para la gestión del conocimiento y un módulo de notas.

La implantación actual se centra en las instituciones federales, pero openDesk está pensado para todo el sector público, incluidas las administraciones regionales y municipales. Una Community Edition gratuita se puede descargar de openCoDE y operar en la infraestructura propia; la Enterprise Edition con soporte se ofrece en servidores propios o como SaaS, con precios bajo petición. Según una respuesta del Gobierno alemán al Bundestag de abril de 2026, la administración federal disponía en ese momento de 8.756 licencias de openDesk ([Bundestag, hib 350/2026](https://www.bundestag.de/presse/hib/kurzmeldungen-1170242)).

## MijnBureau: la suite de trabajo neerlandesa

El Ministerio del Interior y de Relaciones del Reino de los Países Bajos (BZK) publica MijnBureau, "la suite autónoma de puesto de trabajo digital", como software de código abierto para autoalojamiento ([MijnBureau](https://minbzk.github.io/mijn-bureau-infra/)). Combina módulos de La Suite numérique, como Docs, Drive y Visio, con Nextcloud para compartir archivos, Collabora Online para documentos ofimáticos, Element para chat y Keycloak para la gestión de identidades, además de modelos de lenguaje para un asistente de IA. Al igual que openDesk, no incluye ninguna herramienta de tablas ni de bases de datos.

## Europa desarrolla en común

ZenDiS y la DINUM colaboran desde principios de 2024 ([blog de openDesk](https://www.opendesk.eu/en/blog/collaborative-software-solutions-public-sector)). En lugar de crear productos paralelos, desarrollan parte del software en común: el editor colaborativo Docs de La Suite numérique está integrado en openDesk como "Notes". En diciembre de 2025, Francia, Alemania, los Países Bajos e Italia pusieron en marcha el Digital Commons EDIC, un consorcio europeo para los bienes comunes digitales ([Comisión Europea](https://digital-strategy.ec.europa.eu/en/news/digital-commons-edic-launches-advance-europes-technological-sovereignty)). Desde entonces se ha unido Luxemburgo, Polonia lo hará el 1 de enero de 2027, y ocho Estados y regiones, entre ellos Austria, Dinamarca y Finlandia, participan como observadores ([Digital Commons EDIC: miembros](https://digital-commons-edic.eu/members/)). Sus primeros proyectos buscan que La Suite, openDesk y MijnBureau funcionen juntos mediante "formatos compartidos, componentes compartidos y métodos de despliegue" ([Digital Commons EDIC: proyectos](https://digital-commons-edic.eu/projects/)).

## Lo que no cubren los puestos de trabajo públicos

Estas suites se centran en la comunicación, los documentos y los archivos. Las aplicaciones de gestión son otra cuestión:

- **openDesk no incluye ninguna herramienta de tablas, de bases de datos ni no-code.** Las hojas de cálculo de Collabora Online son documentos, no bases de datos con tablas vinculadas y permisos por registro. Según las [preguntas frecuentes de openDesk](https://www.opendesk.eu/en/faq), los procedimientos especializados (Fachverfahren) todavía no están conectados.
- **Grist en La Suite numérique** resuelve bien las tablas compartidas, pero no ofrece un App Builder propio, y sus automatizaciones requieren la versión completa.
- **Muchas administraciones siguen gestionando sus procesos en Excel o Access.** El estado federado alemán de Schleswig-Holstein, por ejemplo, está sustituyendo más de 100 aplicaciones de Microsoft Access por una plataforma low-code ([Gobierno de Schleswig-Holstein, 7 de julio de 2026](https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2026/III/260707_abloesung_microsoft_access)).

Casos típicos para una herramienta adicional: la gestión del patrimonio municipal, la asignación de plazas en escuelas infantiles, la tramitación de tarjetas de aparcamiento para residentes, los inventarios de TI, las aprobaciones en varios pasos o cualquier organización que no tenga acceso a la oferta pública.

## SeaTable: la alternativa para las aplicaciones de gestión

SeaTable es una base de datos de IA no-code. Con ella, los equipos de cada área construyen sus propias aplicaciones: datos en tablas vinculadas, apps de entrada de datos para cada rol, automatizaciones y scripts en Python, en la nube o en su propio servidor. Los puestos de trabajo públicos siguen utilizándose para lo que mejor hacen.

- **App Builder en todos los planes:** apps de entrada de datos, dashboards y portales con permisos por página.
- **Automatizaciones en el plan gratuito:** notificaciones, aprobaciones, documentos PDF, scripts en Python.
- **IA operada por la propia SeaTable:** en SeaTable Cloud, el chat de IA y las acciones de IA usan un modelo de lenguaje que SeaTable opera en centros de datos de Exoscale en Alemania. Los datos no se envían a ningún proveedor de IA externo.
- **Sin requisitos de acceso:** SeaTable está disponible para cualquier administración y empresa, gratis para hasta 25 usuarios en la nube.
- **Su propia infraestructura:** SeaTable Server funciona en su centro de datos o con el proveedor de alojamiento que elija, con todas las funciones Enterprise.

Las plantillas listas para usar muestran cómo se ve en la práctica: [patrimonio municipal]({{< relref "templates/public-sector/municipal-property-management" >}}), [gestión de escuelas infantiles]({{< relref "templates/public-sector/childcare-center-management" >}}), [tarjetas de aparcamiento para residentes]({{< relref "templates/public-sector/resident-parking-permit" >}}) y [ciudad inteligente]({{< relref "templates/public-sector/smart-city" >}}).

## Ejemplos del sector público

El [Conseil départemental de la Manche]({{< relref "posts/20241021-customer-story-fr-la-manche" >}}), en Francia, sustituyó sus hojas de Excel por SeaTable. Su departamento de TI probó primero SeaTable en un entorno de pruebas y después lo desplegó en su propio servidor de producción para el inventario de TI, la gestión de proyectos y los informes, con permisos muy detallados.

El [Hcéres]({{< relref "posts/20241021-customer-story-hceres" >}}), la autoridad francesa de evaluación de la enseñanza superior y la investigación, empezó con un proyecto piloto en un departamento. Hoy, varios departamentos de evaluación usan SeaTable para constituir comités de expertos y preparar las evaluaciones. Entre los usuarios de SeaTable se encuentran también las Fuerzas Armadas alemanas (Bundeswehr), la Universidad Humboldt de Berlín y la Sociedad Max Planck.

## ¿Qué herramienta para cada necesidad?

- **Correo electrónico, chat, videollamadas y documentos para funcionarios del Estado francés:** La Suite numérique.
- **Tablas compartidas para funcionarios del Estado francés:** Grist en La Suite numérique.
- **Un puesto de trabajo completo de código abierto para administraciones públicas alemanas:** openDesk.
- **Una suite de trabajo autoalojada basada en módulos de La Suite, como en los Países Bajos:** MijnBureau.
- **Aplicaciones de negocio con roles, automatizaciones e IA, o una organización sin acceso a la oferta pública:** SeaTable.

Encontrará más información en nuestra página [SeaTable para la administración digital]({{< relref "pages/landing-pages/industry-solutions/public-service" >}}) y en nuestra [comparativa de Grist y SeaTable]({{< relref "pages/landing-pages/compare/grist-seatable" >}}).

## Preguntas frecuentes

{{< faq "¿Usa España openDesk?" >}}
En la Hoja de Ruta para acelerar la Soberanía Digital en España, presentada el 24 de febrero de 2026, el Gobierno propone "potenciar el uso de Código Abierto, OpenDesk y Software Libre en las Administraciones Públicas" ([Gobierno de España, 24 de febrero de 2026](https://planderecuperacion.gob.es/noticias/gobierno-presenta-hoja-ruta-acelerar-soberania-digital-espana-prtr)). A 10 de diciembre de 2026 no se conoce ninguna implantación concreta de openDesk en las administraciones públicas españolas.
{{< /faq >}}

{{< faq "¿Qué diferencia hay entre La Suite numérique y openDesk?" >}}
Ambos son puestos de trabajo de código abierto para el sector público. La Suite numérique la opera el Estado francés (DINUM) para los funcionarios franceses e incluye Grist para tablas. openDesk lo ofrece ZenDiS, propiedad del Gobierno federal alemán, para el sector público alemán y combina productos como Nextcloud, OX App Suite, Element, Jitsi y Collabora Online. Ambos equipos desarrollan algunos componentes en común, como Docs.
{{< /faq >}}

{{< faq "¿Qué países europeos tienen un puesto de trabajo público de código abierto?" >}}
Francia (La Suite numérique), Alemania (openDesk) y los Países Bajos (MijnBureau) tienen cada uno su propia suite de trabajo de código abierto. A través del Digital Commons EDIC, estos países y otros miembros trabajan para que las suites sean compatibles. España anunció en febrero de 2026 que quiere impulsar el código abierto y openDesk en sus administraciones públicas ([Gobierno de España, 24 de febrero de 2026](https://planderecuperacion.gob.es/noticias/gobierno-presenta-hoja-ruta-acelerar-soberania-digital-espana-prtr)).
{{< /faq >}}

{{< faq "¿Incluye openDesk una base de datos?" >}}
No. openDesk cubre correo electrónico, calendario, chat, vídeo, archivos, documentos ofimáticos, proyectos y gestión del conocimiento. Según la lista oficial de componentes, no incluye ninguna herramienta de tablas, de bases de datos ni no-code. Para los datos estructurados y las aplicaciones de gestión, las administraciones recurren a plataformas adicionales.
{{< /faq >}}

{{< faq "¿Pueden las empresas usar La Suite numérique u openDesk?" >}}
La Suite numérique no está destinada al uso interno de empresas privadas. openDesk está pensado para el sector público; su Community Edition gratuita la puede descargar y operar cualquiera. SeaTable no tiene requisitos de acceso y está disponible tanto para administraciones como para empresas.
{{< /faq >}}

{{< faq "¿Sustituye SeaTable a los puestos de trabajo públicos?" >}}
No, los complementa. SeaTable es adecuado para aplicaciones de gestión internas con roles, automatizaciones y portales. Para el correo electrónico, el chat, las videollamadas y los documentos, los puestos de trabajo públicos siguen siendo la opción adecuada.
{{< /faq >}}

## Fuentes

Revisadas el 10 de diciembre de 2026.

- Gobierno de España: [Hoja de Ruta para acelerar la Soberanía Digital en España](https://planderecuperacion.gob.es/noticias/gobierno-presenta-hoja-ruta-acelerar-soberania-digital-espana-prtr), 24 de febrero de 2026
- La Suite numérique: [Inicio y preguntas frecuentes](https://lasuite.numerique.gouv.fr/), [Grist](https://lasuite.numerique.gouv.fr/produits/grist)
- openDesk: [Producto](https://www.opendesk.eu/en/product), [Preguntas frecuentes](https://www.opendesk.eu/en/faq), [Modelos de operación](https://www.opendesk.eu/en/operating-models), [Arquitectura](https://docs.opendesk.eu/operations/architecture/), [Cooperación con La Suite](https://www.opendesk.eu/en/blog/collaborative-software-solutions-public-sector)
- Deutsche Rentenversicherung: [ZenDiS y openDesk](https://www.deutsche-rentenversicherung.de/Bund/DE/Presse/Pressemitteilungen/pressemitteilungen_aktuell/2026/2026-07-21-ckki-zendis-opendesk.html), 21 de julio de 2026
- Bundestag alemán: [hib 350/2026](https://www.bundestag.de/presse/hib/kurzmeldungen-1170242), 27 de abril de 2026
- MijnBureau: [Documentación](https://minbzk.github.io/mijn-bureau-infra/)
- Digital Commons EDIC: [Miembros](https://digital-commons-edic.eu/members/), [Proyectos](https://digital-commons-edic.eu/projects/)
- Comisión Europea: [Lanzamiento del Digital Commons EDIC](https://digital-strategy.ec.europa.eu/en/news/digital-commons-edic-launches-advance-europes-technological-sovereignty)
- Observatorio de Código Abierto de la Comisión Europea (OSOR): [Grist se incorpora a La Suite numérique](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/grist-joins-suite-numerique-public-administration), 26 de enero de 2026
- Estado federado de Schleswig-Holstein: [Sustitución de Microsoft Access](https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2026/III/260707_abloesung_microsoft_access), 7 de julio de 2026
- Grist: [Automatizaciones](https://support.getgrist.com/automations/)
