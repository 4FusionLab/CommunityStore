<h1 align="center">Paramood — Gestionnaire de paramètres pour Autodesk Fusion</h1>
<p align="center">
  <strong>Gardien des mesures. Chaque cote a sa raison d’être.</strong><br>
  Modifiez les paramètres, les formules et les variantes de vos modèles Autodesk Fusion tout en gardant votre conception à l’écran.
</p>

<p align="center"><img src="assets/paramood-icon.png" alt="Paramood — Un sage avec des curseurs de paramètres" width="160"></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <strong>Français</strong> ·
  <a href="README.zh.md">简体中文</a> ·
  <a href="https://github.com/4FusionLab/Paramood/releases">Télécharger</a> ·
  <a href="https://github.com/4FusionLab/Paramood/issues">Signaler un problème ou donner un avis</a>
</p>

<p align="center">
  <a href="https://github.com/4FusionLab/Paramood/actions/workflows/ci.yml"><img src="https://github.com/4FusionLab/Paramood/actions/workflows/ci.yml/badge.svg" alt="État de l’intégration continue"></a>
</p>

## Gérez les paramètres Fusion sans quitter votre modèle

Paramood est un complément pour **Autodesk Fusion**, anciennement Fusion 360. Il réunit un éditeur de paramètres, une calculatrice et une liste de paramètres dans **une seule palette Fusion**. Créez et modifiez des paramètres utilisateur, consultez les cotes du modèle et travaillez sur les formules tout en gardant votre conception à l’écran. Définissez plusieurs cotes à la fois, vérifiez l’aperçu et appliquez les modifications directement depuis la palette.

**Paramood associe la précision de la CAO paramétrique à la rapidité d’un environnement de développement.** La palette lit et modifie les paramètres natifs stockés dans Fusion.

**Avant toute modification.** Les modifications des paramètres configurés dans Paramood mettent automatiquement à jour la variante active. Les paramètres hors de la configuration restent globaux. Sélectionnez **Sans variante** pour conserver les variantes enregistrées. Les valeurs appliquées sont conservées même si une opération Fusion en aval échoue. Vérifiez la géométrie et la timeline avant d’enregistrer ou de partager une configuration.

> [!WARNING]
> **Mise à niveau depuis la version 1.x.** Paramood 2.0 utilise un stockage distinct, `variants.v2`. Les enregistrements `variants.v1` restent dans le modèle. Leur lecture et leur migration par la version 2.0 sont indisponibles. Recréez les anciennes variantes dans le nouveau tableau pour les utiliser dans la version 2.0.

## Une palette pour la liste de paramètres et la saisie

La vue **Combinée** est active par défaut. Elle garde la liste des paramètres visible et fixe le champ de saisie en bas de la palette. Les résultats, les calculs récents et les aperçus des affectations s’affichent dans un panneau refermable au-dessus du champ. **Calculatrice** et **Liste des paramètres** sont également disponibles en vues séparées. Le texte en cours de saisie est conservé lorsque vous changez de vue.

L’en-tête affiche la conception actuelle, son unité de longueur et la variante active. La synchronisation avec Fusion est automatique.

## La palette dans Fusion

La palette combinée réunit l’arborescence des paramètres et le champ de saisie des expressions. IntelliSense suggère les paramètres du modèle pendant la saisie. La calculatrice évalue les expressions à partir de leurs valeurs actuelles.

<p align="center"><img src="assets/screenshots/2.5.0/palette-intellisense.jpg" alt="Palette Paramood avec une suggestion de paramètre et un résultat de calcul" width="360"></p>

À partir de 640 px, les vues **Calculatrice** et **Liste des paramètres** affichent la saisie et les résultats à gauche, avec l’arborescence à défilement indépendant à droite. Les deux colonnes commencent à la même hauteur.

![Palette large de Paramood avec la calculatrice et l’arborescence des paramètres côte à côte](assets/screenshots/2.5.0/palette-wide.jpg)

Saisissez plusieurs affectations pour comparer les valeurs actuelles et proposées avant de les appliquer. Dans cet aperçu, les modifications de la variante Compact sont encore en attente d’application.

<p align="center"><img src="assets/screenshots/2.5.0/palette-preview.jpg" alt="Aperçu de deux modifications de paramètres avant application dans Paramood" width="360"></p>

Passez d’une variante enregistrée à une autre depuis l’en-tête ou ouvrez le tableau pour comparer et modifier les expressions des paramètres configurés et l’état des fonctions prises en charge. Dans la variante **Compact**, le plateau mesure 120 mm de large. Faites défiler le tableau horizontalement pour accéder aux autres colonnes.

<p align="center">
  <img src="assets/screenshots/2.5.0/palette-variants.jpg" alt="Sélecteur de variantes de Paramood" width="360">
  <img src="assets/screenshots/2.5.0/palette-variant-table.jpg" alt="Tableau des variantes de Paramood avec les cotes de Compact" width="360">
</p>

Voici la configuration Compact du modèle d’exemple Cedar & Sage. [Comparez les inscriptions des variantes sur le modèle](docs/DEMO_V2.fr.md#variant-labels).

![Inscription murale Compact de Cedar & Sage et cellules caption.variant dans Fusion](assets/screenshots/2.5.0/palette-variant-table-caption.jpg)

La palette s’ouvre initialement sur une largeur de 425 px et conserve ses dimensions à la réouverture. Ouvrez les **Préférences** à l’aide de la roue dentée pour régler le fond, la teinte, la langue, le thème et la barre d’état. Les nouvelles installations utilisent **Transparence élevée** par défaut.

<p align="center"><img src="assets/screenshots/2.5.0/palette-settings.jpg" alt="Préférences de Paramood pour le fond de la palette et la barre d’état" width="425"></p>

Les captures d’interface montrent la palette Paramood installée dans Fusion sous macOS.

## Fonctionnalités

Téléchargez la [dernière version de Paramood](https://github.com/4FusionLab/Paramood/releases/latest) depuis GitHub Releases.

| Fonction | Description |
| --- | --- |
| **Saisie rapide** | Un seul champ pour les calculs et les affectations de paramètres. Les expressions sans `=` sont évaluées. Les affectations ouvrent un aperçu et exigent une action explicite sur **Appliquer les paramètres**. |
| **Paramètres par lot** | Créez et modifiez plusieurs paramètres à partir de définitions séparées par des points-virgules, tout en conservant les références dans les formules. La palette ouvre les groupes des paramètres nouvellement créés. |
| **IntelliSense** | CodeMirror propose les paramètres, les chemins virtuels, les 26 fonctions Fusion et les quatre constantes. L’aide à la saisie couvre les appels imbriqués et met en évidence l’argument actif. Les diagnostics signalent les erreurs confirmées. [Référence des expressions](docs/EXPRESSION_REFERENCE.fr.md). |
| **Liste des paramètres** | Parcourez les paramètres du modèle par assemblage, composant imbriqué et opération d’origine, dans l’ordre de la timeline. Recherchez les noms, les chemins, les expressions et les commentaires dans les deux arborescences. Le focus de l’éditeur et la position de défilement précédente sont conservés. |
| **Modification sur place** | Cliquez sur une valeur pour la modifier avec IntelliSense. Appuyez sur **Entrée** pour valider et appliquer ou sur **Échap** pour annuler. |
| **Noms et dépendances** | Cliquez sur le nom d’un paramètre modifiable pour le renommer. Le renommage d’un groupe se fait au sein de son parent. Faites glisser les paramètres ou les groupes pour les déplacer. Une valeur telle que `20 (d_min)` affiche son expression. Les cotes d’esquisse pilotées s’affichent entre parenthèses et sont en lecture seule. |
| **Définitions imbriquées** | Utilisez **+** sur un paramètre utilisateur nommé ou un groupe virtuel pour créer des paramètres enfants. Par exemple, `width=4 mm` sous `box` crée `box_width`. |
| **Préférences de la palette** | Cinq préréglages de fond, teinte, couleurs claires ou sombres, cinq langues, densité des lignes, vue par défaut et modes de la barre d’état. |
| **Recherche des références** | La loupe permet de rechercher les usages directs et indirects, de parcourir les paramètres dépendants et de sélectionner les éléments correspondants dans la timeline. Les noms soulignés en pointillés signalent les paramètres utilisateur dont l’absence de dépendances a été vérifiée. |
| **Création en cours de modification** | Dans une valeur modifiable, saisissez un nouveau nom, `name=25` ou une équation prise en charge telle que `-name/5=50` pour créer un paramètre et le lier. |
| **Suppression des paramètres** | Supprimez des paramètres un par un depuis la liste lorsque Fusion l’autorise. Un échec ou une suppression non prise en charge renvoie une erreur. |
| **Synchronisation du modèle** | La palette s’actualise lorsque le document change et indique les liaisons connues avec une esquisse, une fonction ou un autre paramètre. |
| **Expressions natives** | L’aperçu et l’application prennent en charge les unités physiques et composées, l’évaluation conditionnelle à la demande, les alias d’unités natifs et `random()`. Les exemples de valeurs aléatoires sont signalés par `≈`. |
| **Calculatrice** | Évaluez les expressions à partir de la conception courante, consultez les résultats mis en forme, réutilisez les calculs récents et copiez les résultats ou les expressions. |
| **Variantes enregistrées** | Le tableau des expressions de paramètres et de l’état des fonctions prises en charge est enregistré dans la conception. Changez de variante depuis l’en-tête. |
| **Paramètres de texte** | Saisissez du texte entre guillemets, utilisez des références, concaténez des chaînes et utilisez les expressions conditionnelles prises en charge. La liste affiche le texte calculé et l’éditeur conserve la formule. |
| **Unités du modèle** | Sélectionnez `mm`, `cm`, `m`, `in` ou `ft` à côté du nom de la conception. Les dimensions physiques restent identiques. |

### Exemple rapide

Saisissez l’expression suivante dans Paramood.

```text
box.inner.size = 25mm; box.width = box.inner.size * 2
```

Paramood affiche les définitions pour vérification. Après leur application, les **noms des paramètres dans Fusion** sont `box_inner_size` et `box_width`. La notation à points fournit une vue virtuelle de ces noms dans Paramood. Fusion stocke et évalue ses expressions de paramètres habituelles.

La saisie semi-automatique utilise également cette hiérarchie virtuelle.

| Paramètre Fusion | Éditeur Paramood |
| --- | --- |
| `box_size` | `box.size` |
| `box_wall_thickness` | `box.wall.thickness` |
| `box_width` | `box.width` |

La saisie de `b` place `box` en tête des suggestions. La saisie de `box.` limite les suggestions à ses membres. Les noms d’origine avec des traits de soulignement restent utilisables.

Autres exemples de saisie.

```text
2 + 3                 # calculer sans modifier le modèle
width = 15mm          # vérifier l’aperçu, puis créer ou modifier
width += 2mm          # modifier une expression existante
height = width / 2    # conserver la dépendance au paramètre
```

Chaque ligne est un exemple indépendant. Saisissez uniquement l’expression ou la définition, sans le commentaire.

### Créer un paramètre pendant la modification d’une valeur

Cliquez sur une valeur modifiable dans l’arborescence. L’éditeur sur place propose les mêmes suggestions de paramètres et les mêmes noms virtuels à points que l’éditeur principal.

| Saisie | Résultat |
| --- | --- |
| `height` | Si `height` existe, crée une référence vers ce paramètre. Sinon, crée `height` avec la valeur actuelle du paramètre modifié et le lie. |
| `height=25` | Crée `height` avec la valeur 25 et le lie. Un nombre sans unité explicite adopte l’unité du paramètre modifié. |
| `-height/5=50` | Crée `height=-250` et définit l’expression modifiée sur `-height/5`. Le résultat est 50 dans l’unité du paramètre modifié. |

La création et la liaison sont validées ensemble. La résolution d’équations prend en charge un seul nouveau nom multiplié ou divisé par des nombres ou des paramètres existants sans unité. Les autres formes sont rejetées. Si une commande Fusion ou une modification d’esquisse bloque la transaction, terminez-la avant de créer et de lier le paramètre. Les noms existants sont protégés contre l’écrasement par une nouvelle définition.

## Enregistrer et changer de variante

1. Ouvrez le menu des variantes et sélectionnez **Créer une variante** ou le bouton **Modifier les variantes** dans l’en-tête du menu.
2. Sélectionnez **Configurer** pour choisir les paramètres et les fonctions de la timeline communs à toutes les variantes du modèle.
3. Chaque ligne représente une variante et chaque colonne un paramètre ou une fonction. Cliquez sur une valeur pour modifier l’expression de cette variante. Une case cochée indique une fonction **Activée**. Une case décochée indique une fonction **Supprimée**. Faites glisser les poignées pour réorganiser les paramètres et les variantes. Les gestes à la souris et la conservation de l’ordre après enregistrement et rechargement ont été vérifiés dans Fusion sous macOS.
4. Cliquez sur **Enregistrer** pour sauvegarder le tableau complet et appliquer les modifications à la variante active. Les autres variantes sont enregistrées. **Annuler** permet d’abandonner le brouillon sans modifier le modèle.

Une petite icône de tableau dans la liste commune signale les paramètres pilotés par des variantes. Les paramètres hors de la configuration restent globaux et leur ajout se fait manuellement. Choisissez **Sans variante** pour garder la géométrie actuelle et modifier les paramètres sans toucher aux variantes enregistrées. Le sélecteur conserve son fonctionnement habituel.

Le format 2 est stocké séparément dans le modèle. Les anciennes variantes 1.x sont conservées. Recréez-les dans le nouveau tableau pour les utiliser dans la version 2.0.
L’exemple Cedar & Sage d’origine reste au format 1.x. Utilisez [l’exemple 2.0](docs/DEMO_V2.fr.md) ou recréez ses variantes.
Consultez [Variantes 2.0](docs/VARIANTS_V2.fr.md) pour les étapes, les vérifications et les limites.

## Créer des paramètres de texte

Saisissez une valeur entre guillemets sans sélectionner de type.

```text
caption = 'Body'
```

Les guillemets doubles sont également acceptés, comme dans `caption="Body"`. Paramood les convertit en guillemets simples conformément à la syntaxe Fusion. Les références et les formules restent modifiables.

```text
label = caption + ' / ' + 'Compact'
```

Vous pouvez saisir la condition `label=if(width<20 mm; 'Short'; 'Long')` si `width` est un paramètre de longueur existant. Les points-virgules et les signes égal entre guillemets font partie du texte. Les types des paramètres numériques et textuels existants restent fixes. Consultez le [guide utilisateur](docs/USER_GUIDE.fr.md) pour les caractères d’échappement, les unités, les variantes et les limites.

## Installer le complément Fusion 360

1. Téléchargez et extrayez le dernier **ZIP Paramood** depuis les [versions publiées](https://github.com/4FusionLab/Paramood/releases).
2. Dans Autodesk Fusion, ouvrez **Utilitaires → Scripts et compléments → Compléments**.
3. Cliquez sur **+**, sélectionnez le dossier extrait `Paramood`, puis sélectionnez **Paramood** et cliquez sur **Exécuter**.
4. Activez **Exécuter au démarrage**. Paramood s’ouvre sous forme de palette ancrable. Utilisez la commande **Paramood** dans la barre d’outils pour la rouvrir.

Le complément inclut l’interface compilée. **L’installation ne nécessite pas Node.js.**

## Compatibilité et limites

- **Plateformes.** Le manifeste déclare Windows et macOS. Les vérifications automatisées s’exécutent sur ces deux systèmes et sur Linux. Les essais interactifs dans Fusion ont été effectués sous macOS. La validation native sous Windows reste à effectuer.
- **Périmètre.** Le complément agit sur la conception Fusion active. Fusion doit autoriser la modification des paramètres utilisateur et des paramètres modifiables du modèle. Les paramètres des composants liés en externe sont exclus.
- **Validation.** Les aperçus d’affectation sont contrôlés de nouveau avec le document actuel avant application. Fusion vérifie et évalue les formules numériques d’origine. Les aperçus obsolètes sont rejetés. Les valeurs d’aperçu qui dépendent du hasard sont signalées comme des exemples. L’application conserve la formule d’origine. Fusion peut signaler des erreurs dans les opérations en aval après une modification de paramètre valide. Paramood conserve les valeurs et variantes appliquées même si la timeline signale des erreurs ou avertissements. Vérifiez la géométrie après avoir changé de variante.
- **Suppression.** Les suppressions individuelles suivent les restrictions de Fusion. Le balai à côté de la recherche dans l’arborescence affiche un aperçu des paramètres utilisateur inutilisés. Décochez les paramètres à conserver. Leurs dépendances sont également conservées. Les favoris, la géométrie et les variantes enregistrées sont protégés. La suppression des éléments sélectionnés exige une confirmation et un instantané à jour du modèle. L’opération entière peut être annulée en une seule fois dans Fusion. Le nettoyage est bloqué si les dépendances ne peuvent pas être vérifiées intégralement.
- **Limites connues.** L’évaluation native prend en charge les fonctions Fusion documentées, les unités physiques et composées ainsi que les formules aléatoires. La notation virtuelle à points est propre à Paramood. Fusion conserve ses paramètres d’origine.

## Questions fréquentes

### Puis-je modifier les paramètres utilisateur et les paramètres du modèle dans Autodesk Fusion ?

Oui. Paramood liste les paramètres utilisateur et les paramètres du modèle. Vous pouvez modifier leurs valeurs lorsque Fusion l’autorise. Les cotes d’esquisse pilotées s’affichent entre parenthèses et sont en lecture seule dans la palette.

### Puis-je utiliser des formules et référencer d’autres paramètres ?

Oui. Saisissez une expression telle que `height=width/2` pour conserver une dépendance à `width`. L’éditeur suggère des paramètres et l’aperçu vérifie les affectations avant de les appliquer.

### Le complément fonctionne-t-il sous Windows et macOS ?

Le paquet déclare les deux plateformes et les vérifications automatisées s’exécutent sur chacune. Les essais interactifs dans Fusion ont été effectués sous macOS. La validation native sous Windows reste à effectuer.

## Guides et notes de version

- [Guide utilisateur](docs/USER_GUIDE.fr.md) pour la saisie, les unités, les variantes, les paramètres de texte et les limites.
- [Référence des expressions Fusion](docs/EXPRESSION_REFERENCE.fr.md)
- [Tableau des variantes](docs/VARIANTS_V2.fr.md)
- [Présentation de Cedar & Sage 2.0](docs/DEMO_V2.fr.md) avec un modèle de mangeoire et des exemples de variantes.
- [Versions publiées](https://github.com/4FusionLab/Paramood/releases) pour les téléchargements et les notes de version.

## Compiler à partir des sources

Le développement utilise **Node.js 22.12+** et Python. L’intégration continue utilise **Python 3.14**.

```sh
cd frontend
npm ci
npm run lint
npm run format:check
npm test
npm run build
cd ..
python -m pip install pytest ruff==0.17.3
python -m ruff check Paramood scripts tests
python -m ruff format --check Paramood scripts tests
npm test
python -m pytest -q
python scripts/build_release.py
```

Le script de construction crée `dist/Paramood-<version>.zip` et le fichier `.sha256` correspondant. GitVersion calcule les numéros de version à partir des tags et des messages au format Conventional Commits. Une mise à jour de `main` peut déclencher une publication si les vérifications réussissent et que les changements touchent le produit livré. Une mise à jour de la documentation peut relancer une publication précédente restée en attente. La documentation seule ne déclenche pas de nouvelle version.

**Technologies** · API Python de Fusion · Preact · TypeScript · CodeMirror 6 · Vite · Vitest · Pytest.

## Un projet 4FusionLab

**[Perfora](https://github.com/4FusionLab/Perfora)** · **[Selectra](https://github.com/4FusionLab/Selectra)** · **[Ejix](https://github.com/4FusionLab/Ejix)** · **[RuEn](https://github.com/4FusionLab/RuEn)** · **[Planara](https://github.com/4FusionLab/Planara)**

Paramood est un projet indépendant de [4FusionLab](https://github.com/4FusionLab), sans affiliation avec Autodesk.

## Licence

Paramood est disponible sous la [PolyForm Noncommercial License 1.0.0](LICENSE). Tout usage commercial hors des usages autorisés nécessite un accord distinct avec 4FusionLab. Les composants tiers restent soumis à leurs propres licences.

[Résultats de validation et limites par plateforme](docs/ACCEPTANCE.md).
