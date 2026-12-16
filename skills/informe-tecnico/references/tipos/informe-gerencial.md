# Informe gerencial

Elegir `document.kind: "informe-gerencial"` para presentar un informe técnico ya existente a quien decide, comprimido a un máximo de 3 páginas. Partir de `assets/ejemplo-informe-gerencial.json`. No lleva figura: las comparaciones se leen en tablas.

**Contenido:** Qué es; Cómo es el PDF; Decidir antes de redactar; Completar cada sección; Código y título; Qué no inventar; Redacción; Comprobar y entregar.

## Qué es

Es el informe técnico sin su detalle: sin índices, sin explicación larga y sin metodología. Conserva lo que sirve para decidir: qué se hizo, qué está hecho y qué no, qué riesgos y pendientes hay, y qué sigue. Quien necesite auditar una cifra la encuentra en el informe técnico, que el gerencial cita. Un informe gerencial no sustituye al técnico ni lo reemplaza: se emite después de él y sobre sus mismas cifras.

Sirve también para los cortes de avance de un proyecto. En ese caso se parte del informe técnico del corte, y las fechas y los responsables de los próximos pasos se escriben solo si constan.

## Cómo es el PDF

Compacto, sin portada ni índices, con el mismo encabezado, tablas y composición de los demás tipos. El historial de `changes` permanece en el JSON y en el manifiesto, y no se imprime (el tipo admite `show_changes` si se pide). El tope es de **3 páginas**: si el texto no cabe, el motor falla y dice cuánto se pasó. Aquí el número de páginas sí es una meta, y se cumple acortando el texto. No se reduce la letra ni se quitan las tablas.

## Decidir antes de redactar

- **El informe técnico de origen.** Todas las cifras salen de él. Si no existe, se escribe primero ese informe.
- **La conclusión.** Se escribe primero y resume el resto. Algunos lectores solo verán esa sección.
- **Qué se pide.** Una decisión o una autorización concreta, con quien la toma. Si no se pide nada, se dice que el informe es de conocimiento.
- **Qué se deja en el técnico.** Metodología, comprobaciones por objeto, anexos y referencias no entran.

## Completar cada sección

En este orden, con la conclusión primero (Minto):

1. **Resumen.** La conclusión en uno o dos párrafos y la decisión que se solicita. Remite al informe técnico por su código.
2. **Qué se hizo.** Los hechos que sostienen la conclusión, con una tabla de las cifras que más pesan (antes y después, meta y real).
3. **Estado actual.** Una tabla de componentes con estado «Hecho», «Parcial» o «No hecho» y un detalle de una línea. Separa lo terminado de lo que falta.
4. **Riesgos y pendientes.** Una tabla de riesgos con su mitigación y otra de pendientes con quien los resuelve. Se omite la que no aplique.
5. **Próximos pasos.** Una lista numerada de tres a cinco pasos, con el primero siendo la decisión que se pide. Con responsable y fecha cuando constan, sin ellos cuando no.

Las secciones llevan identificadores estables y las tablas se citan con `{{ref:id}}`, como en el resto de la skill.

## Código y título

El título es el del informe técnico de origen, sin la palabra «resumen» ni «ejecutivo». El subtítulo dice «Versión para la decisión de» y el destinatario. El código es el del informe técnico más una `G` al final (`ATL-INF-03G`, `DEMO-DOC-001G`): quien emite sabe que es la variante para quien decide, y quien recibe lo lee como el mismo informe. La versión y la fecha son las del informe gerencial; el técnico conserva las suyas. Ver [codigos.md](../codigos.md).

## Qué no inventar

Ni cifras, ni fechas, ni responsables, ni decisiones. Cada número se copia del informe técnico de origen y, si cambia allí, se actualiza aquí. Un riesgo sin mitigación o un pendiente sin responsable se escribe con las palabras de [pendientes-y-estado.md](../pendientes-y-estado.md). El estado y las firmas siguen las reglas de [pendientes-y-estado.md](../pendientes-y-estado.md), como en los demás tipos.

## Redacción

Voz impersonal y formal, destinatario por cargo. Conclusión primero, una cifra por idea y con su comparación. Frases cortas, sin el contraste «no es X sino Y» ni enumeraciones de tres por costumbre. Lo pendiente se dice sin disimulo. Estos criterios están incorporados; `minto-pyramid` y `unicorntext` se leen además si el usuario las invoca.

## Comprobar y entregar

```sh
python3 <skill>/scripts/build_report.py <informe>.json --output <informe>.pdf
python3 <skill>/scripts/check_report.py <informe>.pdf
pdftoppm -r 80 -png <informe>.pdf pagina
```

Abrir todas las páginas: ninguna tabla partida sin razón, ningún título solo al pie y la conclusión legible sin desplazarse. Si el motor informa que pasa de 3 páginas, acortar y recompilar. Entregar el PDF con su manifiesto y el JSON con el logo.
