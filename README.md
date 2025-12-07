TP 7 – Mixins en Python
---

### Exercice 1 – Document Horodatable et Validable

#### Objectif
Découvrir l’utilisation des **classes Mixins** pour enrichir des classes principales avec des comportements réutilisables, sans recourir à l’héritage hiérarchique traditionnel.

#### Description
La classe `Document` hérite des mixins **Horodatable** et **Validable**, permettant d’ajouter des fonctionnalités transversales telles que l’horodatage des actions et la validation automatique du titre.  
Cette approche assure une organisation claire et modulaire du code, favorisant la réutilisation des comportements.

#### Fonctionnalités
- Horodatage automatique des actions via `horodatage()`.  
- Validation des attributs essentiels via `valider()`.  
- Méthode `sauvegarder()` combinant horodatage, validation et confirmation de sauvegarde.  

![Voir screenshot](./screenshots/resEx1.png)

---

### Exercice 2 – Contrat Serializable, Historisable et Journalisable

#### Objectif
Approfondir l’usage des **mixins** pour structurer des comportements transversaux tels que la sérialisation JSON, l’historique des modifications et la journalisation.

#### Description
La classe `Contrat` combine les mixins **Serializable**, **Historisable** et **Journalisable** afin de permettre :  
- la transformation JSON des objets,  
- l’enregistrement de l’état à chaque modification,  
- la journalisation des actions effectuées.

#### Fonctionnalités
- Méthode `to_json()` et `from_json()` pour sérialiser et désérialiser les objets.  
- Historique complet des modifications via `enregistrer_etat()`.  
- Journalisation des actions avec `journaliser()`.  
- Méthode `modifier()` qui met à jour la description du contrat tout en conservant l’historique et en journalisant l’opération.  

![Voir screenshot](./screenshots/resEx2.png)

---

### Exercice 3 – Tâches Professionnelles avec Mixins

#### Objectif
Illustrer l’intérêt de la composition de comportements via **mixins**, en gérant validation, historique et journalisation dans un système de gestion de tâches.

#### Description
La classe `Tâche` est composée de trois mixins :  
- **ValidationMixin** : vérifie que le titre est toujours renseigné et non vide,  
- **HistoriqueMixin** : enregistre chaque version antérieure de la description à chaque modification,  
- **JournalisationMixin** : affiche une trace des actions effectuées.  

La méthode `mettre_a_jour(description)` permet de modifier la description tout en maintenant l’historique et la journalisation.  
La méthode `afficher_historique()` permet de consulter les anciennes versions de la tâche.

#### Fonctionnalités
- Validation automatique du titre obligatoire.  
- Historique complet des modifications de la description.  
- Journalisation des actions de création et de mise à jour.  
- Séparation claire des responsabilités et modularité via les mixins.  

![Voir screenshot](./screenshots/resEx3.png)

---
