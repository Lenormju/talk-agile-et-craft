<style>
.reveal section[data-background-image] h1:not(:empty) {
  background: rgba(0, 0, 0, 0.6);
  padding: 20px 40px;
  border-radius: 10px;
  display: inline-block;
  color: AliceBlue;
}
</style>

<style>
.column2 {
  float: left;
  width: 50%;
}
</style>

<style>
.column3 {
  float: left;
  width: 33%;
}
</style>

<style>
.reveal .slides section.bg-overlay {
  background: rgba(255, 255, 255, 0.65);
  padding: 2rem;
  border-radius: 8px;
}

.reveal section.bg-overlay a {
  color: #333;
  text-decoration: none;
  border-bottom: 1px solid #666;
}
</style>

<!-- .slide: data-background-image="./craig-minkley-RdiiScJJUEo-unsplash.jpg" -->
# Les devs et l'Agilité

---

# Présentation

Julien Lenormand 🤸

Dev / DevOps / Craft / CyberSécurité / Talks

<img src="./julien_lenormand_logo.png" alt="" width="700px" />

Notes:
* 8 ans XP (en 2026), la majorité « en Agilité »
* nombreuses conférences dev
* confs Agile : Grenoble 2023/24/25, ATAM 23, Niort 24, Genève 25
* confs IMAG

---

# Problème

<img src="./group-projects-v0-gGyDh7DjEv9W0lxjVPWA_S7SE9SxJS5hVP6RDepNVdw.webp" alt="Être Agile !" class="r-stretch" />

-v-

## Solution ?

<img src="./petr-ruzicka-Pg7_TlRk55s-unsplash.jpg" alt="Être Agile !" class="r-stretch" />

---

<!-- .slide: data-background-image="./julien-tromeur-gzo9NbuFxkk-unsplash.jpg" -->
# D'où ça vient tout ce bazar ?

-v-

## Les années 50 et 60

<img src="./diane-picchiottino-1_mpz-9ssjQ-unsplash.jpg" alt="" class="r-stretch" />

Notes:
on skip

-v-

## 1968 : le triangle d'or de la gestion de projet

<img src="./ProjM_costtriangle_856_FR.jpg" alt="" class="r-stretch" />

-v-

## 1975 : les jours-hommes

<img src="./fred_brooks_kimdir.png" alt="Fred Brooks" style="width: 900px" /> <!-- .element: class="fragment" -->
<img src="./brooks-frederick-102676577.jpg" alt="" style="height: 800px;" /> <!-- .element: class="fragment" -->

Notes:
les projets grossissent, les attentes aussi<br/>
manque de structuration et de formation<br/>
out of the tar pit (2006)<br/>
Fred Brooks<br/>
The Mythical Man-Month :<br/>
* Loi de Brooks : ajouter des personnes à un projet en retard ne le retarde davantage, "9 femmes ..."<br/>
* l'homme-mois est un mythe (croissance exponentielle des canaux de communication)<br/>
* sous-estimation de la durée des tâches<br/>
* "prévoyez d'en jeter un"<br/>
* les données avant le code : "show me your database ..."

-v-

## 1986 : la "découverte" de la complexité

<img src="./060910_UNC_Fred-Brooks.large.jpg" alt="Fred Brooks" style="width: 900px" />
<img src="./01663532.png" alt="" style="width: 900px" /> <!-- .element: class="fragment" -->

Notes:
l'industrie continue de chercher des solutions pour réussir les projets<br/>
hacks (films), accidents (Therac-25)<br/>
1985 : The Standish Group commence à compiler des statistiques affolantes dans son "chaos report"<br/>
différence essentielle/accidentelle<br/>
les outils gèrent l'accidentelle<br/>
s'adapter pour l'essentielle, itératif<br/>
le logiciel est une industrie un peu à part :<br/>
- sa nature malléable est à double tranchant, on se permet de changer les requirements d'un projet<br/>
- et on ne sait pas comment le développer, on ne partage pas assez nos expériences et techniques<br/>
importance du bon design, de la bonne architecture, des gens qui ont ces compétences<br/>
les outils et techniques n'apporteront pas des gains de productivité<br/>
invisibilité de la complexité<br/>

-v-

## Une vision caricaturale des projets logiciels

<img src="./Royce 1970 Waterfall.png" alt="" style="width: 800px;" /> <!-- .element: class="fragment" -->
<img src="./Cycle_V_temps_details.jpeg" alt="" style="width: 800px;" /> <!-- .element: class="fragment" -->

Notes:
https://www.praxisframework.org/files/royce1970.pdf

-v-

## 1990~99 : les méthodes "légères"

<div class="row">
<div class="column3 fragment">

<img src="./Kent_Beck_1.jpg" alt="Kent Beck" style="width: 450px;" />

</div>
<div class="column3 fragment">

<img src="./Extreme_Programming.svg.png" alt="1999 : Extreme Programming" class="width: 700px;" />

* Refactoring <!-- .element: class="fragment" -->
* YAGNI <!-- .element: class="fragment" -->
* intégration continue <!-- .element: class="fragment" -->
* collective ownership <!-- .element: class="fragment" -->

Valeurs : communication, simplicité, feedback, courage, et respect <!-- .element: class="fragment" -->

</div>
<div class="column3 fragment">

<img src="./Body-Image-2.png" alt="1996 : SCRUM (v1.5?)" style="width: 600px;" />

</div>
</div>

Notes:
effervescence des méthodes pour replacer Waterfall
consolidations des bonnes pratiques, hautement incrémental<br/>
keynote d'Alpes Craft 2023<br/>
d'autres méthodes : RAD, Crystal, Lean, ...<br/>
pull versus Push, queueing theory, ...<br/>

---

<!-- .slide: data-background-image="./roger-chapman-jAOaFkCwwg0-unsplash.jpg" -->
# 2001 : la naissance de l'Agile

-v-

## Le Manifeste

<img src="./Manifeste Agile.png" alt="The Agile Manifesto" class="r-stretch" />

Notes:
4 valeurs<br/>
insister sur l'empirisme "nous avons trouvé" et le partage<br/>

-v-

## Les 12 principes

<div class="row">
<div class="column2">

1. satisfaire dès le début et en continu  <!-- .element: class="fragment" -->
2. savoir répondre au changement  <!-- .element: class="fragment" -->
3. livrer très fréquemment  <!-- .element: class="fragment" -->
4. travailler ensemble  <!-- .element: class="fragment" -->
5. avoir la motivation et la confiance  <!-- .element: class="fragment" -->
6. dialoguer  <!-- .element: class="fragment" -->

</div>
<div class="column2">

7. faire un logiciel fonctionnel  <!-- .element: class="fragment" -->
8. avoir un rythme soutenable  <!-- .element: class="fragment" -->
9. excellence technique et bonne conception  <!-- .element: class="fragment" -->
10. simplicité pour éviter le gâchis  <!-- .element: class="fragment" -->
11. auto-organisation  <!-- .element: class="fragment" -->
12. auto-amélioration  <!-- .element: class="fragment" -->

</div>
</div>

Notes:
qui parlent du boulot de dèv<br/>
je les ai reformulés<br/>

-v-

## Les signataires

<img src="./Signataires Manifeste Agile.png" alt="" class="r-stretch" />

Notes:
17 influenceurs "thought leaders" :<br/>
Kent Beck : XP<br/>
Alistair Cockburn : Hexagonal (2005)<br/>
Ward : XP, c2, Fit, "technical debt"<br/>
Martin Fowler : dependency injection, books : Refactoring, PoEAA<br/>
Andrew Hunt : Pragmatic + Dave Thomas<br/>
Uncle Bob : SOLID, Clean Code, Clean Architecture<br/>
...<br/>

-v-

## Agile, agilité, méthode et framework

<div class="row">
<div class="column3 fragment">

<img src="./Body-Image-2.png" alt="Boucle Scrum" class="r-stretch" />

</div>
<div class="column3 fragment">

<img src="./kanban-board.png" alt="Board Kanban" class="r-stretch" />

</div>
<div class="column3 fragment">

<img src="./SAFE-Full-1024x689.png" alt="Schéma de SAFe" class="r-stretch" />

</div>
</div>

Notes:
* SCRUM Guide (16 pages)
* organismes de formation
* business, consulting et conférences

---

<!-- .slide: data-background-image="./quino-al-P05VBPvNr3s-unsplash.jpg" -->
# L'échec de l'Agile

<div class="row">
<div class="column2 fragment">

<img src="./DiQoTqcW4AAEeZS.jpg" alt="L'ognon agile" class="r-stretch" />

</div>
<div class="column2 fragment">

<img src="./Manifesto Half-Arsed.png" alt="Manifeste Agile bâclé" class="r-stretch" />

</div>
</div>

Notes:
mais tout ne s'est pas passé comme espéré<br/>
manifeste trop vague<br/>
pas "clé en main"<br/>
demande de vraiment changer des choses<br/>
je voulais faire un talk : 15 fausses pratiques Agile<br/>
"le développement de logiciels Agile-du-cul"<br/>
on préfère un logiciel qui fonctionne plutôt que de la doc, mais faut que la doc soit complète quand même !<br/>
les humains et leurs interactions plutôt que les outils et les process, mais tant que les outils sont bien utilisés pour suivre process à la lettre !<br/>
"Agile Industrial Complex" - Allen Holub<br/>
fake Agile, no true scotsman<br/>
dévoiement : cargo-cult, Agile-washing, red flag, mauvaise qualité
dépérissement des conférences (manque de résultat, "transformation" et coaching, non-renouvellement des sujets)

-v-

## No true Scotsman

<img src="./lucrezia-carnelos--ZEisa0stzI-unsplash.jpg" alt="" class="r-stretch" />

---

<!-- .slide: data-background-image="./birth_prep Markus Spiske Unsplash.png" -->
# 2009 : une descendance de l'Agile

-v-

<a href="https://martinfowler.com/bliki/FlaccidScrum.html" class="fragment">Flaccid Scrum - Martin Fowler</a>

Heart of Agile - Alistair Cockburn  <!-- .element: class="fragment" -->

<div class="fragment">

> "Craftsmanship over Crap" -- Uncle Bob (Robert C. Martin)

</div>

-v-

## Le Manifeste de l'Artisanat Logiciel

<img src="./Craft Manifesto.png" alt="The Software Craft Manifesto" class="r-stretch" />

Notes:
4 valeurs<br/>
insister sur la pratique et l'entraide<br/>
Uncle Bob en a proposé 12 principes<br/>

-v-

## Les pratiques Craft

- TDD/baby steps  <!-- .element: class="fragment" -->
- ATDD/BDD  <!-- .element: class="fragment" -->
- DDD (patterns stratégique et tactique : ES, Hexa, bus, ...)  <!-- .element: class="fragment" -->
- software architecture  <!-- .element: class="fragment" -->
- refactoring  <!-- .element: class="fragment" -->
- test  <!-- .element: class="fragment" -->
- pair/mob working  <!-- .element: class="fragment" -->
- CI  <!-- .element: class="fragment" -->
- maîtrise des outils  <!-- .element: class="fragment" -->
- ...  <!-- .element: class="fragment" -->

Notes:
vraiment le versant technique des choses<br/>
basé sur le programme d'Alpes Craft 2023<br/>

-v-

## Le DevOps et DORA

<div class="row">
<div class="column2 fragment">

<img src="./schema-devops.png" alt="La boucle DevOps" class="r-stretch fragment" />

</div>
<div class="column2 fragment">

<img src="./DORA-DevOps-software-metrics.png" alt="4 métriques DORA" class="r-stretch fragment" />

</div>
</div>

---

<!-- .slide: data-background-image="./nadir-syzygy-den6gTowZKs-unsplash.jpg" -->
# Mon avis

-v-

## Getting sh*t done

- Transparence sur l'avancement  <!-- .element: class="fragment" -->
- Emphase sur le fait de terminer  <!-- .element: class="fragment" -->
- Distinction entre aboutir et livrer de la valeur  <!-- .element: class="fragment" -->
- Faire plutôt que d'échouer à planifier  <!-- .element: class="fragment" -->
- Raccourcir la boucle de feedback  <!-- .element: class="fragment" -->

Notes:
Definition of done<br/>

-v-

## Responsabilisation et autonomie professionnelle

<div>

> J’hallucine de la chasse aux sorcières des managers sur Linkedin.
> [...]
> Sur Linkedin, tout le monde réclame de l’autonomie au travail, de la confiance, et un environnement bienveillant.
> C'est Normal.
> Mais [...]
> [...]
> 📌 L’autonomie, ça se gagne en montrant qu’on la mérite.
> [...]

-- [Nolwenn Bernache-Assollant • Coach en leadership, sur LinkedIn](https://www.linkedin.com/posts/nolwenn-bernache-assollant_jhallucine-de-la-chasse-aux-sorci%C3%A8res-des-activity-7069190726177157120-YC6h)

</div>  <!-- .element: class="fragment" -->

<div>

> Ce qui rend quelqu'un (ou sa conduite) digne d'estime, de récompense, eu égard aux difficultés surmontées

-- [Définition du "mérite" sur Larousse.fr](https://www.larousse.fr/dictionnaires/francais/m%C3%A9rite/50639)

</div>  <!-- .element: class="fragment" -->

Notes:
réciproque : engagement utiles et atteignables => motivation à les atteindre, engagement

-v-

## Implication

- refuser le Taylorisme  <!-- .element: class="fragment" -->
- Devenir partie-prenante  <!-- .element: class="fragment" -->
- Accompagner le changement  <!-- .element: class="fragment" -->
- Être serein  <!-- .element: class="fragment" -->
- Être humain  <!-- .element: class="fragment" -->
- Être fier  <!-- .element: class="fragment" -->

Notes:

---

<!-- .slide: data-background-image="./nicholas-green-nPz8akkUmDI-unsplash.jpg" -->
# Sondage final

Notes:
Qui va reconsidérer son avis sur l'Agile ?
eh bien voilà plein de ressources !

---

<!-- .slide: data-background-image="./matthew-osborn-wMRIcT86SWU-unsplash.jpg" -->
# Communauté

<!-- .slide: class="bg-overlay" -->

<ul>
  <li class="fragment">Conférences : <a href="https://www.alpescraft.fr/">Alpes Craft</a>, <a href="http://agile-grenoble.org/">Agile Grenoble</a>, <a href="https://snowcamp.io/">SnowCamp</a></li>
  <li class="fragment">Meetups :
    <ul>
      <li class="fragment">Technos : <a href="https://www.meetup.com/groupe-meetup-no-code-grenoble/">Low-Code No-Code</a>, <a href="https://www.meetup.com/AlpesJUG/">Java User Group (JUG)</a>, <a href="https://www.meetup.com/grenoble-web-development-meetup-group/">Webdev</a>, <a href="https://www.meetup.com/groupe-dutilisateurs-python-grenoble/">Python</a>, ...</li>
      <li class="fragment">Agile : <a href="https://www.meetup.com/club-agile-rhone-alpes-grenoble-cara/">CARA</a>, <a href="https://www.meetup.com/CARA-Beer/">CARA Beer</a></li>
      <li class="fragment">Craft : <a href="https://www.meetup.com/alpescraft/">Alpes Craft</a>, <a href="https://www.meetup.com/alpescraft-coding-dojos/">Alpes Craft coding dojos</a>, <a href="https://www.meetup.com/Software-Craftsmanship-Grenoble/">Software Crafting</a></li>
      <li class="fragment">Autres : <a href="https://www.meetup.com/tupperlibre/">TupperLibre</a>, <a href="https://www.meetup.com/Turbine-Coop-Grenoble/">La Turbine.coop</a>, <a href="https://www.meetup.com/humantalks-grenoble/">Human Talks</a>, <a href="https://www.meetup.com/nightclazz-by-zenikagrenoble/">NightClazz Zenika</a>, ...</li>
    </ul>
  </li>
  <li class="fragment">Autres villes : Lyon, Genève, ...</li>
</ul>

---

<!-- .slide: data-background-image="./artem-maltsev-vgQFlPq8tVQ-unsplash.jpg" -->
# Sources biblio

<!-- .slide: class="bg-overlay" -->

* [History of software engineering](https://en.wikipedia.org/wiki/History_of_software_engineering)
* [The Principles of Craftsmanship](https://blog.cleancoder.com/uncle-bob/2013/02/10/ThePrinciplesOfCraftsmanship.html)
* [History: The Agile Manifesto](https://agilemanifesto.org/history.html)

---

<!-- .slide: data-background-image="./charlesdeluvio-DkkVU4N1zZw-unsplash.jpg" -->
# Crédits photos

<!-- .slide: class="bg-overlay" -->

<div class="row">
<div class="column2">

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

</div>
<div class="column2">

* [Photo de Kent Beck jeune](https://commons.wikimedia.org/wiki/File:Kent_Beck_1.jpg)
* Photo by <a href="https://unsplash.com/@quinoal?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Quino Al</a> on <a href="https://unsplash.com/photos/P05VBPvNr3s?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Screenshots of [agilemanifesto.org](https://agilemanifesto.org/)
* Screenshot of [halfarsedagilemanifesto.org](https://www.halfarsedagilemanifesto.org/)
* Photo by <a href="https://unsplash.com/@ciabattespugnose?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Lucrezia Carnelos</a> on <a href="https://unsplash.com/photos/-ZEisa0stzI?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by [Markus Spiske on Unsplash](https://unsplash.com/photos/L6rjVRIVThA)
* Screenshot of [softwarecraftsmanship.org](http://manifesto.softwarecraftsmanship.org/)
* Photo by <a href="https://unsplash.com/@matthewosborn?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Matthew Osborn</a> on <a href="https://unsplash.com/photos/wMRIcT86SWU?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Photo by <a href="https://unsplash.com/@nadir_syzygy?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Nadir sYzYgY</a> on <a href="https://unsplash.com/photos/den6gTowZKs?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Image d'un board Kanban via [bocasay.com](https://www.bocasay.com/kanban-method-it-development-projects/)
* Schéma de SAFe via [spectrumgroupe.fr](https://spectrumgroupe.fr/en/blog/the-safe-method-in-a-nutshell/)
* Logo de Heart of Agile via [heartofagile.com](https://heartofagile.com/)
* Schéma du DevOps via [adimeo.com](https://www.adimeo.com/blog/devops-une-r-evolution-en-marche)
* Schéma des métriques DORA via [devdynamics.ai](https://devdynamics.ai/blog/the-ultimate-guide-to-dora-software-metrics-what-they-are-and-why-they-matter/)
* Photo by <a href="https://unsplash.com/@minkleyc?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Craig Minkley</a> on <a href="https://unsplash.com/photos/a-bird-with-a-yellow-beak-RdiiScJJUEo?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>
* Schéma de Cycle en V via [Wikipédia CC BY-SA 3.0](https://fr.wikipedia.org/wiki/Cycle_en_V#/media/Fichier:Cycle_V_temps_details.JPG)

</div>
</div>

---

<!-- .slide: data-background-image="./craig-minkley-RdiiScJJUEo-unsplash.jpg" -->
# Questions et débat
