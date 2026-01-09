# 🖥️ Boutique de cartes graphiques – Flask / SQLite

## Description
Site web développé avec Flask permettant de consulter et acheter des cartes graphiques.  
Un utilisateur peut consulter les produits, les acheter ou les ajouter à ses favoris.  
Un administrateur peut ajouter, modifier ou supprimer des articles directement depuis le site.

Ce projet s’adresse aux personnes souhaitant comparer et acheter des composants pour monter leur propre PC.

Projet universitaire – Flask 2A.

---

## Fonctionnalités
- Consultation des cartes graphiques disponibles
- Achat de produits
- Gestion des favoris (ajout / suppression)
- Interface administrateur :
  - Ajout, modification et suppression d’articles
  - Ajout automatique d’une entreprise si elle n’existe pas
- Gestion des rôles utilisateur (user / admin)

---

## Technologies utilisées
- Python
- Flask
- SQLite
- HTML / CSS

---

## Lancer le projet en local

### Prérequis
- Python 3
- SQLite3

---

### Installation et lancement
```bash
pip install virtualenv
python -m venv env
source env/bin/activate   # Windows : env\Scripts\activate
pip install -r requirements.txt
python run.py create
python run.py
```


### Puis ouvrir dans un navigateur :
```bash
http://localhost:5000
```

### Compte administrateur (test)
Email : email_pour_tester@iut.fr
Mot de passe : ThisIsAPassword2022