#!/usr/bin/env python3
"""Générateur d'excuses professionnelles pour développeur."""

import argparse
import random

EXCUSES = [
    "C'est pas moi, c'est le framework.",
    "Ça marchait sur ma machine.",
    "C'est un bug connu, il est même pas de moi.",
    "Le cache devait être périmé.",
    "Y'a eu une migration ce matin, c'est ça.",
    "C'est la prod, c'est toujours la faute de la prod.",
    "J'avais pas de Wi-Fi dans le train.",
    "C'est écrit dans la doc... ah non en fait non.",
    "Le pipeline a décidé sinon.",
    "Le stagiaire a push sur main. (c'était moi)",
    "C'est un comportement indéterminé, donc pas ma faute.",
    "Le serveur a fait un reset créatif.",
    "J'étais en réunion. Toute la journée. Pour rien.",
    "Le DNS, encore le DNS, toujours le DNS.",
    "Le ticket était pas clair, je fais ce que je peux.",
    "Une mise à jour de dépendance a tout changé, comme d'hab.",
    "C'est un problème de timezone. C'est TOUJOURS un problème de timezone.",
    "La batterie du clavier était morte, j'ai perdu un if.",
    "Git a fait un rebase dans mon dos.",
    "L'IA a écrit ce code, je constate juste.",
    "C'est le legacy. Le legacy n'a pas de responsable.",
    "Le build passe en local, c'est le CI qui ment.",
    "J'ai un doute sur le sens du mot « done ».",
    "Le client a dit « juste un petit changement ».",
    "C'est un bug, mais un bug produit, donc pour quelqu'un d'autre.",
    "Le WiFi de la boîte a préféré se reposer.",
    "C'était pas dans le sprint, donc pas encore dans la réalité.",
]


def generer(nombre=1):
    """Renvoie `nombre` excuses uniques, tirées au hasard."""
    return random.sample(EXCUSES, k=min(nombre, len(EXCUSES)))


if __name__ == "__main__":
    parseur = argparse.ArgumentParser(description="Générateur d'excuses de dev")
    parseur.add_argument("-n", "--nombre", type=int, default=1, help="nombre d'excuses")
    args = parseur.parse_args()
    for i, excuse in enumerate(generer(args.nombre), 1):
        print(f"{i}. {excuse}")
