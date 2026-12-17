---
title: 'Migración de bases de datos de Baserow a SeaTable'
date: 2026-12-17
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/es/ayuda/migrar-bases-baserow-seatable'
aliases:
    - '/es/ayuda/migration-von-baserow-bases-zu-seatable'
seo:
    title: 'Migrar bases de datos de Baserow a SeaTable con un script'
    description: 'Descubra cómo transferir una base de datos de Baserow a SeaTable, con enlaces y fórmulas, mediante un script de migración y otro de verificación.'
---

¿Quiere trasladar sus bases de datos de Baserow a SeaTable? Con el script de migración presentado en este artículo, puede transferir una base de datos de Baserow a SeaTable, **enlaces incluidos**, directamente desde el editor de scripts de SeaTable. Tener conocimientos básicos de Python es útil, pero no imprescindible.

Para ver en qué se diferencian SeaTable y Baserow en el día a día, lea nuestra página [SeaTable como alternativa a Baserow]({{< relref "pages/landing-pages/alternatives/baserow-alternative" >}}) y nuestra [comparativa de Baserow, NocoDB y SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## Cómo migrar una base de datos de Baserow a SeaTable mediante un script

El script de migración lee su base de datos de Baserow a través de la API de Baserow y vuelve a crear sus tablas, columnas, filas, enlaces, lookups, rollups y fórmulas en una base de SeaTable. A continuación, un segundo script compara Baserow y SeaTable para que pueda comprobar que no se ha perdido nada por el camino.

Solo se requieren unas pocas **entradas manuales** para poner los scripts en funcionamiento. En este artículo explicamos cómo hacerlo. Las vistas, los formularios y las automatizaciones, en cambio, no se transfieren: tendrá que volver a crearlos usted mismo después de la migración.

{{< warning  type="warning" headline="Nota importante"  text="Ambos scripts solo leen su base de datos de Baserow y nunca la modifican. El script de migración es funcional, pero aún está en fase beta: solo se ha probado con una base de prueba, que probablemente no cubre todos los casos. Los scripts se proporcionan tal cual, sin ninguna garantía, y los utiliza bajo su propia responsabilidad. Compruebe siempre sus datos después de la migración. Si tiene algún problema, por favor deje un mensaje en el [Foro SeaTable](https://forum.seatable.com/)." />}}

### 1\. Crear base

Cree una [nueva base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}) en SeaTable. El nombre de la base de SeaTable no tiene que coincidir con el nombre de la base de datos de Baserow que desea importar. Puede elegir el nombre libremente.

### 2\. Insertar script

En la nueva base, abra la barra lateral [Script]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) haciendo clic en el icono de script {{< seatable-icon icon="dtable-icon-script" >}} de la cabecera de la base, arriba a la derecha. A continuación, seleccione **Añadir script**. El script de migración está escrito en el lenguaje de programación Python. Por lo tanto, seleccione **Python**.

Ahora haga clic en **Copiar script** y pegue el script en la ventana izquierda del editor de scripts:

{{< code-file file="baserow_to_seatable.py" >}}

No es necesario que lea todo el código: solo tiene que modificar la sección **CONFIGURATION**, al principio del script. Los **comentarios en el código** explican cada ajuste. Los comentarios son todas las líneas que comienzan con el símbolo de almohadilla ('#'). Estas líneas no se tienen en cuenta durante la ejecución del script, es decir, puede modificar, eliminar o agregar comentarios sin afectar la funcionalidad del script.

A diferencia de los comentarios, las **indentaciones en el código** son muy importantes durante la ejecución del script. Por favor, no las modifique.

No necesita introducir ningún API-Token de SeaTable: cuando el script se ejecuta en el editor de scripts, utiliza automáticamente la base en la que está guardado.

### 3\. Introducir el token y el ID de la base de datos de Baserow

Rellene los siguientes ajustes al principio de la sección CONFIGURATION. Los valores deben ir entre comillas simples.

- `BASEROW_TOKEN`: un **token de base de datos** (*database token*) de su cuenta de Baserow. En Baserow, haga clic en el nombre de su espacio de trabajo, arriba a la izquierda, seleccione **Settings** y luego **Database tokens** para crear uno. Basta con el permiso de **lectura**. Copie el token de inmediato, ya que Baserow no lo vuelve a mostrar más adelante.
- `BASEROW_DATABASE_ID`: el **ID de la base de datos de Baserow** que desea migrar. Abra una tabla de la base de datos en Baserow: el ID es el número que aparece después de `/database/` en la URL, por ejemplo `123456` en `https://baserow.io/database/123456/table/...`.
- `BASEROW_URL`: mantenga `https://api.baserow.io` si utiliza Baserow Cloud. Si utiliza otro servidor de Baserow, introduzca su URL.

Debería verse así, aunque sus valores serán diferentes:

```
BASEROW_URL = 'https://api.baserow.io'
BASEROW_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
BASEROW_DATABASE_ID = '123456'
```

### 4\. Ajustar las opciones (opcional)

Los demás ajustes de la sección CONFIGURATION son opcionales. Sus valores predeterminados son adecuados para la mayoría de las bases.

| **Ajuste** | **Valor predeterminado** | **Efecto** |
| ---------- | ------------------------ | ---------- |
| `SIMULATION` | `True` | `True`: el script solo lee Baserow y registra lo que haría, sin modificar nada en SeaTable. `False`: el script realiza la migración. |
| `ONLY_TABLES` | `None` | Nombres de las tablas que se van a migrar, por ejemplo `['Customers', 'Orders']`. `None` migra todas las tablas. Los enlaces a tablas que no se migran se omiten. |
| `TABLE_PREFIX` | `''` | Prefijo que se añade a los nombres de las tablas creadas en SeaTable, por ejemplo `'Baserow - '`. |
| `ID_COLUMN` | `'Baserow ID'` | Nombre de una columna que conserva el ID de cada fila de Baserow, para que pueda rastrear cada fila hasta Baserow. `None` no crea esta columna. |
| `IMPORT_FILES` | `True` | `True`: los archivos de las columnas de archivos se descargan de Baserow y se suben a SeaTable. `False`: las columnas de archivos se crean, pero quedan vacías. |
| `PERCENT_AS_FRACTION` | `True` | Baserow guarda 50 para 50 %, mientras que SeaTable espera 0,5. `True` convierte los valores. |
| `PREFER_LINK_FORMULA` | `True` | `True`: los lookups y rollups se crean como [columnas Fórmula para enlaces]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}). `False`: se crean como [columnas de fórmula]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}). |

Excluir los archivos (`IMPORT_FILES = False`) puede reducir significativamente el tiempo de ejecución del script. Esto resulta especialmente útil para una prueba de migración.

### 5\. Ejecutar el script en modo simulación

Ejecute siempre el script primero con `SIMULATION = True`. En este modo, el script lee toda la base de datos de Baserow, pero no modifica nada en SeaTable.

Ejecute el script ahora haciendo clic en **Ejecutar script**. Durante la ejecución, verá los pasos realizados en el lado derecho del editor: las tablas, columnas, filas y enlaces que se crearían. Al final, un **informe** enumera todo lo que requiere su atención, por ejemplo fórmulas que deben comprobarse o columnas que no se pueden importar.

{{< warning  headline="Aviso importante"  text="No cierre la ventana mientras se ejecuta el script, ya que el proceso se interrumpirá. Sabrá que el script ha terminado cuando aparezca un resultado en el panel derecho." />}}

### 6\. Comprobar la simulación

Ahora compruebe en el registro que

- aparecen todas las tablas y columnas,
- los tipos de columna son correctos y
- los enlaces entre las tablas son correctos.

Dado que los tipos de columna de Baserow y SeaTable no siempre coinciden exactamente, algunos tipos de columna en la base de SeaTable diferirán de los de la base de datos de Baserow. La siguiente tabla muestra cómo se transfieren los tipos de columna de Baserow a SeaTable.

| **Tipo de columna en Baserow** | **Importación como tipo de columna en SeaTable** |
| ----------------------------- | ------------------------------------------------ |
| AI prompt | Texto largo (valores estáticos) |
| Autonumber | Número (valores estáticos) |
| Boolean | Casilla de verificación |
| Button | – |
| Count | Fórmula para enlaces (recuento) |
| Created by | Texto (nombres) |
| Created on | Fecha (valores estáticos) |
| Date | Fecha (con hora, si procede) |
| Duration | Duración |
| Email | Correo electrónico |
| File | Archivo |
| Formula | Fórmula (traducida) |
| Last modified | Fecha (valores estáticos) |
| Last modified by | Texto (nombres) |
| Link to table | Enlace a otros registros |
| Long text | Texto largo |
| Lookup | Fórmula para enlaces (lookup) |
| Multiple collaborators | Texto (nombres) |
| Multiple select | Selección múltiple (con opciones y colores) |
| Number | Número (mismos decimales; formato de moneda, unidad o porcentaje) |
| Password | – |
| Phone number | Texto |
| Rating | Valoración (mismo máximo) |
| Rollup | Fórmula para enlaces (rollup) |
| Single line text | Texto |
| Single select | Selección única (con opciones y colores) |
| URL | URL |
| UUID | Texto |

Algunas columnas tienen un papel especial:

- Las **fórmulas** se traducen automáticamente a fórmulas de SeaTable. Sin embargo, algunas funciones de Baserow no tienen un equivalente exacto en SeaTable. Por eso, cada fórmula aparece en el informe para que pueda comprobarla.
- Los **lookups, rollups y recuentos** (Count) se crean como columnas Fórmula para enlaces. Si SeaTable rechaza una de estas columnas, el script crea en su lugar una columna de fórmula y lo indica en el informe.
- Si una columna calculada no se puede volver a crear en absoluto, por ejemplo debido a una función de rollup no compatible, sus **valores se importan como valores estáticos** (números o texto). Estas columnas también aparecen en el informe.
- Los **campos que se rellenan automáticamente** (Autonumber, UUID, Created on, Last modified…) se importan como valores estáticos: SeaTable no los actualiza.
- Los **enlaces** siempre tienen dos lados en SeaTable. Si un campo de Baserow enlaza con otra tabla sin un campo relacionado en ella, SeaTable necesita igualmente una segunda columna de enlace: el script la añade y lo indica en el informe.
- Los **nombres de columna** que contienen un punto o llaves se simplifican, ya que no podrían utilizarse en las fórmulas de SeaTable. El script también lo indica en el informe.

Si algo no es correcto, ajuste los ajustes del paso 4 y ejecute de nuevo la simulación. Puede ejecutar la simulación tantas veces como desee.

### 7\. Migrar la base

Si la verificación en el paso 6 es satisfactoria, puede migrar la base.

Cambie en el script `SIMULATION = True` por `SIMULATION = False`:

```
SIMULATION = False
```

Ejecute nuevamente el script haciendo clic en **Ejecutar script**. Nuevamente podrá observar la ejecución del script en el lado derecho y ver en segundo plano cómo se crean las tablas y columnas. El script

1. crea las tablas y las columnas simples y, a continuación, inserta las filas,
2. crea las columnas de enlace y enlaza las filas,
3. crea las columnas calculadas: fórmulas, lookups y rollups.

{{< warning  headline="Aviso importante"  text="No cierre la ventana mientras se ejecuta el script, ya que el proceso se interrumpirá." />}}

Al final, lea atentamente el informe: enumera las columnas y fórmulas que debe comprobar. Así es el registro de una migración (abreviado):

```
== Reading Baserow
Customers: 5 fields, 4 rows
Products: 7 fields, 5 rows
Orders: 10 fields, 5 rows
Order items: 6 fields, 9 rows
== Creating tables
Customers
Products
Orders
Order items
== Inserting rows
Customers: 4 rows
Products: 5 rows
Orders: 5 rows
Order items: 9 rows
== Links
Customers.Orders <-> Orders.Customer: 4 linked rows
Products.Order items <-> Order items.Product: 5 linked rows
Orders.Order items <-> Order items.Order: 5 linked rows
== Computed columns
Orders.Customer email: link-formula (lookup)
Orders.Items: link-formula (count_links)
Orders.Delivery days: formula → if(and(not(isempty("Ordered at")), not(isempty("Due date"))), rounddown(dateDif({Ordered at}, {Due date}, "S") / 86400))
Order items.SKU: link-formula (lookup)
Order items.Line total: formula → {Quantity} * rollup("Product", "Unit price", "sum")
Orders.Order total: link-formula (rollup)
== Report
- Orders.Delivery days: formula to be checked → if(and(not(isempty("Ordered at")), not(isempty("Due date"))), rounddown(dateDif({Ordered at}, {Due date}, "S") / 86400))
- Order items.Line total: formula to be checked → {Quantity} * rollup("Product", "Unit price", "sum")
```

Las líneas que empiezan con un signo de exclamación (`!`) señalan columnas que requieren su atención. Todas ellas se repiten en el informe final.

Si el script se detiene porque ya existen en la base tablas con los mismos nombres, elimine esas tablas o defina un `TABLE_PREFIX`. Si no está satisfecho con el resultado final, [elimine las tablas]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}) creadas por el script y comience de nuevo desde el paso 4.

### 8\. Comprobar el resultado

Para asegurarse de que todos los datos se han transferido correctamente, un segundo script compara la base de datos de Baserow con la base de SeaTable. Al igual que el script de migración, solo lee datos: no modifica nada, ni en Baserow ni en SeaTable.

Para cada tabla importada, el script de verificación compara

- el número de filas (filas que faltan y filas sobrantes),
- cada columna simple, valor por valor (números, fechas, selecciones, casillas de verificación, textos, archivos…),
- los enlaces: las filas enlazadas exactas, en ambos lados de cada relación,
- las columnas calculadas (fórmulas, lookups, rollups, recuentos): el valor calculado por SeaTable frente al valor calculado por Baserow. Esta es la comprobación que detecta fórmulas mal traducidas, desfases de zona horaria y conversiones de porcentaje incorrectas.

Añada un segundo script de Python a la base y pegue en él el siguiente script:

{{< code-file file="verify_baserow_migration.py" >}}

Rellene `BASEROW_URL`, `BASEROW_TOKEN` y `BASEROW_DATABASE_ID` como en el paso 3. Si ha modificado `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` o `PERCENT_AS_FRACTION` en el script de migración, utilice aquí **los mismos valores**. A continuación, haga clic en **Ejecutar script**.

Para cada tabla, el registro muestra `ok` para cada columna sin diferencias y `!!` para cada columna con diferencias, con algunos ejemplos. Un resumen al final enumera todos los problemas encontrados. Los formatos de visualización (moneda, porcentaje, formato de fecha) no se comprueban.

Así es el registro de una verificación sin errores (abreviado):

```
== Reading Baserow
4 table(s), 23 row(s)
== Customers
rows: Baserow 4, SeaTable 4, matched 4
== Products
rows: Baserow 5, SeaTable 5, matched 5
== Orders
rows: Baserow 5, SeaTable 5, matched 5
== Order items
rows: Baserow 9, SeaTable 9, matched 9
== Customers: columns
ok  Name (text -> text)
ok  Email (email -> email)
ok  Phone (phone_number -> text)
ok  Joined on (date -> date)
ok  Orders (link_row -> link)
== Products: columns
ok  Product (text -> text)
ok  SKU (text -> text)
ok  Category (single_select -> single-select)
ok  Unit price (number -> number)
ok  VAT (number -> number)
ok  Picture (file -> file)
ok  Order items (link_row -> link)
== Orders: columns
ok  Order number (text -> text)
ok  Ordered at (date -> date)
ok  Due date (date -> date)
ok  Status (single_select -> single-select)
ok  Customer (link_row -> link)
ok  Order items (link_row -> link)
ok  Customer email (lookup -> link-formula)
ok  Items (count -> link-formula)
ok  Order total (rollup -> link-formula)
ok  Delivery days (formula -> formula)
== Order items: columns
ok  Item (text -> text)
ok  Quantity (number -> number)
ok  Order (link_row -> link)
ok  Product (link_row -> link)
ok  SKU (lookup -> link-formula)
ok  Line total (formula -> formula)
== Summary
4 table(s), 28 column(s) checked
No difference found.
Not checked: display formats (currency, percent, date format), views, column order.
```

### 9\. Finalizar la migración

El script de migración ha transferido los datos, pero su base aún no está lista para usarse. **Reserve tiempo suficiente para este paso**: si su base es grande, volver a crear todas las vistas, formularios y automatizaciones supone un trabajo considerable.

Por un lado, compruebe las fórmulas y columnas que aparecen en el informe del script de migración, así como las diferencias encontradas por el script de verificación.

Por otro lado, debe volver a crear manualmente los siguientes elementos, ya que no se transfieren desde la base de datos de Baserow:

- las vistas, con sus filtros, ordenaciones y columnas ocultas,
- los formularios,
- las automatizaciones, webhooks, aplicaciones y paneles,
- los colaboradores y los permisos,
- los comentarios y el historial de los registros,
- los valores predeterminados y las reglas de validación,
- el orden de las columnas.

Las filas reciben una nueva fecha de creación en SeaTable. Si sus tablas de Baserow contienen campos Created on o Last modified, sus valores se importan como columnas de fecha normales.

Por último, **elimine el token de Baserow de ambos scripts**: los colaboradores de la base pueden leer los scripts guardados en ella. Si ya no necesita la columna `Baserow ID`, puede eliminarla.

## Sección de Preguntas Frecuentes (FAQ)

{{< faq "¿El script modifica datos en mi base de datos de Baserow?" >}}No. Ambos scripts solo leen su base de datos de Baserow. Los datos en la base de datos de Baserow no se modifican.
{{< /faq >}}

{{< faq "¿Qué debo hacer si recibo mensajes de error?" >}}Recibir un mensaje de error en la primera ejecución no es inusual. Hay muchas razones posibles, por ejemplo, un token incorrecto, un ID de base de datos incorrecto, una comilla que falta o una indentación incorrecta. Un solo error puede hacer que la ejecución del script se detenga.  
Si recibe un mensaje de error, no hay problema. No se perderán datos en Baserow. Siga estos pasos para encontrar la causa del error:

- El mensaje de error generalmente le indica dónde se encuentra el error. Siga la indicación, corrija los parámetros ingresados y ejecute el script nuevamente.
- Si la migración se interrumpió, elimine las tablas ya creadas por el script (o defina otro `TABLE_PREFIX`) antes de volver a ejecutarlo.
- Si el mensaje de error no es claro, revise todas las entradas para asegurarse de que sean correctas e intente de nuevo.
- Si ninguno de los consejos ayuda, solicite ayuda en el [Foro de SeaTable](https://forum.seatable.com/).

> **Aviso importante**: Por favor, elimine el token de Baserow y el ID de la base de datos antes de publicar capturas de pantalla o scripts en el foro.

{{< /faq >}}

{{< faq "¿Se pueden migrar bases de datos de Baserow de cualquier tamaño?" >}}En principio, sí. Sin embargo, el procedimiento presentado en este artículo con el editor de Python integrado tiene una limitación máxima de tiempo de ejecución de 15 minutos, es decir, los scripts que se ejecutan durante más de 15 minutos se interrumpirán. Este límite puede ser relevante para bases con muchos registros o muchos archivos. En ese caso, puede reducir el tiempo de ejecución excluyendo los archivos (`IMPORT_FILES = False`). De lo contrario, ejecute el script desde un entorno de Python externo, por ejemplo un IDE instalado en su ordenador, donde el tiempo de ejecución no está limitado. En ese caso, instale las bibliotecas `seatable-api` y `requests` e introduzca en `SEATABLE_API_TOKEN` un [API-Token]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) de la base de SeaTable con permisos de lectura y escritura. Si no utiliza SeaTable Cloud, introduzca también la URL de su servidor en `SEATABLE_SERVER_URL`.
{{< /faq >}}

{{< faq "¿Se pueden importar tablas en una base existente?" >}}Sí. El script no requiere que una base esté vacía, pero se detiene si ya existe una tabla con el mismo nombre que una tabla de Baserow. En ese caso, utilice el ajuste `TABLE_PREFIX`. Aun así, una base nueva y vacía sigue siendo la opción más segura.
{{< /faq >}}

{{< faq "¿Puedo migrar una base desde un servidor de Baserow autoalojado?" >}}Sí. Introduzca la URL de su servidor de Baserow en `BASEROW_URL`. Este servidor debe ser accesible desde su servidor de SeaTable, ya que es allí donde se ejecuta el script. Si no lo es, ejecute el script localmente en un ordenador que tenga acceso a ambos servidores. Los scripts se han probado con Baserow 3.0.
{{< /faq >}}
