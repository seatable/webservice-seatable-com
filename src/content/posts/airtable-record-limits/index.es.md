---
title: 'Límites de registros de Airtable en 2026: qué hacer cuando la base está llena y a qué herramienta cambiar'
description: 'Airtable limita los registros por base: 1.000 en Free, 50.000 en Team y 125.000 en Business. Qué ocurre al alcanzar el límite, qué opciones tiene y qué alternativa no tiene ningún límite de filas.'
date: 2026-12-08
lastmod: 2026-12-08
author: 'cdb'
url: '/es/limites-registros-airtable'
color: '#c7bfff'
categories:
    - 'best-practice'
tags:
    - 'Herramientas y plugins'
    - 'Cuando Excel ya no es suficiente'
seo:
    title: 'Límites de registros de Airtable 2026: opciones y alternativas'
    description: 'Límites de registros de Airtable por plan, qué ocurre cuando la base está llena, cinco salidas y cómo SeaTable Big Data elimina el límite de filas. Con fuentes.'
register:
   show: true
---

**Actualizado: 8 de diciembre de 2026.** Revisamos todos los límites y precios en las páginas oficiales de los proveedores el 8 de diciembre de 2026. Las fuentes figuran al final del artículo.

> **Sobre este artículo:** Somos el fabricante de SeaTable. Explicamos los límites de Airtable y todas sus opciones, también las que no implican cambiar a SeaTable.

Airtable limita el número de registros por base, y el límite cuenta todas las tablas de la base en conjunto. Una vez alcanzado, ya no puede añadir registros ni archivos adjuntos. Sus datos existentes se conservan, pero la base deja de crecer. Este artículo muestra los límites de cada plan, qué puede hacer al respecto y qué herramientas admiten más datos.

## En resumen

- **Los límites de Airtable:** 1.000 registros por base en Free, 50.000 en Team y 125.000 en Business. Por encima, solo queda Enterprise Scale con HyperDB, con precio a consultar.
- **Si los alcanza una y otra vez, cambie a SeaTable.** Funciona como Airtable, cuesta 14 € en lugar de 45 $ por usuario para más capacidad y elimina el límite de filas: con el almacenamiento Big Data del plan Enterprise, una base admite millones de filas. Sus bases de Airtable se importan con unos pocos clics.
- **Otras opciones:** Baserow, NocoDB y Teable elevan el límite a un millón de filas por workspace o space. Archivar registros antiguos o dividir la base le da tiempo en Airtable.

## Los límites de Airtable por plan

| | Free | Team | Business | Enterprise Scale |
|---|---|---|---|---|
| Registros por base | 1.000 | 50.000 | 125.000 | no publicado |
| Archivos adjuntos por base | 1 GB | 20 GB | 100 GB | no publicado |
| Llamadas a la API al mes | 1.000 por workspace | 100.000 por workspace | ilimitadas | no publicado |
| Ejecuciones de automatizaciones al mes | 100 | 25.000 | 100.000 | no publicado |
| Precio por usuario y mes (pago anual) | 0 $ | 20 $ | 45 $ | a consultar |

El límite de registros se aplica por base, no por tabla. Una base con cinco tablas de 10.000 registros cada una ya ha alcanzado el límite del plan Team.

**HyperDB para conjuntos de datos muy grandes:** En el plan Enterprise Scale, Airtable ofrece HyperDB, una capa de almacenamiento fuera de la base para hasta 100 millones de registros por tabla. Los datos de sistemas como Snowflake o Databricks se sincronizan en ella y después pueden incorporarse a las bases. HyperDB tiene límites claros: los cambios realizados en una base no se sincronizan de vuelta, las tablas de HyperDB solo admiten unos pocos tipos de campo (texto, número, fecha, selección única), Enterprise Scale incluye cinco tablas de HyperDB por organización y HyperDB no está disponible con almacenamiento de datos en Europa.

## ¿Qué ocurre al alcanzar el límite?

Ya no puede añadir registros ni subir archivos adjuntos a la base. Airtable no borra ningún dato. Las automatizaciones e integraciones que crean registros nuevos fallarán, algo que a menudo solo se nota cuando una importación o un formulario deja de funcionar.

## Cinco salidas antes de cambiar

1. **Archivar registros antiguos.** Exporte como CSV los registros con los que ya no trabaja o muévalos a una base de archivo independiente. Así la base activa se mantiene pequeña, pero los datos archivados dejan de estar vinculados con el resto.
2. **Dividir la base.** Reparta los datos por año, región o equipo en varias bases y conéctelas con Airtable Sync. Funciona, pero los informes sobre todos los datos se vuelven más complicados.
3. **Pasar a Business.** 125.000 en lugar de 50.000 registros por base, por 45 $ en lugar de 20 $ por usuario y mes.
4. **Enterprise Scale con HyperDB.** Para conjuntos de datos muy grandes sincronizados desde data warehouses, con precio a consultar.
5. **Cambiar a una herramienta con límites más altos o sin límite.** Consulte la comparativa a continuación.

## Alternativas a Airtable y sus límites de registros

La mayoría de las alternativas suben el límite. SeaTable lo elimina: con el almacenamiento Big Data, una base puede contener un número ilimitado de filas en el plan Enterprise normal.

| Herramienta | Límite más alto en la nube | Plan y precio por usuario y mes (anual) | A qué se aplica el límite | Autoalojamiento |
|---|---|---|---|---|
| **SeaTable** | **ilimitado** con Big Data; 100.000 filas por base en vistas normales | Enterprise, 14 € | por base; sin límite por equipo | sí |
| Baserow | 1.000.000 de filas | Enterprise, a consultar | por workspace | sí, sin límite de filas |
| NocoDB | 1.000.000 de registros | Scale, 45 $ | por workspace | sí, ilimitado |
| Teable | 1.000.000 de filas | Business, 20 $ | por space | sí |
| SmartSuite | 400.000 registros | Enterprise, a consultar | por tabla (solution) | no |
| Grist | 150.000 registros | Business, 24 $ | por documento | sí |
| Airtable | 125.000 registros; HyperDB hasta 100 millones | Business, 45 $; HyperDB solo en Enterprise Scale | por base | no |

En los planes gratuitos, los límites son: SeaTable 10.000 filas y 25 usuarios, Grist 5.000 registros por documento, Baserow 3.000 filas, NocoDB y Teable 1.000 cada uno, Airtable 1.000 registros por base. SmartSuite no tiene plan gratuito.

## Sin límite de filas con SeaTable Big Data

En SeaTable, una base admite hasta 100.000 filas en su almacenamiento normal en el plan Enterprise, y hasta 200.000 en SeaTable Dedicated. No hay límite en el número de bases ni en el total de filas de su equipo. Para aún más datos, active el [almacenamiento Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}) en una base. A partir de ese momento, la base puede contener millones de filas.

**Cómo funciona:**
- Las filas se crean como siempre en las vistas normales y después se mueven al almacenamiento Big Data, ya sea manualmente o de forma automática con una automatización que archiva filas según una programación.
- En una vista Big Data puede filtrar, ordenar, agrupar y analizar todas las filas, incluidas las archivadas.
- Si necesita volver a trabajar con filas archivadas, muévalas de nuevo al almacenamiento normal.

**Usos habituales:** historiales de pedidos y transacciones, registros (logs) y datos de sensores, archivos de proyectos o tickets cerrados y cualquier dato que deba seguir siendo consultable sin editarlo a diario.

**Limitaciones que conviene conocer.** El almacenamiento Big Data está pensado para guardar y analizar grandes volúmenes de datos, no para editarlos en equipo en tiempo real ([todas las limitaciones]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})):
- Los cambios en filas Big Data no se sincronizan en tiempo real; los demás usuarios los ven al recargar la página.
- Las vistas Big Data no se pueden compartir.
- Las filas nuevas solo se pueden crear en vistas normales.
- Los vínculos en filas Big Data no se pueden modificar.

**Qué más ayuda con grandes conjuntos de datos en SeaTable:** scripts de Python y JavaScript para cambios masivos e importaciones, 50.000 llamadas a la API por usuario y mes en Enterprise y la posibilidad de operar SeaTable en servidores propios.

**Cambiar desde Airtable:** Al crear una base, elija «Importar desde Airtable» e introduzca el ID de la base y un token de acceso personal. Se transfieren las tablas, las filas, incluidos los archivos adjuntos, y las vistas. Encontrará los detalles en la [guía de migración]({{< relref "help/startseite/import-von-daten/migration-von-airtable-bases-zu-seatable" >}}).

## Cuándo es mejor otra herramienta

- **Necesita más de 100.000 filas en una sola tabla que muchas personas editan a la vez:** Baserow Enterprise, NocoDB Scale o Teable Business permiten hasta un millón de filas con colaboración completa.
- **Sus datos ya están en PostgreSQL o MySQL:** NocoDB coloca una interfaz de hoja de cálculo directamente sobre su base de datos.
- **Sus grandes conjuntos de datos proceden de un data warehouse y ya utiliza Airtable Enterprise Scale:** HyperDB puede ser la opción más sencilla.

Encontrará una comparativa más amplia de precios, alojamiento y funciones en nuestro artículo [Las 8 mejores alternativas a Airtable]({{< relref "posts/airtable-alternativen" >}}).

{{< faq "¿Cuál es el límite de registros de Airtable?" >}}
1.000 registros por base en el plan Free, 50.000 en Team y 125.000 en Business (a 8 de diciembre de 2026). Airtable no publica ninguna cifra para Enterprise Scale. HyperDB, disponible solo en Enterprise Scale, almacena hasta 100 millones de registros por tabla fuera de la base.
{{< /faq >}}

{{< faq "¿El límite se aplica por tabla o por base?" >}}
Por base. Todos los registros de todas las tablas de una base cuentan para el límite.
{{< /faq >}}

{{< faq "¿Qué ocurre cuando alcanzo el límite?" >}}
No puede añadir registros ni archivos adjuntos nuevos. Sus datos existentes no se borran. Los formularios, automatizaciones e integraciones que crean registros dejan de funcionar hasta que libere espacio o cambie a un plan superior.
{{< /faq >}}

{{< faq "¿Qué alternativa a Airtable no tiene límite de registros?" >}}
SeaTable. Con el almacenamiento Big Data del plan Enterprise, una base puede contener un número ilimitado de filas. Hasta 100.000 filas por base se editan en vistas normales con colaboración en tiempo real; más allá, las filas se almacenan, buscan y analizan en vistas Big Data. En autoalojamiento, Baserow y NocoDB tampoco tienen límite de filas.
{{< /faq >}}

{{< faq "¿Cómo traslado una base de Airtable llena a SeaTable?" >}}
Utilice «Importar desde Airtable» al crear una base en SeaTable. Necesita el ID de su base de Airtable y un token de acceso personal. Se transfieren todas las tablas, las filas, incluidos los archivos adjuntos, las vistas y la mayoría de los tipos de columna. Las fórmulas, automatizaciones e interfaces deben configurarse de nuevo.
{{< /faq >}}

## Fuentes

Consultadas el 8 de diciembre de 2026.

- **Airtable:** [Planes de Airtable](https://support.airtable.com/docs/airtable-plans), [Precios](https://airtable.com/pricing), [HyperDB](https://www.airtable.com/platform/hyperdb), [HyperDB en Airtable](https://support.airtable.com/articles/3743959677-hyperdb-in-airtable)
- **Baserow:** [Precios](https://baserow.io/pricing)
- **NocoDB:** [Precios](https://nocodb.com/pricing)
- **Teable:** [Precios](https://teable.ai/pricing)
- **SmartSuite:** [Precios](https://www.smartsuite.com/pricing)
- **Grist:** [Precios](https://www.getgrist.com/pricing/)
- **SeaTable:** [Precios]({{< relref "pages/prices" >}}), [Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}), [Limitaciones de Big Data]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})

## Historial de cambios

- **8 de diciembre de 2026:** Primera versión.
