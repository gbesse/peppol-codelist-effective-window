# peppol-codelist-effective-window

## Français

Distinguer publication et début d’application d’un jeu de règles.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m peppol_codelist_effective_window examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Distinguer publication et début d’application d’un jeu de règles

### Limites

Analyse locale sur entrées fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Distinguish publication from a ruleset effective date.

Synthetic data; no network access or secret required.

```sh
python -m peppol_codelist_effective_window examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Distinguish publication from a ruleset effective date

### Limits

Local analysis on bounded supplied inputs.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Distinguir publicación de entrada en vigor de un conjunto de reglas.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m peppol_codelist_effective_window examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Distinguir publicación de entrada en vigor de un conjunto de reglas

### Límites

Análisis local con entradas proporcionadas y acotadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://docs.peppol.eu/poacc/billing/3.0/2026-Q4/release-notes/
