---
title: "Comment l'Agilité a été volée aux devs"
subtitle: Une approche historique, au-delà des idées reçues et des buzzwords
keywords: agile, craft, dev
author: Julien LENORMAND - Kaizen Solutions
lang: fr
navigationMode: linear
---

# { .blank data-background-image="SlideSponsorV2.png" }

# Deux mondes qui se confrontent { data-background-image="bernd-dittrich-yaZVRR6X2_8-unsplash.jpg" }

Agile ne signifie pas la même chose selon à qui on en parle.

<div class="notes">
"Agile", un mot galvaudé, synonyme de "bullshit" ?
En tant que dev, on pourrait être tenté de laisser ça aux coaches, PO, PM, managers de projet, business analysts et autres animaux exotiques. Ce qui nous concerne, c'est seulement le code, les bugs, Git et les tests ?
Je voudrais vous montrer que non.

En retraçant l'histoire de notre discipline depuis 50 ans (génie logiciel, XP, ...), en présentant en détail le manifeste Agile (ses valeurs, principes et auteurs), en examinant les dérives que cela a engendré (Faux Agile, course à la certification, ...), et les réponses qui y ont été apportées (Craft et autres), je remettrai les devs au centre du débat.
Je vous partegrai aussi mon ressenti personnel de l'importance qu'ont l'Agile et le Craft dans notre profession, et de comment je vois leur évolution.
</div>

## Qui est coach dans la salle ?

![Levez votre bras droit.](md-duran-4KGkdzB5N78-unsplash.jpg){ style="height: 450px;" }

## Qui est dèv dans la salle ?

![Levez votre bras gauche.](md-duran-4KGkdzB5N78-unsplash.jpg){ style="height: 450px; transform: scaleX(-1);" }

## Qui suis-je ?

Julien LENORMAND

Dev (Python, DevOps)

Speaker

Employé et sponsorisé par Kaizen Solutions

## Plan

> * Historique
> * Agile
> * Artisanat Logiciel
> * Valeurs humaines

# Agile

![](petr-ruzicka-Pg7_TlRk55s-unsplash.jpg){ style="height: 450px;" }

# D'où ça vient tout ce bazar ?? { data-background-image="julien-tromeur-gzo9NbuFxkk-unsplash.jpg" }

## Les années 50 et 60 { data-background-image="diane-picchiottino-1_mpz-9ssjQ-unsplash.jpg" }

<div class="notes">
on skip
</div>

## 1968 : le triangle d'or/de fer de la gestion de projet

![](ProjM_costtriangle_856_FR.jpg){ style="height: 550px;" }

## 1968 : naissance du Génie Logiciel (SE'68)

> Par rapport à d’autres domaines, la spécificité du génie logiciel tient
> beaucoup au caractère immatériel des objets produits, qui résultent d’une
> construction intellectuelle. Deux conséquences en découlent : d’une part, le
> caractère malléable du produit, qui retentit sur ses modalités de production
> et d’évolution, et d’autre part, l’importance déterminante des facteurs
> humains.

- [interstices.info - La naissance du génie logiciel](https://interstices.info/la-naissance-du-genie-logiciel/)

<div class="notes">
le modèle Waterfall de Winston W Royce a été mal compris, il y a des cycles dedans<br/>
traduction<br/>
---
</div>

## 1975 : les jours-hommes

. . .

::: { .left }

![Qui est-ce ?](fred_brooks_kimdir.png){ style="height: 450px;" }

:::

<div class="notes">
Fred Brooks<br/>
The Mythical Man-Month<br/>
---
</div>

. . .

::: { .right }

![](brooks-frederick-102676577.jpg){ style="height: 450px;" }

:::

<div class="notes">
OS 360, 1M lignes<br/>
développeur englués<br/>
plan to throw one away<br/>
out of the tar pit (2006)<br/>
début de la crise du logiciel<br/>
femme enceinte en 9 mois<br/>
---
</div>

## 1986 : la "découverte" de la complexité

<div class="notes">
marasme<br/>
l'industrie continue de chercher des solutions pour réussir les projets<br/>
The Standish Group commence à compiler des statistiques affolantes dans son "chaos report"<br/>
- 16% réussis<br/>
- 53% mitigés<br/>
- 31% annulés<br/>
manque de structuration et de formation : crise du logiciel<br/>
hacks (films), accidents mortels (Therac-25 en 85) ou cyber (film Wargames en 83)<br/>
---
</div>

. . .

::: { .left }

![Qui est-ce ?](060910_UNC_Fred-Brooks.large.jpg){ style="height: 450px;" }

:::

<div class="notes">
Fred Brooks<br/>
No Silver Bullet<br/>
---
</div>

. . .

::: { .right }

![](01663532.png){ style="height: 450px;" }

:::

<div class="notes">
silver bullets : "solutions miracles", 10x<br/>
- programmation structurée puis orientée-objet, language haut niveau (Ada, ...)<br/>
- modélisation (UML)<br/>
- discipline individuelle<br/>
- méthodes formelles<br/>
- méthodologies (CMM)<br/>
- professionnalisme<br/>
différence essentielle/accidentelle<br/>
les outils gèrent l'accidentelle<br/>
s'adapter pour l'essentielle, itératif<br/>
loi d'Amdahl sur la réduction de l'accidentel versus essentiel<br/>
le logiciel est une industrie un peu à part :<br/>
- sa nature malléable est à double tranchant, on se permet de changer les requirements d'un projet<br/>
- et on ne sait pas comment le développer, on ne partage pas assez nos expériences et techniques<br/>
gains de productivité software ridicules face à la loi de Moore<br/>
- entre +100% et +59%/an selon l'optimisme de la loi de Moore (x2 en 1,5 an)<br/>
- plutôt +6%/an pour le software (x10 en 40 ans possible)<br/>
prix Turing en 99<br/>
---
</div>

## 1990~99 : les méthodes "légères"

. . .

![](Kent_Beck_1.jpg){ style="height: 200px;" }

<div class="notes">
Kent Beck<br/>
effervescence des méthodes pour replacer Waterfall<br/>
</div>

. . .

::: { .left }

![1999 : eXtreme Programming](Extreme_Programming.svg.png){ style="height: 350px;" }

:::

<div class="notes">
consolidations des bonnes pratiques, hautement incrémental<br/>
keynote d'Alpes Craft 2023<br/>
</div>

. . .

::: { .right }

![1995 : SCRUM (v1.5?)](Body-Image-2.png){ style="height: 350px;" }

:::

<div class="notes">
d'autres méthodes : RAD, Crystal, Lean, ...<br/>
pull versus Push, queueing theory, ...<br/>
</div>

## Méthode Scrum

> * [Scrum Guide 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-French.pdf) (15 pages)
> * Scrum Team = PO + SM + "équipe de réalisation" (pluridisciplinaire, suffisante, autogérée)
>   * stakeholders
> * intelligence collective, empirisme et Lean
> * 3 piliers : transparence, inspection, adaptation
> * 5 valeurs : engagement, focus, ouverture, respect et courage
> * 4 évènements des "sprints" : planning, daily, review, retro
> * 3 artefacts : sprint backlog, product backlog, incrément de valeur
> * certifications

## Méthode Scrum (en image)

![](agile scrum.jpg){ style="height: 600px;" }

## Méthode eXtreme Programming

> * "the only constant is change"
> * gestion du risque
> * petite équipe (<12), inclut les non-tech
> * testabilité
> * quelques [règles](http://www.extremeprogramming.org/rules.html) :
>   * planning, managing, designing, coding, testing
> * valeurs : simplicité, communication, feedback, respect, courage

<div class="notes">
eXtreme est + centré sur le travail de dèv<br/>
</div>

## Méthode eXtreme Programming (en image)

![](Extreme_Programming.svg.png){ style="height: 600px;" }

# 2001 : la naissance de l'Agile { data-background-image="roger-chapman-jAOaFkCwwg0-unsplash.jpg" }

## Le Manifeste Agile

![](Manifeste Agile.png){ style="height: 600px;" }

<div class="notes">
4 valeurs<br/>
insister sur l'empirisme "nous avons trouvé" et le partage<br/>
</div>

## Les 12 principes

<div class="notes">
qui parlent du boulot de dèv<br/>
je les ai reformulés<br/>
</div>

::: { .left }

> - livrer souvent
> - savoir répondre au changement
> - travailler ensemble
> - garder la motivation
> - dialoguer
> - faire un logiciel fonctionnel

:::

::: { .right }

> - avoir un rythme soutenable et maintenable
> - excellence technique et bonne conception
> - simplicité pour éviter le gâchis
> - auto-organisation
> - auto-amélioration
> - respect

:::

<div class="notes">
3ème redite du 1er<br/>
confiance, respect<br/>
</div>

## Les signataires

<div class="notes">
17 influenceurs "thought leaders" :<br/>
- Kent Beck : XP<br/>
- Alistair Cockburn : Crystal, Hexagonal Architecture (2005), Coeur de l'Agilité (2015)<br/>
- Ward : XP, c2, Fit, "technical debt"<br/>
- Martin Fowler : dependency injection, architecture, UML, books : Refactoring, PoEAA<br/>
- Andrew Hunt : Pragmatic + Dave Thomas<br/>
- Uncle Bob : SOLID, Clean Code, Clean Architecture<br/>
- Ron Jeffries : XP avec Kent Beck
- ...<br/>
TODO<br/>
</div>

![](Signataires Manifeste Agile.png){ style="height: 600px;" }

# L'échec de l'Agile { data-background-image="quino-al-P05VBPvNr3s-unsplash.jpg" }

<div class="notes">
mais tout ne s'est pas passé comme espéré<br/>
</div>

. . .

::: { .left }

![L'onion agile](DiQoTqcW4AAEeZS.jpg){ style="height: 450px;" }

:::

<div class="notes">
manifeste trop vague<br/>
pas "clé en main"<br/>
demande de vraiment changer des choses<br/>
---
</div>

. . .

::: { .right }

![Le Manifeste foireux](Manifesto Half-Arsed.png){ style="height: 450px;" }

:::

<div class="notes">
foireux, torché, ni fait ni à faire<br/>
on préfère un logiciel qui fonctionne plutôt que de la doc, mais faut que la doc soit complète quand même !<br/>
les humains et leurs interactions plutôt que les outils et les process, mais tant que les outils sont bien utilisés pour suivre process à la lettre !<br/>
trop de coaches, pas assez de réelles transformations<br/>
---
</div>

<div class="notes">
"Agile Industrial Complex" - Allen Holub<br/>
"Scrum c'est éclaté au sol"<br/>
Zombie Scrum, FARCE : fainéantise, arrogance, résistance, contrôle, errance<br/>
Agile is dead<br/>
fake Agile, no true scotsman<br/>
Anecdote Agile Grenoble forum ouvert : on veut pas de devs
---
</div>

# No true Scotsman { data-background-image="lucrezia-carnelos--ZEisa0stzI-unsplash.jpg" }

<div class="notes">
sophisme<br/>
"personne ne fait Scrum by the book"<br/>
"y'a le bon et le mauvais scrum"<br/>
fake Agile, no true scotsman<br/>
"scrum de loin, loin d'être scrum"<br/>
dévoiement, dénaturement : cargo-cult, Agile-washing, red flag, mauvaise qualité, forcé/imposé, incompatible avec la culture/projet<br/>
conférence "Arrêtons Scrum, ça ne marche pas" de Jean-Christophe Pages<br/>
anecdote : sur une mission, j'ai décroché mon poster Agile du mur<br/>
personne a lu le Scrum Guide, alors que le PDF fait 15 pages (<30 minutes)<br/>
---
</div>

# 2009 : une descendance de l'Agile { data-background-image="birth_prep Markus Spiske Unsplash.png" }

. . .

* "Craftsmanship over Crap" - Uncle Bob

<div class="notes">
En proposant une 5e valeur au manifeste agile lors d’une keynote en 2008<br/>
livres : Software Craftsmanship (2001) de Pete McBreen<br/>
The Software Craftsman (2004) de Sandro Mancuso (et préfacé par Robert C. Martin)<br/>
« Agile était trop dans le processus et non dans le métier de la programmation lui-même », explique Paul Pagel, alors développeur de logiciels en formation sous Martin.<br/>
Ils ont décidé de tenir un sommet à Libertyville, dans l'Illinois, pour élaborer leur propre manifeste. En 2009,
</div>

## Le Manifeste de l'Artisanat Logiciel

![](Craft Manifesto.png){ style="height: 550px;" }

<div class="notes">
4 valeurs<br/>
insister sur la pratique et l'entraide<br/>
Uncle Bob en a proposé 12 principes<br/>
</div>

## Les pratiques Craft

> - TDD/baby steps
> - ATDD/BDD
> - DDD (patterns stratégique et tactique : ES, Hexa, bus, ...)
> - software architecture
> - refactoring
> - test
> - pair/mob working
> - CI
> - maîtrise des outils
> - ...

<div class="notes">
vraiment le versant technique des choses<br/>
basé sur le programme d'Alpes Craft 2023<br/>
</div>

## Les dérives du Craft

> * sur-qualité ou sur-complexité
>   * YAGNI
> * gurus
>   * [Egoless crafting](https://egolesscrafting.org/)
> * [Cyrille Martraire - Beyond Craft - Revisiting Our Relationship with Software Craft](https://vimeopro.com/newcrafts/newcrafts/video/842231231)

# Mon avis { data-background-image="nadir-syzygy-den6gTowZKs-unsplash.jpg" }

## Getting sh*t done

> - Transparence sur l'avancement
> - Emphase sur le fait de **terminer**
> - Distinction entre aboutir et livrer de la valeur
> - Faire plutôt que d'échouer à planifier

<div class="notes">
Definition of done<br/>
</div>

## Responsabilisation et autonomie professionnelle

Confiance respect et professionalisme

. . .

> J’hallucine de la chasse aux sorcières des managers sur Linkedin.
> [...]
> Sur Linkedin, tout le monde réclame de l’autonomie au travail, de la confiance, et un environnement bienveillant.
> C'est Normal.
> Mais [...]
> [...]
> 📌 L’autonomie, ça se gagne en montrant qu’on la mérite.
> [...]

-- [Nolwenn Bernache-Assollant • Coach en leadership, sur LinkedIn](https://www.linkedin.com/posts/nolwenn-bernache-assollant_jhallucine-de-la-chasse-aux-sorci%C3%A8res-des-activity-7069190726177157120-YC6h)

. . .

> Ce qui rend quelqu'un (ou sa conduite) digne d'estime, de récompense, eu égard aux difficultés surmontées

-- [Définition du "mérite" sur Larousse.fr](https://www.larousse.fr/dictionnaires/francais/m%C3%A9rite/50639)

<div class="notes">
réciproque : engagement utiles et atteignables => motivation à les atteindre, engagement
</div>

## Implication

> - Taylorisme et [Théorie X de McGregor](https://fr.wikipedia.org/wiki/Th%C3%A9orie_X_et_th%C3%A9orie_Y)
> - Devenir partie-prenante
> - Accompagner le changement
> - Être serein
> - Être humain
> - Être fier

<div class="notes">
Théorie X :<br/>
- les gens n'ont pas envie, il faut les y contraindre<br/>
- les gens veulent être micro-managés et ne pas avoir de responsabilités<br/>
- les gens sont cons<br/>
---
</div>

<div class="notes">
sérénité<br/>
Management 3.0<br/>
démultiplicateur d'impact<br/>
pas d'engagement sans liberté de décider<br/>
humanisme des valeurs<br/>
---
</div>

# Communauté { data-background-image="matthew-osborn-wMRIcT86SWU-unsplash.jpg" }

## Plein d'options

> - Professionnels : collègues directs ou indirects, anciens collègues, communauté de pratiques, clubs en entreprise
> - Conférences : [Alpes Craft](https://www.alpescraft.fr/), [Agile Grenoble](http://agile-grenoble.org/), [SnowCamp](https://snowcamp.io/), [Kaizen Tech Week](https://kaizen-solutions.net/kaizen-insights/tech-week/tech-week-2023/)
> - Meetups :
>   - Technos : [Low-Code No-Code](https://www.meetup.com/groupe-meetup-no-code-grenoble/), [Java User Group (JUG)](https://www.meetup.com/AlpesJUG/), [Webdev](https://www.meetup.com/grenoble-web-development-meetup-group/), [Python](https://www.meetup.com/groupe-dutilisateurs-python-grenoble/)
>   - Agile : [CARA](https://www.meetup.com/club-agile-rhone-alpes-grenoble-cara/), [CARA Beer](https://www.meetup.com/CARA-Beer/)
>   - Craft : [Alpes Craft coding dojos](https://www.meetup.com/alpescraft-coding-dojos/), [Software Crafting](https://www.meetup.com/Software-Craftsmanship-Grenoble/)
>   - Autres : [TupperLibre](https://www.meetup.com/tupperlibre/), [La Turbine.coop](https://www.meetup.com/Turbine-Coop-Grenoble/), [Human Talks](https://www.meetup.com/humantalks-grenoble/), [NightClazz Zenika](https://www.meetup.com/nightclazz-by-zenikagrenoble/), [Data science](https://www.meetup.com/grenoble-data-science/)
> - Forums Ouverts (Agile Grenoble, Alpes Craft, ...)
> - Autres villes (et online ...)
> - Livres
> - Podcasts : PunkinDev, [Artisan Développeur](https://artisandeveloppeur.fr/podcast/), [Axopen](https://www.axopen.com/podcast/), [If This Then Dev](https://www.youtube.com/@ifthisthendev), ...
> - Calendriers de l'avant : [Agile](https://agile.christmas/), [Craft](https://github.com/advent-of-craft/advent-of-craft/releases), [Algo](https://adventofcode.com/)

<div class="notes">
<br/>
</div>

# L'agilité, ça peut marcher { data-background-image="jaime-lopes-0RDBOAdnbWM-unsplash.jpg" }

> * Bien sûr.

# Sources biblio { data-background-image="artem-maltsev-vgQFlPq8tVQ-unsplash.jpg" }

* [Agile Manifesto](https://agilemanifesto.org/)
* [Manifesto for software Craftmanship](http://manifesto.softwarecraftsmanship.org/)
* [History of software engineering](https://en.wikipedia.org/wiki/History_of_software_engineering)
* [The Principles of Craftsmanship](https://blog.cleancoder.com/uncle-bob/2013/02/10/ThePrinciplesOfCraftsmanship.html)
* [History: The Agile Manifesto](https://agilemanifesto.org/history.html)
* [#177 IFTTD/ Craft /Cyrille Martraire](https://www.youtube.com/watch?v=X3VTNi1wAEc)
* [Claude Aubry : De l'aube au crépuscule de l'agilité](https://claudeaubry.fr/post/2022/crepuscule-agile/)
* [ATM 2023 - "Arrêtons Scrum, ça ne marche pas !", Jean-Christophe Pagès](https://www.youtube.com/watch?v=RVUkNW-6Czc)
* [Out of the Tar Pit](https://www.semanticscholar.org/paper/Out-of-the-Tar-Pit-Moseley-Marks/41dc590506528e9f9d7650c235b718014836a39d)
* [Wikipedia - Software Crisis](https://en.wikipedia.org/wiki/Software_crisis)
* [If This Then Dev - #177.src - Craft: Lord of Craft : la communauté du code avec Cyrille Martraire](https://open.spotify.com/episode/7Kz4t8faYiaDRZApAPVJUY?si=hr8eCDSMRvCbHmmeI3Cx-g)

# Crédits photos { data-background-image="charlesdeluvio-DkkVU4N1zZw-unsplash.jpg" }

* Photo by <a href="https://unsplash.com/@julientromeur?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">julien Tromeur</a> on <a href="https://unsplash.com/photos/gzo9NbuFxkk?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@mdesign85?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">MD Duran</a> on <a href="https://unsplash.com/photos/4KGkdzB5N78?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@bel_media?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Brigitte Elsner</a> on <a href="https://unsplash.com/photos/GUodDiHXmQA?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@ruzickap?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Petr Ruzicka</a> on <a href="https://unsplash.com/photos/Pg7_TlRk55s?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/es/@diane_soko?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Diane Picchiottino</a> on <a href="https://unsplash.com/photos/1_mpz-9ssjQ?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@nickxshotz?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Nicholas Green</a> on <a href="https://unsplash.com/photos/nPz8akkUmDI?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* [Photo de Fred Brooks jeune](https://teknoloji.org/fred-brooks-kimdir-fred-brooksun-hayati/)
* [Couverture du Mythical Man-Month](https://images.computerhistory.org/fellows/brooks-frederick-102676577.jpg)
* [Triangle de la gestion de projet](https://www.cwbnationalleasing.com/uploads/blog/ProjM_costtriangle_856_FR.jpg)
* [Photo de Fred Brooks vieux](https://cacm.acm.org/system/assets/0000/3115/060910_UNC_Fred-Brooks.large.jpg)
* Photo by <a href="https://unsplash.com/@art_maltsev?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Artem Maltsev</a> on <a href="https://unsplash.com/photos/vgQFlPq8tVQ?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* [Photo de No Silver Bullet](https://ieeexplore.ieee.org/document/1663532)
* Photo by <a href="https://unsplash.com/@x124hkmaudius?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Roger Chapman</a> on <a href="https://unsplash.com/photos/jAOaFkCwwg0?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* [Schéma de l'Extreme Programming](https://commons.wikimedia.org/wiki/File:Extreme_Programming.svg)
* [Schéma de SCRUM](https://blog.bydrec.com/a-comprehensive-comparison-between-the-agile-scrum-and-waterfall-methodology)
* [Photo de Kent Beck jeune](https://commons.wikimedia.org/wiki/File:Kent_Beck_1.jpg)
* Photo by <a href="https://unsplash.com/@quinoal?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Quino Al</a> on <a href="https://unsplash.com/photos/P05VBPvNr3s?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Screenshots of [agilemanifesto.org](https://agilemanifesto.org/)
* Screenshot of [halfarsedagilemanifesto.org](https://www.halfarsedagilemanifesto.org/)
* Photo by <a href="https://unsplash.com/@ciabattespugnose?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Lucrezia Carnelos</a> on <a href="https://unsplash.com/photos/-ZEisa0stzI?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by [Markus Spiske on Unsplash](https://unsplash.com/photos/L6rjVRIVThA) that I do not have the license for
* Screenshot of [manifesto.softwarecraftsmanship.org](http://manifesto.softwarecraftsmanship.org/)
* Photo by <a href="https://unsplash.com/@matthewosborn?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Matthew Osborn</a> on <a href="https://unsplash.com/photos/wMRIcT86SWU?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@nadir_syzygy?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Nadir sYzYgY</a> on <a href="https://unsplash.com/photos/den6gTowZKs?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@jediahowen?utm_content=creditCopyText&utm_medium=referral&utm_source=unsplash">Jed Owen</a> on <a href="https://unsplash.com/photos/man-in-white-shirt-planting-at-daytime-1JgUGDdcWnM?utm_content=creditCopyText&utm_medium=referral&utm_source=unsplash">Unsplash</a>
* Photo by <a href="https://unsplash.com/@hdbernd?utm_content=creditCopyText&utm_medium=referral&utm_source=unsplash">Bernd 📷 Dittrich</a> on <a href="https://unsplash.com/photos/a-plane-flying-over-a-beach-yaZVRR6X2_8?utm_content=creditCopyText&utm_medium=referral&utm_source=unsplash">Unsplash</a>
* Photo by <a href="https://unsplash.com/@jaimelopes?utm_content=creditCopyText&utm_medium=referral&utm_source=unsplash">Jaime Lopes</a> on <a href="https://unsplash.com/photos/people-raising-hands-with-bokeh-lights-0RDBOAdnbWM?utm_content=creditCopyText&utm_medium=referral&utm_source=unsplash">Unsplash</a>

# { .blank data-background-image="theme/image page de fin.jpg" }

::: { .contact }

Julien LENORMAND

Dev & Speaker

julien.lenormand@kaizen-solutions.net

:::

# Jouons ensemble !

::: { .left }

![ROTI de Piaf](CJ23-Niort-Julien Lenormand.png){ style="height: 450px;" }

:::

::: { .right }

![bingo bullshit agile](jean-christophe pagès - bingo bullshit agile.jpg){ style="height: 600px;" }

:::

# Chaos Report (et zététique)

![Standish Chaos Report 2021](agile-vs-waterfall-charts_0021.jpg){ style="height: 500px;" }
