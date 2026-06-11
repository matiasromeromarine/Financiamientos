# Clasificación de perfiles 
Este proyecto tiene como objetivo analizar una base de datos de gobierno (https://sniiv.sedatu.gob.mx/Reporte/Datos_abiertos?) que incluye datos de financiamientos de viviendas en el año 2026. El propósito de la clasificación es poder agilizar el proceso de segmenttación de perfiles que buscan un financiamiento. las variables que se usaron provenientes de esta base de datos fueron: 

- Sexo
- Edad
- Ingresos
- Valor de vivienda
- Acciones
- Monto
- Entidad

Para empezar, la base de datos se limpió eliminando valores vacías. También se escaló la columna de "monto". Ambas cosas se hicieron con ayuda de IA generativa. Después se usó la liberia de sklearn para entrenar el modelo y usar los datos de prueba. 

En un inicio también se quería agregar un modelo de regresión múltiple que incluyera los clusters como variable independiente pero el modelo no presentaba una precisión relevante
